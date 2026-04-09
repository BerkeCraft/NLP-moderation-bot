from src.engine import ModerationEngine

def main():
    # Karaliste dosyanın adını buraya tam yaz (Örn: data/kufur_listesi.txt)
    engine = ModerationEngine("data/kufurler.txt")
    
    print("\n--- OYUN SOHBET MODERASYON SİSTEMİ AKTİF ---")
    print("Mesajı yazın (Çıkmak için 'exit' yazın)\n")

    while True:
        user_input = input("Oyuncu: ")
        if user_input.lower() == 'exit':
            break

        result = engine.predict(user_input)
        
        if result['is_toxic']:
            print(f"⚠️  [SİSTEM]: Mesaj engellendi! (Neden: {result['reason']})")
        else:
            print(f"✅ [SOHBET]: {user_input}")

if __name__ == "__main__":
    main()