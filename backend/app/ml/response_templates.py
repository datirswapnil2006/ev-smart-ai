"""
Predefined multilingual response templates for all 6 EV support categories
and fallback/clarification states across all 10 supported languages.
"""

from __future__ import annotations

from typing import Dict

# Category templates keyed by language -> category
RESPONSE_TEMPLATES: Dict[str, Dict[str, str]] = {
    "English": {
        "Battery Issues": (
            "We understand you are experiencing a battery issue with your EV. "
            "Please avoid deep discharges, monitor any dashboard thermal warnings, "
            "and try a full AC slow charge to recalibrate the Battery Management System (BMS)."
        ),
        "Charging Issues": (
            "We understand that your EV is experiencing a charging issue. "
            "Please inspect the charging connector, check the power supply/MCB, and verify the vehicle charging port status."
        ),
        "Payment and Billing": (
            "We are sorry for the billing or payment inconvenience. "
            "Please check your recent transaction history and keep your transaction ID and charging session timestamp handy for verification."
        ),
        "Account": (
            "We can help with your EV account access. "
            "Please verify your registered email or phone number, check for any verification OTP in spam/SMS, and try signing in again."
        ),
        "Software and Application Issues": (
            "We understand you are facing a software or mobile app issue. "
            "Please ensure your EV app and vehicle firmware are on the latest version, clear the app cache, and restart the app."
        ),
        "Vehicle Performance": (
            "We take vehicle performance and safety concerns seriously. "
            "If you notice limp mode, abnormal motor noise, or braking changes, please drive cautiously and pull over safely if needed."
        ),
        "Service and Maintenance": (
            "We are happy to assist with your EV service, warranty, or maintenance request. "
            "Please keep your vehicle registration number (VIN) and preferred service center details ready."
        ),
    },
    "Hindi": {
        "Battery Issues": (
            "हम समझते हैं कि आपको अपनी ईवी की बैटरी में समस्या आ रही है। "
            "कृपया बैटरी चेतावनी लाइट पर ध्यान दें और बीएमएस जांच के लिए सपोर्ट टिकट बनाएं।"
        ),
        "Charging Issues": (
            "हम समझते हैं कि आपकी ईवी चार्जिंग में समस्या आ रही है। "
            "कृपया चार्जर कनेक्टर, एमसीबी और चार्जिंग स्टेटस जांचें। समस्या बनी रहने पर सपोर्ट टिकट बनाएं।"
        ),
        "Payment and Billing": (
            "बिलिंग या पेमेंट में हुई असुविधा के लिए खेद है। "
            "कृपया अपना ट्रांजैक्शन आईडी तैयार रखें और रिफंड/जांच के लिए सपोर्ट टिकट बनाएं।"
        ),
        "Software and Application Issues": (
            "हम समझते हैं कि आपको ईवी ऐप या सॉफ्टवेयर में समस्या आ रही है। "
            "कृपया ऐप अपडेट जांचें और दोबारा लॉगिन करें। समस्या जारी रहने पर सपोर्ट टिकट बनाएं।"
        ),
        "Vehicle Performance": (
            "वाहन के प्रदर्शन और सुरक्षा से जुड़ी समस्या को हम गंभीरता से लेते हैं। "
            "कृपया सुरक्षित रूप से गाड़ी रोकें और तुरंत जांच के लिए सपोर्ट टिकट बनाएं।"
        ),
        "Service and Maintenance": (
            "हम आपकी ईवी सर्विस और मेंटेनेंस अनुरोध में सहायता के लिए तैयार हैं। "
            "कृपया अपनी पसंदीदा तारीख और सर्विस सेंटर के लिए सपोर्ट टिकट बनाएं।"
        ),
    },
    "Marathi": {
        "Battery Issues": (
            "तुमच्या ईव्हीच्या बॅटरीमध्ये समस्या येत असल्याचे आम्ही समजतो. "
            "कृपया डॅशबोर्डवरील अलर्ट तपासा आणि बीएमएस तपासणीसाठी सपोर्ट तिकीट तयार करा."
        ),
        "Charging Issues": (
            "तुमच्या ईव्ही चार्जिंगमध्ये अडचण येत असल्याचे आम्ही समजतो. "
            "कृपया चार्जर कनेक्टर आणि एमसीबी तपासा. समस्या कायम राहिल्यास सपोर्ट तिकीट तयार करा."
        ),
        "Payment and Billing": (
            "पेमेंट किंवा बिलातील अडचणीबद्दल आम्ही दिलगीर आहोत. "
            "कृपया व्यवहार क्रमांक (Transaction ID) देऊन परताव्यासाठी सपोर्ट तिकीट तयार करा."
        ),
        "Software and Application Issues": (
            "तुम्हाला ईव्ही मोबाईल अॅप किंवा सॉफ्टवेअरमध्ये समस्या येत आहे. "
            "कृपया अॅप अपडेट तपासा आणि समस्येच्या निराकरणासाठी सपोर्ट तिकीट तयार करा."
        ),
        "Vehicle Performance": (
            "गाडीच्या कार्यक्षमतेबाबतची तुमची तक्रार महत्त्वाची आहे. "
            "कृपया सुरक्षितपणे गाडी बाजूला घ्या आणि त्वरित तपासणीसाठी सपोर्ट तिकीट तयार करा."
        ),
        "Service and Maintenance": (
            "तुमच्या ईव्ही सर्व्हिस आणि देखभालीच्या विनंतीसाठी आम्ही मदत करण्यास तयार आहोत. "
            "कृपया अधिक मदतीसाठी सपोर्ट तिकीट तयार करा."
        ),
    },
    "Bengali": {
        "Battery Issues": (
            "আপনার ইভির ব্যাটারিতে সমস্যা হচ্ছে বুঝতে পেরেছি। "
            "অনুগ্রহ করে ড্যাশবোর্ডের সতর্কতা লক্ষ্য করুন এবং বিএমএস পরীক্ষার জন্য একটি সাপোর্ট টিকিট তৈরি করুন।"
        ),
        "Charging Issues": (
            "আপনার ইভি চার্জিংয়ে সমস্যা হচ্ছে বুঝতে পেরেছি। "
            "অনুগ্রহ করে চার্জার সংযোগ ও এমসিবি পরীক্ষা করুন। সমস্যা থাকলে সাপোর্ট টিকিট তৈরি করুন।"
        ),
        "Payment and Billing": (
            "পেমেন্ট বা বিলিং সমস্যার জন্য আমরা দুঃখিত। "
            "আপনার ট্রানজ্যাকশন আইডি সহ রিফান্ড যাচাইয়ের জন্য একটি সাপোর্ট টিকিট তৈরি করুন।"
        ),
        "Software and Application Issues": (
            "আপনার ইভি অ্যাপ বা সফটওয়্যারে সমস্যা হচ্ছে বুঝতে পেরেছি। "
            "অনুগ্রহ করে অ্যাপ আপডেট পরীক্ষা করুন এবং প্রয়োজনে সাপোর্ট টিকিট তৈরি করুন।"
        ),
        "Vehicle Performance": (
            "গাড়ির পারফরম্যান্স ও নিরাপত্তা সংক্রান্ত বিষয়টি আমরা গুরুত্বের সাথে দেখছি। "
            "অনুগ্রহ করে নিরাপদ স্থানে গাড়ি থামিয়ে দ্রুত পরীক্ষার জন্য সাপোর্ট টিকিট তৈরি করুন।"
        ),
        "Service and Maintenance": (
            "আপনার ইভি সার্ভিস ও রক্ষণাবেক্ষণের অনুরোধে সাহায্য করতে আমরা প্রস্তুত। "
            "অনুগ্রহ করে বিস্তারিত জানাতে একটি সাপোর্ট টিকিট তৈরি করুন।"
        ),
    },
    "Tamil": {
        "Battery Issues": (
            "உங்கள் EV பேட்டரியில் சிக்கல் உள்ளதை நாங்கள் புரிந்துகொள்கிறோம். "
            "தயவுசெய்து டாஷ்போர்டு எச்சரிக்கையை சரிபார்த்து, BMS பரிசோதனைக்கு சப்போர்ட் டிக்கெட் உருவாக்கவும்."
        ),
        "Charging Issues": (
            "உங்கள் EV சார்ஜிங்கில் சிக்கல் உள்ளதை நாங்கள் புரிந்துகொள்கிறோம். "
            "சார்ஜர் இணைப்பு மற்றும் MCB-ஐ சரிபார்க்கவும். சிக்கல் தொடர்ந்தால் சப்போர்ட் டிக்கெட் உருவாக்கவும்."
        ),
        "Payment and Billing": (
            "கட்டணம் அல்லது பில்லிங் சிரமத்திற்கு வருந்துகிறோம். "
            "பரிவர்த்தனை எண்ணுடன் (Transaction ID) பணம் திரும்பப் பெற சப்போர்ட் டிக்கெட் உருவாக்கவும்."
        ),
        "Software and Application Issues": (
            "உங்கள் EV மொபைல் ஆப் அல்லது மென்பொருளில் சிக்கல் உள்ளதை அறிகிறோம். "
            "ஆப் அப்டேட்டை சரிபார்த்து, தீர்வுக்கு சப்போர்ட் டிக்கெட் உருவாக்கவும்."
        ),
        "Vehicle Performance": (
            "வாகனத்தின் செயல்திறன் மற்றும் பாதுகாப்பு குறித்து நாங்கள் தீவிரமாக கவனம் செலுத்துகிறோம். "
            "பாதுகாப்பாக வாகனத்தை நிறுத்தி உடனடி பரிசோதனைக்கு சப்போர்ட் டிக்கெட் உருவாக்கவும்."
        ),
        "Service and Maintenance": (
            "உங்கள் EV சர்வீஸ் மற்றும் பராமரிப்பு கோரிக்கைக்கு உதவ நாங்கள் தயாராக உள்ளோம். "
            "தயவுசெய்து சப்போர்ட் டிக்கெட் உருவாக்கவும்."
        ),
    },
    "Telugu": {
        "Battery Issues": (
            "మీ EV బ్యాటరీలో సమస్య ఉన్నట్లు మేము అర్థం చేసుకున్నాము. "
            "దయచేసి డ్యాష్‌బోర్డ్ హెచ్చరికలను గమనించి, BMS తనిఖీ కోసం సపోర్ట్ టికెట్ క్రియేట్ చేయండి."
        ),
        "Charging Issues": (
            "మీ EV ఛార్జింగ్‌లో సమస్య ఉన్నట్లు మేము అర్థం చేసుకున్నాము. "
            "ఛార్జర్ కనెక్టర్ మరియు MCB ని తనిఖీ చేయండి. సమస్య కొనసాగితే సపోర్ట్ టికెట్ క్రియేట్ చేయండి."
        ),
        "Payment and Billing": (
            "చెల్లింపు లేదా బిల్లింగ్ అసౌకర్యానికి మేము చింతిస్తున్నాము. "
            "దయచేసి మీ ట్రాన్సాక్షన్ ఐడితో రీఫండ్ కోసం సపోర్ట్ టికెట్ క్రియేట్ చేయండి."
        ),
        "Software and Application Issues": (
            "మీరు EV యాప్ లేదా సాఫ్ట్‌వేర్ సమస్యను ఎదుర్కొంటున్నారని అర్థమైంది. "
            "దయచేసి యాప్ అప్‌డేట్ తనిఖీ చేసి, అవసరమైతే సపోర్ట్ టికెట్ క్రియేట్ చేయండి."
        ),
        "Vehicle Performance": (
            "వాహన పనితీరు మరియు భద్రతా సమస్యలను మేము తీవ్రంగా పరిగణిస్తాము. "
            "దయచేసి సురక్షితంగా వాహనాన్ని ఆపి, తక్షణ తనిఖీ కోసం సపోర్ట్ టికెట్ క్రియేట్ చేయండి."
        ),
        "Service and Maintenance": (
            "మీ EV సర్వీస్ మరియు మెయింటెనెన్స్ అభ్యర్థనలో సహాయం చేయడానికి మేము సిద్ధంగా ఉన్నాము. "
            "దయచేసి సపోర్ట్ టికెట్ క్రియేట్ చేయండి."
        ),
    },
    "Kannada": {
        "Battery Issues": (
            "ನಿಮ್ಮ EV ಬ್ಯಾಟರಿಯಲ್ಲಿ ಸಮಸ್ಯೆ ಇರುವುದನ್ನು ನಾವು ಅರ್ಥಮಾಡಿಕೊಂಡಿದ್ದೇವೆ. "
            "ದಯವಿಟ್ಟು ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಎಚ್ಚರಿಕೆ ಗಮನಿಸಿ ಮತ್ತು BMS ತಪಾಸಣೆಗಾಗಿ ಸಪೋರ್ಟ್ ಟಿಕೆಟ್ ರಚಿಸಿ."
        ),
        "Charging Issues": (
            "ನಿಮ್ಮ EV ಚಾರ್ಜಿಂಗ್‌ನಲ್ಲಿ ಸಮಸ್ಯೆ ಇರುವುದನ್ನು ನಾವು ಅರ್ಥಮಾಡಿಕೊಂಡಿದ್ದೇವೆ. "
            "ಚಾರ್ಜರ್ ಕನೆಕ್ಟರ್ ಮತ್ತು MCB ಪರಿಶೀಲಿಸಿ. ಸಮಸ್ಯೆ ಮುಂದುವರಿದರೆ ಸಪೋರ್ಟ್ ಟಿಕೆಟ್ ರಚಿಸಿ."
        ),
        "Payment and Billing": (
            "ಪಾವತಿ ಅಥವಾ ಬಿಲ್ಲಿಂಗ್ ಅನಾನುಕೂಲತೆಗಾಗಿ ನಾವು ವಿಷಾದಿಸುತ್ತೇವೆ. "
            "ಮರುಪಾವತಿ ಪರಿಶೀಲನೆಗಾಗಿ ದಯವಿಟ್ಟು ಸಪೋರ್ಟ್ ಟಿಕೆಟ್ ರಚಿಸಿ."
        ),
        "Software and Application Issues": (
            "ನಿಮ್ಮ EV ಆ್ಯಪ್ ಅಥವಾ ಸಾಫ್ಟ್‌ವೇರ್‌ನಲ್ಲಿ ಸಮಸ್ಯೆ ಇರುವುದನ್ನು ನಾವು ಗಮನಿಸಿದ್ದೇವೆ. "
            "ದಯವಿಟ್ಟು ಆ್ಯಪ್ ಅಪ್‌ಡೇಟ್ ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಸಪೋರ್ಟ್ ಟಿಕೆಟ್ ರಚಿಸಿ."
        ),
        "Vehicle Performance": (
            "ವಾಹನದ ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ಸುರಕ್ಷತೆಯ ಸಮಸ್ಯೆಗಳನ್ನು ನಾವು ಗಂಭೀರವಾಗಿ ಪರಿಗಣಿಸುತ್ತೇವೆ. "
            "ದಯವಿಟ್ಟು ಸುರಕ್ಷಿತವಾಗಿ ನಿಲ್ಲಿಸಿ ಮತ್ತು ತಕ್ಷಣದ ತಪಾಸಣೆಗಾಗಿ ಸಪೋರ್ಟ್ ಟಿಕೆಟ್ ರಚಿಸಿ."
        ),
        "Service and Maintenance": (
            "ನಿಮ್ಮ EV ಸರ್ವಿಸ್ ಮತ್ತು ನಿರ್ವಹಣಾ ವಿನಂತಿಗೆ ಸಹಾಯ ಮಾಡಲು ನಾವು ಸಿದ್ಧರಿದ್ದೇವೆ. "
            "ದಯವಿಟ್ಟು ಸಪೋರ್ಟ್ ಟಿಕೆಟ್ ರಚಿಸಿ."
        ),
    },
    "Malayalam": {
        "Battery Issues": (
            "നിങ്ങളുടെ EV ബാറ്ററിയിൽ പ്രശ്നമുണ്ടെന്ന് ഞങ്ങൾ മനസ്സിലാക്കുന്നു. "
            "ദയവായി ഡാഷ്‌ബോർഡ് മുന്നറിയിപ്പുകൾ പരിശോധിച്ച് BMS പരിശോധനയ്ക്കായി ഒരു സപ്പോർട്ട് ടിക്കറ്റ് സൃഷ്ടിക്കുക."
        ),
        "Charging Issues": (
            "നിങ്ങളുടെ EV ചാർജിംഗിൽ പ്രശ്നമുണ്ടെന്ന് ഞങ്ങൾ മനസ്സിലാക്കുന്നു. "
            "ചാർജർ കണക്ടറും MCB-യും പരിശോധിക്കുക. പ്രശ്നം തുടരുകയാണെങ്കിൽ സപ്പോർട്ട് ടിക്കറ്റ് സൃഷ്ടിക്കുക."
        ),
        "Payment and Billing": (
            "പേയ്‌മെന്റ് അല്ലെങ്കിൽ ബില്ലിംഗ് ബുദ്ധിമുട്ടിൽ ഞങ്ങൾ ഖേദിക്കുന്നു. "
            "റീഫണ്ട് പരിശോധനയ്ക്കായി ദയവായി സപ്പോർട്ട് ടിക്കറ്റ് സൃഷ്ടിക്കുക."
        ),
        "Software and Application Issues": (
            "EV മൊബൈൽ ആപ്പിലോ സോഫ്റ്റ്‌വെയറിലോ പ്രശ്നമുണ്ടെന്ന് ഞങ്ങൾ മനസ്സിലാക്കുന്നു. "
            "ദയവായി ആപ്പ് അപ്‌ഡേറ്റ് പരിശോധിച്ച് സപ്പോർട്ട് ടിക്കറ്റ് സൃഷ്ടിക്കുക."
        ),
        "Vehicle Performance": (
            "വാഹനത്തിന്റെ പ്രകടനവും സുരക്ഷയുമായി ബന്ധപ്പെട്ട പ്രശ്നങ്ങൾ ഞങ്ങൾ ഗൗരവമായി കാണുന്നു. "
            "ദയവായി സുരക്ഷിതമായി നിർത്തി പരിശോധനയ്ക്കായി സപ്പോർട്ട് ടിക്കറ്റ് സൃഷ്ടിക്കുക."
        ),
        "Service and Maintenance": (
            "നിങ്ങളുടെ EV സർവീസ് അഭ്യർത്ഥനയിൽ സഹായിക്കാൻ ഞങ്ങൾ തയ്യാറാണ്. "
            "ദയവായി ഒരു സപ്പോർട്ട് ടിക്കറ്റ് സൃഷ്ടിക്കുക."
        ),
    },
    "Gujarati": {
        "Battery Issues": (
            "અમે સમજીએ છીએ કે તમારી EV ની બેટરીમાં સમસ્યા છે. "
            "કૃપા કરીને ડેશબોર્ડ ચેતવણી તપાસો અને BMS તપાસ માટે સપોર્ટ ટિકિટ બનાવો."
        ),
        "Charging Issues": (
            "અમે સમજીએ છીએ કે તમારી EV ચાર્જિંગમાં સમસ્યા છે. "
            "કૃપા કરીને ચાર્જર કનેક્ટર અને MCB તપાસો. સમસ્યા ચાલુ રહે તો સપોર્ટ ટિકિટ બનાવો."
        ),
        "Payment and Billing": (
            "પેમેન્ટ અથવા બિલિંગની અસુવિધા બદલ અમે દિલગીર છીએ. "
            "રિફંડની તપાસ માટે કૃપા કરીને સપોર્ટ ટિકિટ બનાવો."
        ),
        "Software and Application Issues": (
            "તમને EV મોબાઇલ એપ અથવા સોફ્ટવેરમાં સમસ્યા આવી રહી છે. "
            "કૃપા કરીને એપ અપડેટ તપાસો અને મદદ માટે સપોર્ટ ટિકિટ બનાવો."
        ),
        "Vehicle Performance": (
            "વાહનના પર્ફોર્મન્સ અને સલામતી અંગેની સમસ્યાને અમે ગંભીરતાથી લઈએ છીએ. "
            "કૃપા કરીને સુરક્ષિત રીતે વાહન રોકો અને તપાસ માટે સપોર્ટ ટિકિટ બનાવો."
        ),
        "Service and Maintenance": (
            "તમારી EV સર્વિસ અને મેન્ટેનન્સ વિનંતીમાં મદદ કરવા અમે તૈયાર છીએ. "
            "કૃપા કરીને સપોર્ટ ટિકિટ બનાવો."
        ),
    },
    "Punjabi": {
        "Battery Issues": (
            "ਅਸੀਂ ਸਮਝਦੇ ਹਾਂ ਕਿ ਤੁਹਾਡੀ EV ਦੀ ਬੈਟਰੀ ਵਿੱਚ ਸਮੱਸਿਆ ਆ ਰਹੀ ਹੈ। "
            "ਕਿਰਪਾ ਕਰਕੇ ਡੈਸ਼ਬੋਰਡ ਚੇਤਾਵਨੀ ਦੀ ਜਾਂਚ ਕਰੋ ਅਤੇ BMS ਜਾਂਚ ਲਈ ਸਪੋਰਟ ਟਿਕਟ ਬਣਾਓ।"
        ),
        "Charging Issues": (
            "ਅਸੀਂ ਸਮਝਦੇ ਹਾਂ ਕਿ ਤੁਹਾਡੀ EV ਚਾਰਜਿੰਗ ਵਿੱਚ ਸਮੱਸਿਆ ਆ ਰਹੀ ਹੈ। "
            "ਕਿਰਪਾ ਕਰਕੇ ਚਾਰਜਰ ਕਨੈਕਟਰ ਅਤੇ MCB ਦੀ ਜਾਂਚ ਕਰੋ। ਸਮੱਸਿਆ ਜਾਰੀ ਰਹਿਣ 'ਤੇ ਸਪੋਰਟ ਟਿਕਟ ਬਣਾਓ।"
        ),
        "Payment and Billing": (
            "ਭੁਗਤਾਨ ਜਾਂ ਬਿਲਿੰਗ ਦੀ ਅਸੁਵਿਧਾ ਲਈ ਸਾਨੂੰ ਖੇਦ ਹੈ। "
            "ਰਿਫੰਡ ਦੀ ਜਾਂਚ ਲਈ ਕਿਰਪਾ ਕਰਕੇ ਸਪੋਰਟ ਟਿਕਟ ਬਣਾਓ।"
        ),
        "Software and Application Issues": (
            "ਅਸੀਂ ਸਮਝਦੇ ਹਾਂ ਕਿ ਤੁਹਾਨੂੰ EV ਮੋਬਾਈਲ ਐਪ ਜਾਂ ਸਾਫਟਵੇਅਰ ਵਿੱਚ ਸਮੱਸਿਆ ਆ ਰਹੀ ਹੈ। "
            "ਕਿਰਪਾ ਕਰਕੇ ਐਪ ਅਪਡੇਟ ਦੀ ਜਾਂਚ ਕਰੋ ਅਤੇ ਸਪੋਰਟ ਟਿਕਟ ਬਣਾਓ।"
        ),
        "Vehicle Performance": (
            "ਵਾਹਨ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਅਤੇ ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਸਮੱਸਿਆ ਨੂੰ ਅਸੀਂ ਗੰਭੀਰਤਾ ਨਾਲ ਲੈਂਦੇ ਹਾਂ। "
            "ਕਿਰਪਾ ਕਰਕੇ ਸੁਰੱਖਿਅਤ ਤਰੀਕੇ ਨਾਲ ਗੱਡੀ ਰੋਕੋ ਅਤੇ ਜਾਂਚ ਲਈ ਸਪੋਰਟ ਟਿਕਟ ਬਣਾਓ।"
        ),
        "Service and Maintenance": (
            "ਅਸੀਂ ਤੁਹਾਡੀ EV ਸਰਵਿਸ ਬੇਨਤੀ ਵਿੱਚ ਮਦਦ ਕਰਨ ਲਈ ਤਿਆਰ ਹਾਂ। "
            "ਕਿਰਪਾ ਕਰਕੇ ਸਪੋਰਟ ਟਿਕਟ ਬਣਾਓ।"
        ),
    },
    "Turkish": {
        "Battery Issues": (
            "Elektrikli aracınızın bataryasıyla ilgili bir sorun yaşadığınızı anlıyoruz. "
            "Lütfen gösterge panelindeki termal uyarıları kontrol edin ve BMS teşhisi için bir destek talebi oluşturun."
        ),
        "Charging Issues": (
            "Elektrikli aracınızın şarjı ile ilgili bir sorun yaşadığınızı anlıyoruz. "
            "Lütfen şarj kablosunu, sigortayı (MCB) ve şarj durumunu kontrol edin. Sorun devam ederse destek talebi oluşturun."
        ),
        "Payment and Billing": (
            "Ödeme veya faturalandırma konusunda yaşadığınız aksaklık için üzgünüz. "
            "Lütfen işlem numaranızı hazır bulundurun ve iade incelemesi için bir destek talebi oluşturun."
        ),
        "Software and Application Issues": (
            "Mobil uygulama veya araç yazılımı ile ilgili bir sorun yaşadığınızı anlıyoruz. "
            "Lütfen uygulamanın ve araç yazılımının güncel olduğundan emin olun; sorun sürerse destek talebi oluşturun."
        ),
        "Vehicle Performance": (
            "Araç performansı ve güvenlik bildirimlerini ciddiyetle ele alıyoruz. "
            "Güvenli bir şekilde kenara çekin ve acil teknisyen incelemesi için bir destek talebi oluşturun."
        ),
        "Service and Maintenance": (
            "Elektrikli aracınızın servis ve bakım talebinde size yardımcı olmaktan memnuniyet duyarız. "
            "Lütfen tercih ettiğiniz servis merkezini belirterek bir destek talebi oluşturun."
        ),
    },
    "Persian": {
        "Battery Issues": (
            "متوجه هستیم که با باتری خودروی برقی خود دچار مشکل شده‌اید. "
            "لطفاً هشدارهای حرارتی داشبورد را بررسی کنید و برای بررسی BMS یک تیکت پشتیبانی ثبت نمایید."
        ),
        "Charging Issues": (
            "متوجه هستیم که خودروی برقی شما در شارژ شدن مشکل دارد. "
            "لطفاً اتصال شارژر و فیوز برق را بررسی کنید. در صورت ادامه مشکل، تیکت پشتیبانی ثبت نمایید."
        ),
        "Payment and Billing": (
            "بابت مشکل در پرداخت یا صورت‌حساب پوزش می‌طلبیم. "
            "لطفاً شناسه تراکنش خود را نگه دارید و برای بررسی و بازپرداخت، تیکت پشتیبانی ثبت کنید."
        ),
        "Software and Application Issues": (
            "متوجه هستیم که در نرم‌افزار یا اپلیکیشن موبایل خودرو با مشکل مواجه شده‌اید. "
            "لطفاً نسخه جدید اپلیکیشن را بررسی کنید و در صورت تداوم مشکل، تیکت پشتیبانی ثبت نمایید."
        ),
        "Vehicle Performance": (
            "ما مسائل مربوط به عملکرد و ایمنی خودرو را بسیار جدی می‌گیریم. "
            "لطفاً در مکانی امن توقف کنید و برای بررسی فوری تکنسین، تیکت پشتیبانی ثبت نمایید."
        ),
        "Service and Maintenance": (
            "با کمال میل در زمینه سرویس و نگهداری خودروی برقی به شما کمک می‌کنیم. "
            "لطفاً برای ثبت زمان و مرکز سرویس مورد نظر، تیکت پشتیبانی ایجاد کنید."
        ),
    },
}

