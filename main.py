"""Akilli SSS ve Bilgi Asistani uygulamasinin başlangiç. noktasi."""

from pathlib import Path
from src.arayuz import (
    ana_menuyu_yazdir,
    istatistikleri_goster,
    kurallari_listele,
    menu_secimi_al,
    soru_sor_akisi,
    yeni_kural_ekle_akisi,
)
from src.veri_yonetimi import kurallari_kaydet, kurallari_yukle

KURALLAR_DOSYASI = str(Path("data") / "kurallar.json")
CEVAPSIZ_DOSYASI = str(Path("data") / "cevapsiz_sorular.json")


def main() -> None:
    """Uygulama yaşam döngüsünü başlatir ve yönetir."""
    kurallar = kurallari_yukle(KURALLAR_DOSYASI)
    print(f"Bilgi bankasi yüklendi ({len(kurallar)} kural).")

    while True:
        ana_menuyu_yazdir()
        secim = menu_secimi_al()

        if secim == "1":
            soru_sor_akisi(kurallar, KURALLAR_DOSYASI, CEVAPSIZ_DOSYASI)
        elif secim == "2":
            yeni_kural_ekle_akisi(kurallar, KURALLAR_DOSYASI)
        elif secim == "3":
            kurallari_listele(kurallar)
        elif secim == "4":
            istatistikleri_goster(kurallar)
        elif secim == "5":
            kurallari_kaydet(KURALLAR_DOSYASI, kurallar)
            print("Veriler kaydedildi. Programdan çikiliyor...")
            break


if __name__ == "__main__":
    main()