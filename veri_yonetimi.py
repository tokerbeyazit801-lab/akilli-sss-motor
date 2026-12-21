"""Kurallarin ve cevapsiz sorularin JSON dosyalarindan okunmasini ve kaydedilmesini sağlar."""

import json
from pathlib import Path
from src.modeller import SoruKurali


def kurallari_yukle(dosya_yolu: str) -> list[SoruKurali]:
    """JSON dosyasindaki kural kayitlarini SoruKurali nesnelerine dönüştürür."""
    yol = Path(dosya_yolu)
    if not yol.exists():
        return []

    try:
        with yol.open("r", encoding="utf-8") as dosya:
            ham_veri = json.load(dosya)
    except (OSError, json.JSONDecodeError):
        return []

    if not isinstance(ham_veri, list):
        return []

    kurallar: list[SoruKurali] = []
    for kayit in ham_veri:
        if not isinstance(kayit, dict):
            continue
        try:
            kurallar.append(SoruKurali.sozlukten_olustur(kayit))
        except (KeyError, TypeError, ValueError):
            # Eksik veya bozuk bir kayıt tüm dosyanın okunmasını engellemesin.
            continue

    return kurallar


def kurallari_kaydet(dosya_yolu: str, kurallar: list[SoruKurali]) -> bool:
    """SoruKurali listesini JSON dosyasına yazar; başarılıysa True döndürür."""
    yol = Path(dosya_yolu)
    try:
        yol.parent.mkdir(parents=True, exist_ok=True)
        sozluk_listesi = [kural.sozluge_cevir() for kural in kurallar]
        with yol.open("w", encoding="utf-8") as dosya:
            json.dump(sozluk_listesi, dosya, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False


def cevapsiz_soru_kaydet(dosya_yolu: str, soru: str, en_yuksek_puan: float) -> bool:
    """Eşik puanı geçemeyen soruyu cevapsiz_sorular.json dosyasına ekler."""
    yol = Path(dosya_yolu)
    mevcut_kayitlar: list[dict] = []

    if yol.exists():
        try:
            with yol.open("r", encoding="utf-8") as dosya:
                okunan = json.load(dosya)
            if isinstance(okunan, list):
                mevcut_kayitlar = okunan
        except (OSError, json.JSONDecodeError):
            mevcut_kayitlar = []

    mevcut_kayitlar.append(
        {
            "soru": soru.strip(),
            "en_yuksek_puan": round(en_yuksek_puan, 2),
        }
    )

    try:
        yol.parent.mkdir(parents=True, exist_ok=True)
        with yol.open("w", encoding="utf-8") as dosya:
            json.dump(mevcut_kayitlar, dosya, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False