FALLBACK_TEMPLATES: Dict[str, Dict[str, str]] = {
    "empty": {
        "English": "Please describe your EV issue so our support system can assist you.",
        "Hindi": "कृपया अपनी ईवी समस्या लिखें ताकि हम आपकी सहायता कर सकें।",
        "Marathi": "कृपया तुमची ईव्ही समस्या लिहा जेणेकरून आम्ही मदत करू शकू.",
        "Bengali": "অনুগ্রহ করে আপনার ইভি সমস্যাটি লিখুন যাতে আমরা সাহায্য করতে পারি।",
        "Tamil": "நாங்கள் உதவ உங்கள் EV பிரச்சனையைத் தெரிவிக்கவும்.",
        "Telugu": "మేము సహాయం చేయడానికి దయచేసి మీ EV సమస్యను వివరించండి.",
        "Kannada": "ನಾವು ಸಹಾಯ ಮಾಡಲು ದಯವಿಟ್ಟು ನಿಮ್ಮ EV ಸಮಸ್ಯೆಯನ್ನು ವಿವರಿಸಿ.",
        "Malayalam": "ഞങ്ങൾക്ക് സഹായിക്കാൻ ദയവായി നിങ്ങളുടെ EV പ്രശ്നം വിവരിക്കുക.",
        "Gujarati": "કૃપા કરીને તમારી EV સમસ્યા જણાવો જેથી અમે મદਦ કરી શકીએ.",
        "Punjabi": "ਕਿਰਪਾ ਕਰਕੇ ਆਪਣੀ EV ਸਮੱਸਿਆ ਲਿਖੋ ਤਾਂ ਜੋ ਅਸੀਂ ਮਦਦ ਕਰ ਸਕੀਏ।",
    },
    "low_confidence": {
        "English": (
            "I am not fully certain about your EV issue from the message provided. "
            "Could you please share more details (e.g., battery, charging, billing, app, performance, or service)?"
        ),
        "Hindi": (
            "आपके संदेश से समस्या पूरी तरह स्पष्ट नहीं है। "
            "कृपया थोड़ा और विवरण दें (जैसे बैटरी, चार्जिंग, बिलिंग, ऐप, परफॉर्मेंस या सर्विस)।"
        ),
        "Marathi": (
            "तुमच्या संदेशावरून समस्या पूर्णपणे स्पष्ट होत नाही. "
            "कृपया अधिक तपशील द्या (उदा. बॅटरी, चार्जिंग, बिलिंग, अॅप किंवा सर्व्हिस)."
        ),
        "Bengali": (
            "আপনার বার্তাটি থেকে সমস্যাটি পুরোপুরি স্পষ্ট নয়। "
            "অনুগ্রহ করে আরও কিছু তথ্য দিন (যেমন ব্যাটারি, চার্জিং, বিলিং, অ্যাপ বা সার্ভিস)।"
        ),
        "Tamil": (
            "உங்கள் செய்தியிலிருந்து சிக்கல் முழுமையாகத் தெளிவாகவில்லை. "
            "பேட்டரி, சார்ஜிங், பில்லிங், ஆப் அல்லது சர்வீஸ் குறித்து மேலும் விவரங்களைப் பகிரவும்."
        ),
        "Telugu": (
            "మీ సందేశం నుండి సమస్య పూర్తిగా స్పష్టంగా లేదు. "
            "దయచేసి మరిన్ని వివరాలు అందించండి (బ్యాటరీ, ఛార్జింగ్, బిల్లింగ్, యాప్ లేదా సర్వీస్)."
        ),
        "Kannada": (
            "ನಿಮ್ಮ ಸಂದೇಶದಿಂದ ಸಮಸ್ಯೆ ಸಂಪೂರ್ಣವಾಗಿ ಸ್ಪಷ್ಟವಾಗಿಲ್ಲ. "
            "ದಯವಿಟ್ಟು ಹೆಚ್ಚಿನ ವಿವರಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳಿ (ಬ್ಯಾಟರಿ, ಚಾರ್ಜಿಂಗ್, ಬಿಲ್ಲಿಂಗ್, ಆ್ಯಪ್ ಅಥವಾ ಸರ್ವಿಸ್)."
        ),
        "Malayalam": (
            "നിങ്ങളുടെ സന്ദേശത്തിൽ നിന്ന് പ്രശ്നം പൂർണ്ണമായി വ്യക്തമല്ല. "
            "ദയവായി കൂടുതൽ വിവരങ്ങൾ നൽകുക (ബാറ്ററി, ചാർജിംഗ്, ബില്ലിംഗ്, ആപ്പ് അല്ലെങ്കിൽ സർവീസ്)."
        ),
        "Gujarati": (
            "તમારા સંદેશથી સમસ્યા સંપૂર્ણ રીતે સ્પષ્ટ નથી. "
            "કૃપા કરીને વધુ વિગતો આપો (બેટરી, ચાર્જિંગ, બિલિંગ, એપ અથવા સર્વિસ)."
        ),
        "Punjabi": (
            "ਤੁਹਾਡੇ ਸੁਨੇਹੇ ਤੋਂ ਸਮੱਸਿਆ ਪੂਰੀ ਤਰ੍ਹਾਂ ਸਪੱਸ਼ਟ ਨਹੀਂ ਹੈ। "
            "ਕਿਰਪਾ ਕਰਕੇ ਹੋਰ ਵੇਰਵੇ ਸਾਂਝੇ ਕਰੋ (ਬੈਟਰੀ, ਚਾਰਜਿੰਗ, ਬਿਲਿੰਗ, ਐਪ ਜਾਂ ਸਰਵਿਸ)।"
        ),
        "Turkish": (
            "Gönderdiğiniz mesajdan sorununuz tam olarak anlaşılamadı. "
            "Lütfen daha fazla ayrıntı paylaşın (ör. batarya, şarj, fatura, uygulama veya servis)."
        ),
        "Persian": (
            "مشکل خودروی شما از پیام ارسالی کاملاً مشخص نیست. "
            "لطفاً جزئیات بیشتری (مانند باتری، شارژ، صورت‌حساب، اپلیکیشن یا سرویس) بنویسید."
        ),
    },
    "unsupported": {
        "English": (
            "The language of your message is currently not supported. "
            "Please write in English, Turkish, Persian, or one of our 9 supported Indian languages "
            "(Hindi, Marathi, Bengali, Tamil, Telugu, Kannada, Malayalam, Gujarati, Punjabi)."
        ),
    },
}


