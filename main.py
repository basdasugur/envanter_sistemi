
import json

print("--- 🏛️ ADLİYE BİLGİ İŞLEM ENVANTER YÖNETİMİ v2.1 ---")


# --- FONKSİYONLAR ---

def veri_yukle():
    """Veritabanını okur ve listeyi geri döndürür (return)."""
    try:
        with open("envanter.json", "r", encoding="utf-8") as dosya:
            liste = json.load(dosya)
            print(f"✅ Sistem Başlatıldı. {len(liste)} kayıt yüklendi.")
            return liste  # Listeyi ana programa fırlatıyoruz!
    except FileNotFoundError:
        print("📁 Dosya yok, sıfır veritabanı oluşturuluyor.")
        return []  # Dosya yoksa boş liste döndür.


def cihaz_ekle(mevcut_liste, ad, marka, durum):
    """
    Parametreleri alır, sözlük yapar, listeye ekler ve KAYDEDER.
    """
    # 1. Veriyi Paketle (Dictionary) -> MİMARİ DÜZELTME
    yeni_cihaz = {
        "ad": ad,
        "marka": marka,
        "durum": durum
    }

    # 2. Listeye Ekle
    mevcut_liste.append(yeni_cihaz)

    # 3. Anında Kaydet (Data Persistence) -> EKSİK GİDERİLDİ
    with open("envanter.json", "w", encoding="utf-8") as dosya:
        json.dump(mevcut_liste, dosya, ensure_ascii=False, indent=4)

    print(f"✅ {ad} başarıyla veritabanına işlendi.")


def arizali_olanlari_getir(liste):
    """Sadece arızalı cihazları bulur ve yeni bir liste verir."""
    rapor_listesi = []

    for cihaz in liste:
        # Cihaz artık bir sözlük, string değil! cihaz["durum"] diye bakmalıyız.
        if cihaz["durum"].lower() == "arızalı":
            rapor_listesi.append(cihaz)

    return rapor_listesi  # append sonucunu değil, listenin kendisini döndür.


# --- ANA PROGRAM (MAIN LOOP) ---

# Program başlarken veriyi hafızaya alalım
envanter_listesi = veri_yukle()

while True:
    print("\n" + "=" * 20)
    print("1. Envanteri Listele")
    print("2. Yeni Cihaz Ekle")
    print("3. Arızalı Cihaz Raporu")
    print("4. Çıkış")
    print("=" * 20)

    secim = input("Seçiminiz: ").strip()

    if secim == "4":
        print("👋 Sistem kapatılıyor...")
        break

    elif secim == "1":
        print("\n📋 TÜM CİHAZLAR:")
        # enumerate ile şık listeleme (Senin istediğin özellik)
        for i, cihaz in enumerate(envanter_listesi, 1):
            print(f"{i}. {cihaz['ad']} ({cihaz['marka']}) - Durum: {cihaz['durum']}")

    elif secim == "2":
        # Verileri burada alıp fonksiyona parametre olarak atıyoruz
        ad = input("Cihaz Adı: ").capitalize()
        marka = input("Marka: ").capitalize()
        durum = input("Durum (Sağlam/Arızalı): ").capitalize()

        # Fonksiyonu çağır ve işi ona yaptır
        cihaz_ekle(envanter_listesi, ad, marka, durum)

    elif secim == "3":
        print("\n⚠️ ARIZALI CİHAZ RAPORU")
        # Fonksiyon bize bir liste return edecek, onu yakalıyoruz
        arizalar = arizali_olanlari_getir(envanter_listesi)

        for cihaz in arizalar:
            print(f"🚨 {cihaz['ad']} - {cihaz['marka']}")

    else:
        print("❌ Hatalı seçim!")
