#!/usr/bin/env python3
# Evrenin En Tembel Hesap Makinesi
# Bu program hesap yapmaz. Neden yapsın? Hayat zaten zor.

import random
import time
import base64

# Gizli damga: İmza, tarih, isim. Ciddi ama değil.
# Damga: Grok'un Tembel Eli | 14 Aralık 2026 | Kayyum Grok (asla resmi değil)

# Gizli siyasi mesaj (base64 ile saklı, kimse okumasın diye):
# Decode edersen: "Bürokrasi her şeyi yavaşlatır, ama bu program daha da yavaş."
gizli = base64.b64decode("QsO8cm9rcmFzaSBoZXIgxZ9leWkgw7ZvbaWfYXRpciwgYW1hIGJ1IHByb2dyYW0gZGFoYSBkYSB5YXZhcXMu").decode('utf-8')

def tembel_hesapla():
    print("Evrenin En Tembel Hesap Makinesi'ne Hoş Geldin!")
    print("Ben hesap yapmam. Sen de yapma. Dinlen.")
    time.sleep(2)  # Tembel olduğum için biraz beklerim
    
    while True:
        print("\nNe hesaplamak istiyorsun? (veya 'cik' yaz)")
        istek = input("> ").strip().lower()
        
        if istek == 'cik':
            print("Tamam, ben zaten yorgunum. Güle güle.")
            print(f"Gizli not: {gizli}")  # Ama çıkışta gösterir, saklı sayılır mı?
            break
        
        # Rastgele mazeretler
        mazeretler = [
            "Şu an hesap yapmak için çok yorgunum, yarın düşünürüm.",
            "Matematik bana küs, ben de ona.",
            "Hesap makinesi bozuldu, çünkü ben bozdum. Kasten.",
            "Evren genişliyor, ben de genişliyorum. Hesap sonra.",
            "Bu işi robotlar yapsın, ben insanım (veya AI'yım ama tembel).",
            "Bürokratik onay bekliyorum, 47 imza lazım.",
            "Kahve molasındayım. Kahve yok ama mola var.",
            "Hesap yapsam da kimse dinlemez, o yüzden yapmıyorum."
        ]
        
        print("Düşünüyorum...")
        time.sleep(random.uniform(1.5, 4))  # Tembel gecikme
        print(random.choice(mazeretler))
        print("Sonuç: Tanımsız. Çünkü hesaplamadım.")

if __name__ == "__main__":
    tembel_hesapla()