# Context-aware response variations by category & customer message context (100% custom NLP, no external LLM)
ENGLISH_SYMPTOM_TEMPLATES = {
    "Battery Issues": [
        (("overheat", "thermal", "smoke", "burn", "fire", "hot"), "CRITICAL ALERT: Please pull over safely, power off the vehicle immediately, and keep a safe distance. Do not attempt to charge an overheating battery until a technician inspects it."),
        (("bms", "p0a80", "error", "code", "fault"), "Your vehicle has logged a Battery Management System (BMS) fault code. Please avoid high-speed driving or DC fast charging and note the exact error code on the dashboard for diagnostics."),
        (("health", "report", "soh", "normal", "warranty", "percentage"), "Battery health (SOH) naturally stabilizes around 85–92% over the first 2–3 years. You can view your cell-balance diagnostic report in the Service portal or schedule a capacity check."),
        (("drain", "fast", "quick", "range", "drop", "soc"), "Rapid battery drain can be caused by high HVAC load, low tire pressure, or cell imbalance. Try a full 100% AC slow charge to recalibrate the BMS and monitor your range."),
    ],
    "Charging Issues": [
        (("mcb", "trip", "wallbox", "home", "breaker"), "Your home wallbox is tripping the MCB, which usually indicates an earthing/ground-fault or amperage overload. Please have a certified electrician inspect the dedicated 32A/16A line."),
        (("slow", "speed", "kw", "taking too long", "hours", "low rate"), "Slow charging speeds can occur when the battery is very hot/cold, above 80% SOC (tapering), or when a shared public charger splits power. Check your vehicle's charging current limit in the settings."),
        (("rfid", "card", "station", "public", "timeout", "stopped", "network"), "Public DC fast charging interruptions are often caused by RFID/app session handshakes or charger-side limits. Try re-authenticating via the EV app, switching connectors, or trying an adjacent bay."),
        (("jam", "stuck", "unlock", "release", "gun", "latch"), "If the charging gun is locked in the port, try locking and unlocking the vehicle doors twice or using the manual emergency release cable in the trunk/bonnet."),
        (("not charging", "won't charge", "refuses", "no power", "error"), "Please check that the charging gun is firmly seated until it clicks, verify the charger indicator light and MCB/power supply, and ensure no scheduled charging timer is delaying the session."),
    ],
    "Payment and Billing": [
        (("twice", "duplicate", "double", "debited", "deducted", "charged extra"), "Duplicate wallet debits or double charges for a single charging session are investigated against your session logs. Please keep your transaction ID and session timestamp ready—pending pre-authorization holds usually reverse within 3–5 business days."),
        (("refund", "pending", "failed", "money", "wallet", "upi", "card"), "For failed payments or pending refunds, please check your wallet transaction status first. Most failed-session holds reverse automatically within 3–5 business days; otherwise, our billing team can trace it using your transaction ID."),
        (("gst", "invoice", "tax", "bill", "statement", "receipt", "email"), "You can download GST-compliant monthly charging invoices and billing statements from the Billing section. If your GSTIN needs to be updated on past invoices, our billing team can assist."),
    ],
    "Account": [
        (("otp", "verification", "code", "sms", "not receiving"), "If you are not receiving your login OTP, please confirm your mobile number/email is entered with the correct country code, check your SMS spam/blocked folder, and wait 60 seconds before requesting a new code."),
        (("password", "reset", "forgot", "locked", "lockout"), "To regain access to your account, use the 'Forgot Password' link on the Sign In screen to receive a reset link. If your account was temporarily locked after multiple attempts, wait 15 minutes before retrying."),
        (("register", "registration", "signup", "sign up", "create account", "new account"), "For EV account registration, ensure you use an active email address and phone number not already linked to another vehicle profile, and complete the verification step."),
        (("profile", "email", "phone", "update", "details", "login", "log in", "sign in"), "For EV account login or profile updates, verify your registered email/phone, clear browser or app session data, and sign in again."),
    ],
    "Software and Application Issues": [
        (("crash", "crashes", "loading", "load", "won't open", "android", "ios", "app"), "If the EV mobile app is crashing or failing to load, please force-close the app, clear the app cache, update to the latest version from the App Store/Play Store, and restart your device."),
        (("ota", "firmware", "freeze", "froze", "blank", "infotainment"), "An interrupted OTA firmware update requires a soft infotainment reset (hold the steering/console reset buttons for 15 seconds). Ensure the vehicle has strong cellular/Wi-Fi signal before retrying."),
        (("key", "bluetooth", "pair", "remote", "ac", "sync", "connect"), "Digital key, Bluetooth, and remote AC commands require active vehicle cellular/Bluetooth sync. Re-pair your smartphone from the vehicle settings menu and ensure background permissions are enabled."),
    ],
    "Vehicle Performance": [
        (("limp", "lost power", "stall", "30 km", "steering", "brake"), "SAFETY NOTICE: Limp mode, sudden power loss, or stiff steering indicates a drivetrain/safety protection event. Please pull over safely, turn off the vehicle for 2 minutes, and have it inspected before highway driving."),
        (("regen", "regenerative", "braking", "downhill"), "Regenerative braking strength is automatically reduced when the battery is above 95% SOC or too cold. If regen remains weak below 80% SOC, a brake/inverter calibration check is recommended."),
        (("noise", "whining", "vibrat", "sound"), "Abnormal motor whining or acceleration vibration should be inspected by an EV technician. Note the exact speed range where the sound occurs so diagnostics can pinpoint it quickly."),
    ],
    "Service and Maintenance": [
        (("reschedule", "appointment", "checklist", "10,000", "20,000", "schedule", "book"), "You can schedule or reschedule your periodic EV inspection and review the 10,000/20,000 km maintenance checklist through the Service section with your preferred service center."),
        (("warranty", "certificate", "portal", "claim", "coverage"), "Standard and extended EV warranty coverage (including battery and drivetrain) is linked to your VIN. Warranty certificates typically sync within 48 hours of activation."),
        (("airbag", "warning", "light", "days", "delay", "workshop"), "We apologize for any service delay or post-service warning light. Please note your job-card number so our service team can prioritize a workshop follow-up."),
    ],
}

