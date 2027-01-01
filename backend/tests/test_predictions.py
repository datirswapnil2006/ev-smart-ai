"""Phase 4 tests for EVPredictionEngine against the user-provided CSV trained models."""

import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.ml.prediction_engine import EVPredictionEngine

engine = EVPredictionEngine()
engine.load_models()


@pytest.mark.parametrize(
    "message,expected_category",
    [
        ("Battery health report not loading and traction battery overheating.", "Battery Issues"),
        ("RFID card not recognised at public DC fast charger and charging session failed.", "Charging Issues"),
        ("Duplicate billing fee on my invoice and payment refund not received.", "Payment and Billing"),
        ("Infotainment screen frozen after OTA software update and bluetooth disconnected.", "Software and Application Issues"),
        ("Vehicle suddenly stalled and lost power on highway with limp mode warning.", "Vehicle Performance"),
        ("Scheduled maintenance appointment at service center delayed with warranty issue.", "Service and Maintenance"),
    ],
)
def test_all_six_categories_english(message, expected_category):
    res = engine.predict(message)
    assert res.detected_language == "English"
    assert res.predicted_category == expected_category
    assert 0.0 < res.category_confidence <= 1.0
    assert 0.0 < res.overall_confidence <= 1.0
    assert len(res.suggested_response) > 20


@pytest.mark.parametrize(
    "language,message",
    [
        ("English", "EV charger not working at station."),
        ("Hindi", "चार्जर लगाने के बाद भी मेरी इलेक्ट्रिक कार चार्ज नहीं हो रही है।"),
        ("Marathi", "माझ्या ईव्हीची बॅटरी 80% वरून 20% पर्यंत फक्त 25 किमीमध्येच संपते."),
        ("Bengali", "চার্জার লাগানোর পরও আমার ইলেকট্রিক গাড়ি চার্জ হচ্ছে না।"),
        ("Tamil", "சார்ஜர் இணைத்த பிறகும் என் மின்சார கார் சார்ஜ் ஆகவில்லை."),
        ("Telugu", "చార్జర్ పెట్టిన తర్వాత కూడా నా ఎలక్ట్రిక్ కారు ఛార్జ్ కావడం లేదు."),
        ("Kannada", "ಚಾರ್ಜರ್ ಹಾಕಿದ ನಂತರವೂ ನನ್ನ ಎಲೆಕ್ಟ್ರಿಕ್ ಕಾರು ಚಾರ್ಜ್ ಆಗುತ್ತಿಲ್ಲ."),
        ("Malayalam", "ചാർജർ കണക്ട് ചെയ്തിട്ടും എന്റെ ഇലക്ട്രിക് കാർ ചാർജ് ആകുന്നില്ല."),
        ("Gujarati", "ચાર્જર લગાવ્યા પછી પણ મારી ઇલેક્ટ્રિક કાર ચાર્જ થતી નથી."),
        ("Punjabi", "ਚਾਰਜਰ ਲਗਾਉਣ ਤੋਂ ਬਾਅਦ ਵੀ ਮੇਰੀ ਇਲੈਕਟ੍ਰਿਕ ਕਾਰ ਚਾਰਜ ਨਹੀਂ ਹੋ ਰਹੀ।"),
        ("Turkish", "Elektrikli aracım şarj istasyonunda şarj olmuyor."),
        ("Persian", "خودروی برقی من پس از اتصال شارژر شارژ نمی‌شود."),
    ],
)
def test_all_twelve_languages_detection_and_localized_response(language, message):
    res = engine.predict(message)
    assert res.is_supported_language is True
    assert res.detected_language == language
    assert res.response_language == language
    assert res.status == "ok"
    assert res.overall_confidence > 0.0
    assert len(res.suggested_response) > 10


def test_persian_battery_drain_and_arabic_normalization():
    persian_msg = "باتری خودروی برقی من خیلی سریع خالی می‌شود. چه کاری باید انجام دهم؟"
    res = engine.predict(persian_msg)
    assert res.status == "ok"
    assert res.detected_language == "Persian"
    assert res.response_language == "Persian"
    assert res.predicted_category == "Battery Issues"
    assert res.predicted_priority in {"Medium", "High"}
    assert res.predicted_sentiment == "Negative"
    assert res.category_confidence > 0.4
    assert res.overall_confidence > 0.4

    # Arabic Yeh/Kaf variant normalization check
    arabic_variant = "باتري خودروي برقي من خيلي سريع خالي ميشود؟"
    res_var = engine.predict(arabic_variant)
    assert res_var.detected_language == "Persian"
    assert res_var.predicted_category == "Battery Issues"


def test_different_questions_same_category_get_distinct_answers():
    r1 = engine.predict("My EV battery drains from 80% to 20% very fast.")
    r2 = engine.predict("Battery thermal overheating warning light is red and smells like smoke.")
    assert r1.predicted_category == r2.predicted_category == "Battery Issues"
    assert r1.suggested_response != r2.suggested_response


def test_edge_cases_empty_unclear_unsupported():
    empty_res = engine.predict("   ")
    assert empty_res.status == "empty"
    assert empty_res.needs_clarification is True

    unclear_res = engine.predict("hi")
    assert unclear_res.status == "unclear"
    assert unclear_res.needs_clarification is True

    oov_res = engine.predict("zzzzxqvwtplm asdfghjkl")
    assert oov_res.status in {"unclear", "low_confidence"}
    assert oov_res.needs_clarification is True

    num_sym_res = engine.predict("123456 7890 !@#$%^&*")
    assert num_sym_res.status == "unclear"
    assert num_sym_res.needs_clarification is True

    unrelated_res = engine.predict("I like eating pizza and watching movies on Sunday")
    assert unrelated_res.status in {"unclear", "low_confidence"}
    assert unrelated_res.needs_clarification is True

    unsupported_res = engine.predict("私の電気自動車が充電できません")
    assert unsupported_res.status == "unsupported_language"
    assert unsupported_res.is_supported_language is False
    assert unsupported_res.detected_language == "Unsupported"

    pref_res = engine.predict("EV charger not working at charging station.", preferred_language="Hindi")
    assert pref_res.detected_language == "English"
    assert pref_res.response_language == "Hindi"
