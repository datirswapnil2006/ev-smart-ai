"""Phase 8 multilingual completeness and response template verification tests."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.ml.language_config import SUPPORTED_LANGUAGES, detect_language
from app.ml.response_templates import FALLBACK_TEMPLATES, RESPONSE_TEMPLATES, get_response_template

CATEGORIES = [
    "Battery Issues",
    "Charging Issues",
    "Payment and Billing",
    "Software and Application Issues",
    "Vehicle Performance",
    "Service and Maintenance",
]


def test_all_72_category_language_templates_present():
    assert len(SUPPORTED_LANGUAGES) == 12
    for lang in SUPPORTED_LANGUAGES:
        assert lang in RESPONSE_TEMPLATES, f"Missing language templates for {lang}"
        for cat in CATEGORIES:
            tmpl = get_response_template(cat, lang, state="normal")
            assert isinstance(tmpl, str) and len(tmpl.strip()) >= 20, f"Empty/short template for {lang} / {cat}"


def test_fallback_templates_for_all_languages():
    for state in ("empty", "low_confidence"):
        assert state in FALLBACK_TEMPLATES
        for lang in SUPPORTED_LANGUAGES:
            tmpl = get_response_template("", lang, state=state)
            assert isinstance(tmpl, str) and len(tmpl.strip()) >= 15


def test_hindi_vs_marathi_devanagari_disambiguation():
    hi_lang, hi_ok = detect_language("मेरी ईवी की बैटरी 80% से 20% तक खत्म हो जाती है।")
    mr_lang, mr_ok = detect_language("माझ्या ईव्हीची बॅटरी 80% वरून 20% पर्यंत संपते.")
    assert hi_ok and hi_lang == "Hindi"
    assert mr_ok and mr_lang == "Marathi"


def test_turkish_and_persian_detection():
    tr_lang, tr_ok = detect_language("Elektrikli aracım şarj olmuyor, lütfen yardım edin.")
    fa_lang, fa_ok = detect_language("خودروی برقی من شارژ نمی‌شود، لطفاً کمک کنید.")
    assert tr_ok and tr_lang == "Turkish"
    assert fa_ok and fa_lang == "Persian"