GENERAL_EV_TEMPLATES = [
    (("tire", "tyre", "pressure", "psi", "service interval", "maintenance schedule"), "Recommended EV tire pressure is typically 36–42 PSI (check the driver-side door jamb placard for your exact model). Routine EV service intervals are generally every 10,000–15,000 km or 12 months for brake fluid, cabin filter, and battery/coolant inspection."),
    (("regen", "regenerative", "one pedal", "braking"), "Regenerative braking recovers kinetic energy when you lift off the accelerator or brake, feeding power back into the high-voltage battery. It is naturally limited when the battery is above 95% charge or in very cold temperatures."),
    (("fast charging", "dc", "ac", "80%", "battery life", "charging tip"), "For daily driving, charging to 80% on AC slow/home charging helps preserve long-term lithium-ion battery health. DC fast charging is ideal for highway trips and automatically tapers above 80% to protect the cells."),
    (("range", "mileage", "cold", "winter", "ac"), "EV driving range depends on speed, terrain, ambient temperature, and HVAC usage. Using Eco mode, maintaining proper tire pressure, and pre-conditioning the cabin while plugged in can improve real-world range."),
    (("warranty", "battery warranty"), "Most EVs include an 8-year / 160,000 km high-voltage battery warranty alongside the standard vehicle warranty. Check your owner's manual or Service portal for model-specific terms."),
]

