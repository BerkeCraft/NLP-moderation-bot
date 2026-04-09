import difflib  # Harf oyunlarını (kufur, k.u.f.u.r) yakalamak için
from transformers import pipeline
from .normalizer import TurkishNormalizer

class ModerationEngine:
    def __init__(self, blacklist_path: str):
        self.normalizer = TurkishNormalizer()
        
        
        try:
            with open(blacklist_path, "r", encoding="utf-8") as f:
                self.blacklist = set(line.strip().lower() for line in f if line.strip())
            print(f"Sistem: {len(self.blacklist)} kelimelik karaliste yüklendi.")
        except FileNotFoundError:
            print("Hata: Karaliste dosyası bulunamadı!")
            self.blacklist = set()

        print("Sistem: model hazırlanıyor...")
        self.ai = pipeline("sentiment-analysis", model="savasy/bert-base-turkish-sentiment-cased")

    def predict(self, text: str):
        # Önce metni normalize et (küçük harf, harf uzatmaları temizliği)
        clean_text = self.normalizer.normalize(text)
        words = clean_text.split()

        # --- KATMAN 1: GELİŞMİŞ KARALİSTE KONTROLÜ ---
        for word in words:
            # A) Birebir Eşleşme
            if word in self.blacklist:
                return {"is_toxic": True, "reason": "Karaliste (Tam Eşleşme)", "detected": word}
            
            # B) Eklemeli Dil Yakalama
            # Kelimenin içinde yasaklı kök geçiyor mu? (Örn: "küfürbaz" içinde "küfür")
            for bad_word in self.blacklist:
                if len(bad_word) > 3 and bad_word in word: 
                    return {"is_toxic": True, "reason": "Eklemeli Dil (Kök Tespiti)", "detected": f"{bad_word} -> {word}"}
            
            # C) Bulanık Eşleşme (Harf Oyunları)
            # "kufur" yazdıysa karalistedeki "küfür" ile %85+ benziyor mu?
            close_matches = difflib.get_close_matches(word, self.blacklist, n=1, cutoff=0.85)
            if close_matches:
                return {"is_toxic": True, "reason": "Bulanık Eşleşme (Harf Benzerliği)", "detected": f"{close_matches[0]} ~ {word}"}


        # --- KATMAN 2: YAPAY ZEKA KONTROLÜ ---
        # Listede yoksa bile cümlenin genel tonuna (niyetine) bakıyoruz
        result = self.ai(text)[0]
        if result['label'] == 'negative' and result['score'] > 0.95:
            return {"is_toxic": True, "reason": "Yapay Zeka (Toksik Bağlam)", "score": round(result['score'], 2)}

        return {"is_toxic": False, "reason": "Temiz", "score": round(result['score'], 2)}