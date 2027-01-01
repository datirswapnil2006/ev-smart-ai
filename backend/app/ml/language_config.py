"""
Language configuration and automatic script-based language detection
for the 10 supported languages of EV Smart AI.
"""

from __future__ import annotations

import re
from typing import Optional, Tuple

SUPPORTED_LANGUAGES = [
    "English",
    "Hindi",
    "Marathi",
    "Bengali",
    "Tamil",
    "Telugu",
    "Kannada",
    "Malayalam",
    "Gujarati",
    "Punjabi",
    "Turkish",
    "Persian",
]

# Unicode block ranges for non-Latin scripts
SCRIPT_RANGES = {
    "Devanagari": (0x0900, 0x097F),
    "Bengali": (0x0980, 0x09FF),
    "Punjabi": (0x0A00, 0x0A7F),    # Gurmukhi
    "Gujarati": (0x0A80, 0x0AFF),
    "Tamil": (0x0B80, 0x0BFF),
    "Telugu": (0x0C00, 0x0C7F),
    "Kannada": (0x0C80, 0x0CFF),
    "Malayalam": (0x0D00, 0x0D7F),
    "Persian": (0x0600, 0x06FF),    # Arabic/Persian script
}

TURKISH_CHARS = frozenset("çğıİöşüÇĞÖŞÜ")
TURKISH_MARKERS = frozenset(
    {
        "şarj", "batarya", "elektrikli", "araç", "ödeme", "uygulama", "servis",
        "değil", "lütfen", "merhaba", "teşekkürler", "arızalı", "çalışmıyor",
    }
)

# Distinguishing Marathi vs Hindi Devanagari markers
MARATHI_MARKERS = frozenset(
    {
        "माझ्या", "माझे", "माझी", "आहे", "नाही", "होत", "मध्ये", "वरून",
        "साठी", "बद्दल", "कृपया", "गाडी", "दिसत", "येत", "झाली", "केले",
        "नमस्कार", "धन्यवाद", "अजून", "काय", "कसा", "कोणती",
    }
)
HINDI_MARKERS = frozenset(
    {
        "मेरी", "मेरा", "मेरे", "है", "हैं", "नहीं", "रही", "रहा", "में",
        "से", "के", "लिए", "कृपया", "गाड़ी", "दिख", "गई", "हो", "क्या",
        "नमस्ते", "धन्यवाद", "अभी", "कैसे", "कौन",
    }
)


def detect_language(text: str, preferred_language: Optional[str] = None) -> Tuple[str, bool]:
    """
    Detect the language of `text` using Unicode script analysis and
    Hindi/Marathi lexical markers.

    Returns:
        (detected_language, is_supported)
        If an unsupported non-Latin script is detected, returns ("Unsupported", False).
    """
    if not text or not text.strip():
        lang = preferred_language if preferred_language in SUPPORTED_LANGUAGES else "English"
        return lang, True

    script_counts = {name: 0 for name in SCRIPT_RANGES}
    latin_count = 0
    other_alpha_count = 0

    for ch in text:
        if not ch.isalpha():
            continue
        cp = ord(ch)
        matched = False
        for name, (start, end) in SCRIPT_RANGES.items():
            if start <= cp <= end:
                script_counts[name] += 1
                matched = True
                break
        if matched:
            continue
        if ("A" <= ch <= "Z") or ("a" <= ch <= "z") or (ch in TURKISH_CHARS):
            latin_count += 1
        else:
            other_alpha_count += 1

    # Check if an unsupported non-Latin script dominates
    max_indic_script = max(script_counts, key=script_counts.get)
    max_indic_count = script_counts[max_indic_script]

    if other_alpha_count > max(latin_count, max_indic_count) and other_alpha_count >= 2:
        return "Unsupported", False

    if max_indic_count >= 2:
        if max_indic_script == "Devanagari":
            tokens = set(re.findall(r"[\u0900-\u097F]+", text))
            mr_hits = len(tokens & MARATHI_MARKERS)
            hi_hits = len(tokens & HINDI_MARKERS)
            if mr_hits > hi_hits:
                return "Marathi", True
            if hi_hits > mr_hits:
                return "Hindi", True
            if preferred_language in ("Hindi", "Marathi"):
                return preferred_language, True
            return "Hindi", True
        return max_indic_script, True

    if latin_count >= 1:
        if any(ch in TURKISH_CHARS for ch in text):
            return "Turkish", True
        latin_tokens = set(re.findall(r"[a-zA-ZçğıİöşüÇĞÖŞÜ]+", text.lower()))
        if latin_tokens & TURKISH_MARKERS:
            return "Turkish", True
        return "English", True

    # Numeric/punctuation only
    lang = preferred_language if preferred_language in SUPPORTED_LANGUAGES else "English"
    return lang, True
