"""Konsol menüsünü, kullanıcı girdilerini ve ekran çıktılarını yöneten modül."""

from src.arama_motoru import VARSAYILAN_ESIK_PUAN, en_iyi_cevabi_bul
from src.modeller import SoruKurali
from src.veri_yonetimi import cevapsiz_soru_kaydet, kurallari_kaydet


def metin_al(mesaj: str) -> str:
    """Boş olmayan bir metin girdisi alır."""
    while True:
        try:
            deger = input(mesaj).strip()
        except (EOFError, KeyboardInterrupt):
            return ""
        if deger:
            return deger
        print("Uyarı: Bu alan boş bırakılamaz. Lütfen tekrar deneyin.")


def menu_secimi_al() -> str:
    """Menüden geçerli bir seçenek (1-5) alır."""
    gecerli_secimler = {"1", "2", "3", "4", "5"}
    while True:
        try:
            secim = input("\nSeçiminiz (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            return "5"
        if secim in gecerli_secimler:
            return secim
        print("Hata: Lütfen 1 ile 5 arasında geçerli bir sayı girin.")


def ana_menuyu_yazdir() -> None:
    """Ana menü seçeneklerini ekrana basar."""
    print("\n" + "=" * 45)
    print("       AKILLI SSS VE BİLGİ ASİSTANI")
    print("=" * 45)
    print("1. Soru sor ve yanıt bul")
    print("2. Yeni soru-cevap kuralı ekle")
    print("3. Mevcut kuralları listele")
    print("4. Kullanım istatistiklerini göster")
    print("5. Kaydet ve çık")


def soru_sor_akisi(
    kurallar: list[SoruKurali],
    kurallar_yolu: str,
    cevapsiz_yolu: str,
) -> None:
    """Kullanıcıdan soru alır, eşleştirir ve sonucu ekrana yazar."""
    soru = metin_al("\nSorunuzu yazın: ")
    if not soru:
        return

    sonuc = en_iyi_cevabi_bul(soru, kurallar, VARSAYILAN_ESIK_PUAN)
    if sonuc.eslesme_var_mi(VARSAYILAN_ESIK_PUAN) and sonuc.kural is not None:
        print(f"\n[Eşleşme Puanı: {sonuc.puan}]")
        print(f"Yanıt: {sonuc.kural.cevap}")
        kurallari_kaydet(kurallar_yolu, kurallar)
    else:
        print(
            f"\nBu soruya yeterince güvenilir bir yanıt bulunamadı "
            f"(en yüksek puan: {sonuc.puan})."
        )
        cevapsiz_soru_kaydet(cevapsiz_yolu, soru, sonuc.puan)
        print("Soru gelecekteki incelemeler için cevapsız sorular listesine kaydedildi.")


def yeni_kural_ekle_akisi(kurallar: list[SoruKurali], kurallar_yolu: str) -> None:
    """Yeni bir SoruKurali nesnesi oluşturup listeye ve JSON dosyasına ekler."""
    soru_kalibi = metin_al("\nÖrnek soru kalıbı: ")
    anahtar_metin = metin_al("Anahtar kelimeler (virgülle ayırın): ")
    cevap = metin_al("Verilecek yanıt: ")

    if not soru_kalibi or not anahtar_metin or not cevap:
        return

    anahtar_kelimeler = [
        kelime.strip().lower()
        for kelime in anahtar_metin.split(",")
        if kelime.strip()
    ]
    if not anahtar_kelimeler:
        print("Hata: En az bir geçerli anahtar kelime girmelisiniz.")
        return

    yeni_id = max((k.kural_id for k in kurallar), default=0) + 1
    yeni_kural = SoruKurali(
        kural_id=yeni_id,
        soru_kalibi=soru_kalibi,
        anahtar_kelimeler=anahtar_kelimeler,
        cevap=cevap,
        kullanim_sayisi=0,
    )
    kurallar.append(yeni_kural)

    if kurallari_kaydet(kurallar_yolu, kurallar):
        print(f"Başarılı: #{yeni_id} numaralı yeni kural eklendi ve kaydedildi.")
    else:
        print("Hata: Kural listeye eklendi ancak dosyaya yazılamadı.")


def kurallari_listele(kurallar: list[SoruKurali]) -> None:
    """Kayıtlı tüm kuralları özet biçimde ekrana yazdırır."""
    if not kurallar:
        print("\nHenüz kayıtlı kural bulunmuyor.")
        return

    print("\n--- Kayıtlı Soru-Cevap Kuralları ---")
    for kural in kurallar:
        anahtarlar = ", ".join(kural.anahtar_kelimeler)
        print(
            f"[{kural.kural_id}] Kalıp: {kural.soru_kalibi} | "
            f"Anahtarlar: ({anahtarlar}) | Kullanım: {kural.kullanim_sayisi}"
        )


def istatistikleri_goster(kurallar: list[SoruKurali]) -> None:
    """Kural sayısı ve toplam yanıtlanma sayısını gösterir."""
    toplam_kural = len(kurallar)
    toplam_kullanim = sum(kural.kullanim_sayisi for kural in kurallar)
    en_cok_kullanilan = max(
        kurallar, key=lambda k: k.kullanim_sayisi, default=None
    )

    print("\n--- Sistem İstatistikleri ---")
    print(f"Toplam kural sayısı: {toplam_kural}")
    print(f"Toplam başarılı yanıt sayısı: {toplam_kullanim}")
    if en_cok_kullanilan and en_cok_kullanilan.kullanim_sayisi > 0:
        print(
            f"En çok kullanılan kural: #{en_cok_kullanilan.kural_id} "
            f"({en_cok_kullanilan.soru_kalibi} - {en_cok_kullanilan.kullanim_sayisi} kez)"
        )
    else:
        print("En çok kullanılan kural: Henüz yanıtlanmış soru yok.")