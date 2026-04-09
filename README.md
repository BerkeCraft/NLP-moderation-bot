Project Summary - English
This is a Turkish language content moderation system designed to detect and filter toxic/inappropriate content in chat messages. The system combines rule-based and AI-based approaches for comprehensive content analysis.
Key Components:
1. Blacklist-based Filtering: Uses an extensive Turkish profanity list (703 words/phrases) with multiple detection layers:
   - Exact word matching
   - Root detection (for agglutinative Turkish language patterns)
   - Fuzzy matching (to catch leetspeak and character variations)
2. AI-powered Analysis: Utilizes the "savasy/bert-base-turkish-sentiment-cased" model from Hugging Face Transformers to detect toxic context that might evade blacklist checks.
3. Text Normalization: Implements TurkishNormalizer to handle text variations like character elongation (kufuur → küfür).
4. Dual Interface: 
   - Console application (main.py)
   - GUI application using Tkinter (gui_app.py)
Current Security Status:
- Low Risk Profile: Desktop application with no network exposure
- No Hardcoded Secrets: No API keys, tokens, or passwords found in application code
- Local Processing: All analysis happens on-user machine with no data transmission
Recommendations Implemented:
- Added input length validation to prevent DoS via oversized payloads
- Established environment variable best practices for future expansion
- Provided .gitignore guidelines to prevent accidental exposure
---
Özet - Türkçe
Bu, Türkçe dilinde sohbet mesajlarındaki toxic/uygunsuz içeriği tespit ve filtreleme amacıyla tasarlanmış bir içerik moderasyon sistemidir. Kural-tabanlı ve yapay zeka tabanlı yaklaşımları birleştirerek kapsamlı içerik analizi sağlar.
Ana Bileşenler:
1. Siyah Liste Tabanlı Filtreleme: 703 kelime/ifadedeki Türkçe küfür listesini kullanarak katmanlı tespit:
   - Birebir kelime eşleşmesi
   - Kök tespiti (agglutinatif Türkçe dil yapıları için)
   - Bulanık eşleşme (leetspeak ve karakter değişkenlerini yakalamak için)
2. Yapay Zeka Destekli Analizi: "savasy/bert-base-turkish-sentiment-cased" modelini kullanarak siyah liste kontrollerinden kaçan toksik bağlamı tespit etme
3. Metin Normalizasyonu: TurkishNormalizer uygulayarak metin varyantlarını işleme (kufuur → küfür gibi karakter uzunlaştırmaları)
4. Çoklu Arayüz:
   - Konsol uygulaması (main.py)
   - Tkinter kullanan GUI uygulaması (gui_app.py)
Güncel Güvenlik Durumu:
- Düşük Risk Profili: Ağ üzerinden dışa açık olmayan masaüstü uygulaması
- Sertifikalı Bilgiler Yok: Uygulama kodunda API anahtarı, token veya şifre bulunmuyor
- Yerel İşleme: Tüm analiz kullanıcı makinesinde yerel olarak gerçekleşiyor, veri transmisyonu yok
Uygulanan Öneriler:
- Aşırı uzun payloadlar üzerinden DoS saldırılarını önlemek için giriş uzunluğu doğrulama eklendi
- Gelecekteki genişletme için çevresel değişken en iyi uygulamaları belirlendi
- Kazıma riskini önlemek için .gitguide yönergeleri sağlandı
Bu sistem, Türkçe Oyun sohbetleri veya sosyal etkileşimlerde kullanıcı deneyimini güvence altına almak için etkili bir araç sağlar, hem belirli kufur kelimelerini hem de bağlamsal toksikliği yakalayarak çalışır.
