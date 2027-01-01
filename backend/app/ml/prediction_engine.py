"""
Phase 4: Reusable ML Prediction Engine for EV Smart AI.

Loads the custom-trained Scikit-learn Joblib models, detects language,
predicts category, priority, and sentiment with confidence scores, and
returns localized predefined responses with graceful edge-case handling.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Dict, Optional

import joblib
import numpy as np

from app.ml.intent_engine import detect_ticket_intent, evaluate_ticket_recommendation
from app.ml.language_config import SUPPORTED_LANGUAGES, detect_language
from app.ml.preprocessing import clean_text, tokenize_text
from app.ml.response_templates import get_response_template, get_response_with_type

logger = logging.getLogger("ev_smart_ai")

DEFAULT_MODELS_DIR = Path(__file__).resolve().parents[2] / "models"
LOW_CONFIDENCE_THRESHOLD = 0.38
AMBIGUOUS_CATEGORY_THRESHOLD = 0.72
NON_EV_CONFIDENCE_THRESHOLD = 0.58

EV_DOMAIN_HINTS = frozenset(
    {
        "ev", "electric", "vehicle", "car", "scooter", "battery", "bms", "soc", "soh",
        "charge", "charger", "charging", "wallbox", "ccs2", "rfid", "station", "plug", "cable", "port",
        "bill", "billing", "payment", "refund", "invoice", "wallet", "fee", "upi", "gst", "tax", "money", "debited", "charged",
        "app", "software", "ota", "update", "login", "bluetooth", "screen", "infotainment", "crash", "crashes", "frozen", "error", "code",
        "account", "password", "email", "profile", "reset", "otp", "locked", "unlock",
        "motor", "brake", "brakes", "braking", "regen", "limp", "stall", "stalled", "power", "speed", "range", "drains", "drain",
        "eco", "sport", "mode", "torque", "drive", "driving",
        "service", "servicing", "maintenance", "warranty", "recall", "dealer", "repair", "technician", "appointment", "workshop",
        "overheat", "overheating", "thermal", "smoke", "fire", "spark", "sparks", "noise", "whining", "mcb", "trip", "trips",
    }
)


@dataclass
class PredictionResult:
    original_message: str
    cleaned_message: str
    predicted_category: str
    predicted_priority: str
    predicted_sentiment: str
    detected_language: str
    response_language: str
    category_confidence: float
    priority_confidence: float
    sentiment_confidence: float
    overall_confidence: float
    suggested_response: str
    needs_clarification: bool
    is_supported_language: bool
    status: str  # "ok", "empty", "unclear", "low_confidence", "unsupported_language"
    ticket_recommendation: bool = False
    ticket_intent: str = "troubleshooting"
    requires_confirmation: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class EVPredictionEngine:
    """Singleton-friendly prediction engine backed by custom Joblib models."""

    def __init__(self, models_dir: Optional[Path] = None) -> None:
        self.models_dir = Path(models_dir) if models_dir else DEFAULT_MODELS_DIR
        self.vectorizer = None
        self.label_encoders = None
        self.category_model = None
        self.priority_model = None
        self.sentiment_model = None
        self._loaded = False

    @property
    def is_loaded(self) -> bool:
        return self._loaded

    def load_models(self) -> None:
        """Load all trained Joblib artifacts into memory."""
        self.vectorizer = joblib.load(self.models_dir / "vectorizer.joblib")
        self.label_encoders = joblib.load(self.models_dir / "label_encoders.joblib")
        self.category_model = joblib.load(self.models_dir / "category_model.joblib")
        self.priority_model = joblib.load(self.models_dir / "priority_model.joblib")
        self.sentiment_model = joblib.load(self.models_dir / "sentiment_model.joblib")
        self._loaded = True

    def _predict_single(self, model: Any, X: Any, encoder_key: str) -> tuple[str, float]:
        probs = model.predict_proba(X)[0]
        best_idx = int(np.argmax(probs))
        confidence = round(float(probs[best_idx]), 4)
        label = str(self.label_encoders[encoder_key].inverse_transform([best_idx])[0])
        return label, confidence

    def _disambiguate_category(
        self,
        raw_message: str,
        X: Any,
        cat_label: str,
        cat_conf: float,
    ) -> tuple[str, float]:
        """Resolve cross-category overlap (e.g. 'wallet debited for charging') when ML confidence is moderate."""
        if cat_conf >= AMBIGUOUS_CATEGORY_THRESHOLD:
            return cat_label, cat_conf

        msg = raw_message.lower()
        target_override: Optional[str] = None
        if any(k in msg for k in ("wallet", "debited", "deducted", "refund", "twice", "duplicate", "invoice", "gst", "upi", "payment", "billing")):
            target_override = "Payment or refund"
        elif any(k in msg for k in ("otp", "password", "forgot password", "sign up", "register", "locked account", "log in", "login", "sign in")):
            if not any(k in msg for k in ("app crash", "crashes", "won't open", "loading")):
                target_override = "Account"
        elif any(k in msg for k in ("app crash", "crashes", "mobile app", "bluetooth", "ota", "firmware")):
            target_override = "App problem"
        elif any(k in msg for k in ("wallbox", "mcb", "plug in", "charging gun", "dc fast", "rfid")):
            target_override = "Charging"

        if target_override and target_override != cat_label:
            classes = list(self.label_encoders["category"].classes_)
            if target_override in classes:
                probs = self.category_model.predict_proba(X)[0]
                idx = classes.index(target_override)
                return target_override, round(float(max(cat_conf, probs[idx])), 4)

        return cat_label, cat_conf

    def _log_prediction_debug(
        self,
        user_message: str,
        predicted_category: str,
        predicted_priority: str,
        predicted_sentiment: str,
        category_confidence: float,
        selected_response_type: str,
    ) -> None:
        """Log structured ML prediction & response selection metadata for backend debugging only."""
        debug_payload = {
            "user_message": user_message,
            "predicted_category": predicted_category,
            "predicted_priority": predicted_priority,
            "predicted_sentiment": predicted_sentiment,
            "category_confidence": category_confidence,
            "selected_response_type": selected_response_type,
        }
        logger.info("ML_RESPONSE_DEBUG %s", json.dumps(debug_payload, ensure_ascii=False))

    def predict(
        self,
        message: str,
        preferred_language: Optional[str] = None,
        previously_declined: bool = False,
    ) -> PredictionResult:
        """Run end-to-end language detection, NLP cleaning, ML inference, and template lookup."""
        if not self._loaded:
            self.load_models()

        raw_msg = message if isinstance(message, str) else ""
        stripped = raw_msg.strip()
        resp_lang_pref = preferred_language if preferred_language in SUPPORTED_LANGUAGES else None

        # 1. Empty message check
        if not stripped:
            lang = resp_lang_pref or "English"
            return PredictionResult(
                original_message=raw_msg,
                cleaned_message="",
                predicted_category="General Inquiry",
                predicted_priority="Low",
                predicted_sentiment="Neutral",
                detected_language=lang,
                response_language=lang,
                category_confidence=0.0,
                priority_confidence=0.0,
                sentiment_confidence=0.0,
                overall_confidence=0.0,
                suggested_response=get_response_template("", lang, state="empty"),
                needs_clarification=True,
                is_supported_language=True,
                status="empty",
            )

        # 2. Language detection
        detected_lang, is_supported = detect_language(stripped, preferred_language=resp_lang_pref)
        if not is_supported:
            return PredictionResult(
                original_message=raw_msg,
                cleaned_message="",
                predicted_category="General Inquiry",
                predicted_priority="Low",
                predicted_sentiment="Neutral",
                detected_language=detected_lang,
                response_language=resp_lang_pref or "English",
                category_confidence=0.0,
                priority_confidence=0.0,
                sentiment_confidence=0.0,
                overall_confidence=0.0,
                suggested_response=get_response_template("", "English", state="unsupported"),
                needs_clarification=True,
                is_supported_language=False,
                status="unsupported_language",
            )

        response_lang = resp_lang_pref or detected_lang

        # 2.5 Intent detection (independent of ML priority)
        raw_intent = detect_ticket_intent(stripped)
        decision = evaluate_ticket_recommendation(raw_intent, previously_declined=previously_declined)

        # Handle conversational control intents (decline / explicit ticket / status enquiry) cleanly
        if raw_intent in {"decline_ticket", "ticket_creation_request", "human_support_request", "ticket_status_enquiry", "confirm_ticket"}:
            return PredictionResult(
                original_message=raw_msg,
                cleaned_message=clean_text(stripped, language=detected_lang),
                predicted_category="General Inquiry",
                predicted_priority="Low",
                predicted_sentiment="Neutral",
                detected_language=detected_lang,
                response_language=response_lang,
                category_confidence=1.0,
                priority_confidence=1.0,
                sentiment_confidence=1.0,
                overall_confidence=1.0,
                suggested_response=get_response_template(
                    "General Inquiry",
                    response_lang,
                    state="normal",
                    ticket_intent=decision.ticket_intent,
                    requires_confirmation=decision.requires_confirmation,
                ),
                needs_clarification=False,
                is_supported_language=True,
                status="ok",
                ticket_recommendation=decision.ticket_recommendation,
                ticket_intent=decision.ticket_intent,
                requires_confirmation=decision.requires_confirmation,
            )

        # 3. Clean & check for unclear/too-short/numbers-only/symbols-only input
        cleaned = clean_text(stripped, language=detected_lang)
        tokens = tokenize_text(stripped, language=detected_lang)
        has_alpha = any(ch.isalpha() for ch in cleaned)
        if len(cleaned) < 3 or len(tokens) < 2 or not has_alpha:
            return PredictionResult(
                original_message=raw_msg,
                cleaned_message=cleaned,
                predicted_category="General Inquiry",
                predicted_priority="Low",
                predicted_sentiment="Neutral",
                detected_language=detected_lang,
                response_language=response_lang,
                category_confidence=0.0,
                priority_confidence=0.0,
                sentiment_confidence=0.0,
                overall_confidence=0.0,
                suggested_response=get_response_template("", response_lang, state="low_confidence"),
                needs_clarification=True,
                is_supported_language=True,
                status="unclear",
            )

        # 4. Vectorize and check word-level vocabulary overlap (catches random gibberish)
        word_vec = self.vectorizer.transformer_list[0][1].transform([cleaned])
        X = self.vectorizer.transform([cleaned])
        if X.nnz == 0 or (detected_lang == "English" and word_vec.nnz == 0):
            return PredictionResult(
                original_message=raw_msg,
                cleaned_message=cleaned,
                predicted_category="General Inquiry",
                predicted_priority="Low",
                predicted_sentiment="Neutral",
                detected_language=detected_lang,
                response_language=response_lang,
                category_confidence=0.0,
                priority_confidence=0.0,
                sentiment_confidence=0.0,
                overall_confidence=0.0,
                suggested_response=get_response_template("", response_lang, state="low_confidence"),
                needs_clarification=True,
                is_supported_language=True,
                status="unclear",
            )

        cat_label, cat_conf = self._predict_single(self.category_model, X, "category")
        cat_label, cat_conf = self._disambiguate_category(stripped, X, cat_label, cat_conf)
        pri_label, pri_conf = self._predict_single(self.priority_model, X, "priority")
        sen_label, sen_conf = self._predict_single(self.sentiment_model, X, "sentiment")

        overall_conf = round((cat_conf + pri_conf + sen_conf) / 3.0, 4)

        # 5. Low-confidence or unrelated non-EV English text fallback
        has_ev_hint = (detected_lang != "English") or any(tok in EV_DOMAIN_HINTS for tok in tokens)
        if not has_ev_hint or cat_conf < LOW_CONFIDENCE_THRESHOLD:
            fallback_text, resp_type = get_response_with_type("", response_lang, state="low_confidence")
            self._log_prediction_debug(stripped, cat_label, pri_label, sen_label, cat_conf, resp_type)
            return PredictionResult(
                original_message=raw_msg,
                cleaned_message=cleaned,
                predicted_category=cat_label,
                predicted_priority=pri_label,
                predicted_sentiment=sen_label,
                detected_language=detected_lang,
                response_language=response_lang,
                category_confidence=cat_conf,
                priority_confidence=pri_conf,
                sentiment_confidence=sen_conf,
                overall_confidence=overall_conf,
                suggested_response=fallback_text,
                needs_clarification=True,
                is_supported_language=True,
                status="low_confidence",
            )

        response_text, resp_type = get_response_with_type(
            cat_label,
            response_lang,
            state="normal",
            priority=pri_label,
            sentiment=sen_label,
            message=stripped,
            ticket_intent=decision.ticket_intent,
            requires_confirmation=decision.requires_confirmation,
        )
        self._log_prediction_debug(stripped, cat_label, pri_label, sen_label, cat_conf, resp_type)

        return PredictionResult(
            original_message=raw_msg,
            cleaned_message=cleaned,
            predicted_category=cat_label,
            predicted_priority=pri_label,
            predicted_sentiment=sen_label,
            detected_language=detected_lang,
            response_language=response_lang,
            category_confidence=cat_conf,
            priority_confidence=pri_conf,
            sentiment_confidence=sen_conf,
            overall_confidence=overall_conf,
            suggested_response=response_text,
            needs_clarification=False,
            is_supported_language=True,
            status="ok",
            ticket_recommendation=decision.ticket_recommendation,
            ticket_intent=decision.ticket_intent,
            requires_confirmation=decision.requires_confirmation,
        )