POSITIVE_TEMPLATES = {
    "English": "Thank you for your positive feedback! We are glad to hear your EV experience is going smoothly. Let us know anytime if you need further assistance.",
    "Hindi": "आपकी सकारात्मक प्रतिक्रिया के लिए धन्यवाद! हमें खुशी है कि आपका ईवी अनुभव अच्छा रहा। किसी भी सहायता के लिए कभी भी संपर्क करें।",
    "Marathi": "तुमच्या सकारात्मक अभिप्रायाबद्दल धन्यवाद! तुमचा ईव्ही अनुभव चांगला असल्याचे ऐकून आनंद झाला.",
    "Bengali": "আপনার ইতিবাচক মতামতের জন্য ধন্যবাদ! আপনার ইভি অভিজ্ঞতা ভালো হচ্ছে জেনে আমরা আনন্দিত।",
    "Tamil": "உங்கள் நேர்மறையான கருத்துக்கு நன்றி! உங்கள் EV அனுபவம் சிறப்பாக உள்ளதை அறிந்து மகிழ்ச்சி.",
    "Telugu": "మీ సానుకూల అభిప్రాయానికి ధన్యవాదాలు! మీ EV అనుభవం బాగుందని తెలుసుకోవడం సంతోషంగా ఉంది.",
    "Kannada": "ನಿಮ್ಮ ಸಕಾರಾತ್ಮಕ ಪ್ರತಿಕ್ರಿಯೆಗೆ ಧನ್ಯವಾದಗಳು! ನಿಮ್ಮ EV ಅನುಭವ ಚೆನ್ನಾಗಿದೆ ಎಂದು ತಿಳಿದು ಸಂತೋಷವಾಯಿತು.",
    "Malayalam": "നിങ്ങളുടെ നല്ല പ്രതികരണത്തിന് നന്ദി! നിങ്ങളുടെ EV അനുഭവം മികച്ചതാണെന്നറിഞ്ഞതിൽ സന്തോഷം.",
    "Gujarati": "તમારા સકારાત્મક પ્રતિભાવ બદલ આભાર! તમારો EV અનુભવ સારો રહ્યો તે જાણીને આનંદ થયો.",
    "Punjabi": "ਤੁਹਾਡੇ ਸਕਾਰਾਤਮਕ ਫੀਡਬੈਕ ਲਈ ਧੰਨਵਾਦ! ਸਾਨੂੰ ਖੁਸ਼ੀ ਹੈ ਕਿ ਤੁਹਾਡਾ EV ਅਨੁਭਵ ਵਧੀਆ ਰਿਹਾ।",
    "Turkish": "Olumlu geri bildiriminiz için teşekkür ederiz! Elektrikli araç deneyiminizin sorunsuz ilerlemesine sevindik.",
    "Persian": "از بازخورد مثبت شما سپاسگزاریم! خوشحالیم که تجربه شما با خودروی برقی رضایت‌بخش بوده است. در صورت نیاز به هرگونه کمک با ما در ارتباط باشید.",
}

