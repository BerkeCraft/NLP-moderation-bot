import re

class TurkishNormalizer:
    def __init__(self):
        # Tekrarlanan harfleri bulmak için 
        self.repeating_re = re.compile(r'(.)\1+')

    def normalize(self, text: str):
        # 1. Küçük harfe çevir
        text = text.lower()

        # 2. ÖZEL KARAKTERLERİ SİL (k_u_f_u_r -> kufur yapar)
        # Sadece harfleri, rakamları ve boşlukları tutar, gerisini siler.
        text = re.sub(r'[^a-zçğışöü0-9\s]', '', text)

        # 3. HARF UZATMALARINI TEMİZLE (kuuuufur -> kufur yapar)
        # Karakterler temizlendikten sonra harfler yan yana geldiği için artık çalışır.
        text = self.repeating_re.sub(r'\1', text)

        # 4. SAYISAL BENZERLİKLERİ HARFE ÇEVİR (k3lim3 -> kelime)
        replacements = {'0': 'o', '1': 'i', '3': 'e', '4': 'a', '5': 's', '7': 't', '1': 'ı',}
        for char, replacement in replacements.items():
            text = text.replace(char, replacement)

        return text.strip()