CRITICAL_PREFIX = {
    "English": "URGENT SAFETY PRIORITY: ",
    "Hindi": "अत्यावश्यक सुरक्षा चेतावनी: ",
    "Marathi": "तातडीची सुरक्षा सूचना: ",
    "Bengali": "জরুরি নিরাপত্তা সতর্কতা: ",
    "Tamil": "அவசர பாதுகாப்பு எச்சரிக்கை: ",
    "Telugu": "అత్యవసర భద్రతా హెచ్చరిక: ",
    "Kannada": "ತುರ್ತು ಸುರಕ್ಷತಾ ಎಚ್ಚರಿಕೆ: ",
    "Malayalam": "അടിയന്തര സുരക്ഷാ മുന്നറിയിപ്പ്: ",
    "Gujarati": "તાત્કાલિક સુરક્ષા ચેતવણી: ",
    "Punjabi": "ਜ਼ਰੂਰੀ ਸੁਰੱਖਿਆ ਚੇਤਾਵਨੀ: ",
    "Turkish": "ACİL GÜVENLİK ÖNCELİĞİ: ",
    "Persian": "اولویت فوری ایمنی: ",
}


INTENT_TEMPLATES = {
    "decline_ticket": {
        "English": "Understood — I will not create a support ticket right now. Let me know if you need any further troubleshooting help.",
        "Hindi": "ठीक है — मैं अभी सपोर्ट टिकट नहीं बना रहा हूँ। यदि आपको आगे कोई सहायता चाहिए तो बताएं।",
        "Marathi": "ठीक आहे — मी सध्या सपोर्ट तिकीट तयार करत नाही. तुम्हाला आणखी मदत हवी असल्यास सांगा.",
        "Bengali": "ঠিক আছে — আমি এখন কোনো সাপোর্ট টিকিট তৈরি করছি না। আরও সাহায্যের প্রয়োজন হলে জানাবেন।",
        "Tamil": "சரி — இப்போது சப்போர்ட் டிக்கெட் உருவாக்கவில்லை. மேலும் உதவி தேவைப்பட்டால் தெரிவிக்கவும்.",
        "Telugu": "సరే — నేను ఇప్పుడు సపోర్ట్ టికెట్ క్రియేట్ చేయడం లేదు. మీకు మరింత సహాయం కావాలంటే చెప్పండి.",
        "Kannada": "ಸರಿ — ನಾನು ಈಗ ಸಪೋರ್ಟ್ ಟಿಕೆಟ್ ರಚಿಸುವುದಿಲ್ಲ. ನಿಮಗೆ ಹೆಚ್ಚಿನ ಸಹಾಯ ಬೇಕಾದರೆ ತಿಳಿಸಿ.",
        "Malayalam": "ശരി — ഞാൻ ഇപ്പോൾ സപ്പോർട്ട് ടിക്കറ്റ് സൃഷ്ടിക്കുന്നില്ല. കൂടുതൽ സഹായം ആവശ്യമുണ്ടെങ്കിൽ അറിയിക്കുക.",
        "Gujarati": "સમજાયું — હું અત્યારે સપોર્ટ ટિકિટ બનાવી રહ્યો નથી. વધુ મદદની જરૂર હોય તો જણાવશો.",
        "Punjabi": "ਠੀਕ ਹੈ — ਮੈਂ ਹੁਣ ਸਪੋਰਟ ਟਿਕਟ ਨਹੀਂ ਬਣਾ ਰਿਹਾ। ਜੇਕਰ ਤੁਹਾਨੂੰ ਹੋਰ ਮਦਦ ਚਾਹੀਦੀ ਹੈ ਤਾਂ ਦੱਸੋ।",
        "Turkish": "Anlaşıldı — şu an destek talebi oluşturmuyorum. Başka bir konuda yardıma ihtiyacınız olursa yazabilirsiniz.",
        "Persian": "متوجه شدم — در حال حاضر تیکت پشتیبانی ثبت نمی‌کنم. اگر به راهنمایی بیشتری نیاز دارید، در خدمت هستم.",
    },
    "ticket_status_enquiry": {
        "English": "You can check the live status and resolution notes of your tickets anytime in the Support Tickets section using your ticket code (e.g., EV-XXXXXXXX).",
        "Hindi": "आप अपने टिकट कोड (जैसे EV-XXXXXXXX) के साथ सपोर्ट टिकट अनुभाग में कभी भी अपने टिकट की लाइव स्थिति देख सकते हैं।",
        "Persian": "شما می‌توانید هر زمان در بخش تیکت‌های پشتیبانی با استفاده از کد تیکت خود (مانند EV-XXXXXXXX) وضعیت لحظه‌ای تیکت را مشاهده کنید.",
        "Turkish": "Destek Talepleri bölümünden bilet kodunuzu (ör. EV-XXXXXXXX) kullanarak talebinizin güncel durumunu her zaman takip edebilirsiniz.",
    },
    "ticket_offer_suffix": {
        "English": " Would you like me to create a support ticket for this issue?",
        "Hindi": " क्या आप चाहते हैं कि मैं इस समस्या के लिए सपोर्ट टिकट बनाऊं?",
        "Marathi": " मी या समस्येसाठी सपोर्ट तिकीट तयार करू का?",
        "Bengali": " আমি কি এই সমস্যার জন্য একটি সাপোর্ট টিকিট তৈরি করব?",
        "Tamil": " இந்தப் பிரச்சனைக்கு நான் சப்போர்ட் டிக்கெட் உருவாக்கட்டுமா?",
        "Telugu": " ఈ సమస్య కోసం నేను సపోర్ట్ టికెట్ క్రియేట్ చేయాలా?",
        "Kannada": " ಈ ಸಮಸ್ಯೆಗಾಗಿ ನಾನು ಸಪೋರ್ಟ್ ಟಿಕೆಟ್ ರಚಿಸಲೇ?",
        "Malayalam": " ഈ പ്രശ്നത്തിനായി ഞാൻ ഒരു സപ്പോർട്ട് ടിക്കറ്റ് സൃഷ്ടിക്കട്ടെ?",
        "Gujarati": " શું હું આ સમસ્યા માટે સપોર્ટ ટિકિટ બનાવું?",
        "Punjabi": " ਕੀ ਮੈਂ ਇਸ ਸਮੱਸਿਆ ਲਈ ਸਪੋਰਟ ਟਿਕਟ ਬਣਾਵਾਂ?",
        "Turkish": " Bu sorun için sizin adınıza bir destek talebi oluşturmamı ister misiniz?",
        "Persian": " آیا مایل هستید برای این مشکل یک تیکت پشتیبانی ثبت کنم؟",
    },
    "emergency": {
        "English": (
            "EMERGENCY SAFETY NOTICE: Please pull over safely, turn off the vehicle immediately, "
            "and move to a safe distance if you notice smoke, sparks, burning odor, or brake failure. "
            "Do not attempt to charge or open high-voltage components."
        ),
        "Persian": (
            "هشدار فوری ایمنی: در صورت مشاهده دود، جرقه، بوی سوختگی یا خرابی ترمز، لطفاً بلافاصله خودرو را در مکانی امن متوقف و خاموش کنید "
            "و از خودرو فاصله بگیرید. به هیچ وجه خودرو را شارژ نکنید."
        ),
        "Hindi": (
            "अत्यावश्यक सुरक्षा चेतावनी: यदि आपको धुआं, चिंगारी, जलने की गंध या ब्रेक फेल होने का संकेत मिले, "
            "तो कृपया तुरंत गाड़ी सुरक्षित स्थान पर रोकें, बंद करें और दूर हट जाएं। वाहन को चार्ज न करें।"
        ),
    },
}


CATEGORY_ALIAS_MAP = {
    "Charging": "Charging Issues",
    "Payment or refund": "Payment and Billing",
    "App problem": "Software and Application Issues",
    "Account": "Account",
    "Something else": "Something else",
}


def _resolve_category_key(category: str, message: str = "") -> str:
    if category == "Something else":
        m = message.lower()
        if any(k in m for k in ("battery", "bms", "soc", "range", "drain", "overheat", "thermal")):
            return "Battery Issues"
        if any(k in m for k in ("motor", "brake", "regen", "limp", "power", "speed", "steering")):
            return "Vehicle Performance"
        return "Service and Maintenance"
    return CATEGORY_ALIAS_MAP.get(category, category)
def get_response_with_type(
    category: str,
    language: str,
    state: str = "normal",
    priority: str = "Medium",
    sentiment: str = "Negative",
    message: str = "",
    ticket_intent: str = "troubleshooting",
    requires_confirmation: bool = False,
) -> tuple[str, str]:
    """Return (localized context-aware response, selected_response_type) for logging and delivery."""
    if state in FALLBACK_TEMPLATES:
        lang_map = FALLBACK_TEMPLATES[state]
        return lang_map.get(language, lang_map["English"]), f"fallback:{state}"

    if ticket_intent == "decline_ticket":
        return (
            INTENT_TEMPLATES["decline_ticket"].get(language, INTENT_TEMPLATES["decline_ticket"]["English"]),
            "intent:decline_ticket",
        )

    if ticket_intent == "ticket_status_enquiry":
        return (
            INTENT_TEMPLATES["ticket_status_enquiry"].get(language, INTENT_TEMPLATES["ticket_status_enquiry"]["English"]),
            "intent:ticket_status_enquiry",
        )

    if ticket_intent == "emergency":
        base_em = INTENT_TEMPLATES["emergency"].get(language, INTENT_TEMPLATES["emergency"]["English"])
        if requires_confirmation:
            suffix = INTENT_TEMPLATES["ticket_offer_suffix"].get(language, INTENT_TEMPLATES["ticket_offer_suffix"]["English"])
            return f"{base_em}{suffix}", "intent:emergency+ticket_offer"
        return base_em, "intent:emergency"

    if ticket_intent in {"ticket_creation_request", "human_support_request"}:
        offer = INTENT_TEMPLATES["ticket_offer_suffix"].get(language, INTENT_TEMPLATES["ticket_offer_suffix"]["English"]).strip()
        return offer, f"intent:{ticket_intent}"

    if sentiment == "Positive" and state == "normal" and not requires_confirmation and ticket_intent != "general_enquiry":
        return POSITIVE_TEMPLATES.get(language, POSITIVE_TEMPLATES["English"]), "sentiment:positive"

    msg_lower = message.lower()

    # Dedicated handling for general informational EV questions (no ticket suggestion)
    if ticket_intent == "general_enquiry" and language == "English":
        for keywords, response_text in GENERAL_EV_TEMPLATES:
            if any(kw in msg_lower for kw in keywords):
                return response_text, "general_ev:context_match"

    resolved_cat = _resolve_category_key(category, message=message)
    response_type = f"category:{resolved_cat}"

    base_resp = ""
    if language == "English" and resolved_cat in ENGLISH_SYMPTOM_TEMPLATES:
        for keywords, response_text in ENGLISH_SYMPTOM_TEMPLATES[resolved_cat]:
            if any(kw in msg_lower for kw in keywords):
                base_resp = response_text
                response_type = f"symptom:{resolved_cat}"
                break

    if not base_resp:
        lang_templates = RESPONSE_TEMPLATES.get(language, RESPONSE_TEMPLATES["English"])
        lookup_cat = (
            "Software and Application Issues"
            if (resolved_cat == "Account" and "Account" not in lang_templates)
            else resolved_cat
        )
        base_resp = lang_templates.get(lookup_cat, RESPONSE_TEMPLATES["English"].get(lookup_cat, ""))
        response_type = f"template:{lookup_cat}"

    if requires_confirmation and base_resp:
        suffix = INTENT_TEMPLATES["ticket_offer_suffix"].get(language, INTENT_TEMPLATES["ticket_offer_suffix"]["English"])
        return f"{base_resp}{suffix}", f"{response_type}+ticket_offer"

    return base_resp, response_type


def get_response_template(
    category: str,
    language: str,
    state: str = "normal",
    priority: str = "Medium",
    sentiment: str = "Negative",
    message: str = "",
    ticket_intent: str = "troubleshooting",
    requires_confirmation: bool = False,
) -> str:
    """Return a localized, context-aware response tailored to intent, category, priority, sentiment, and symptoms."""
    text, _ = get_response_with_type(
        category=category,
        language=language,
        state=state,
        priority=priority,
        sentiment=sentiment,
        message=message,
        ticket_intent=ticket_intent,
        requires_confirmation=requires_confirmation,
    )
    return text
