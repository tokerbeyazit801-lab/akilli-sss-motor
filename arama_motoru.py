"""Kullanici sorularini temizleyen ve kurallarla puanlayarak eşleştiren modül."""

import re
from src.modeller import AramaSonucu, SoruKurali

VARSAYILAN_ESIK_PUAN = 0.40
TAM_KALIP_BONUSU = 0.25


def metni_normallestir(metin: str) -> list[str]:
    """Metni küçük harfe çevirir, noktalama işaretlerini temizler ve kelimelere ayirir."""
    temiz = metin.lower().strip()
    temiz = re.sub(r"[^\w\sçğıöşü]", " ", temiz)
    return [kelime for kelime in temiz.split() if len(kelime) > 1]


def kural_puani_hesapla(
    kullanici_kelimeleri: list[str],
    ham_soru: str,
    kural: SoruKurali,
) -> float:
    """Kullanici sorusu ile bir kural arasindaki eşleşme puanini hesaplar."""
    if not kural.anahtar_kelimeler or not kullanici_kelimeleri:
        return 0.0

    eslesen_sayisi = sum(
        1 for anahtar in kural.anahtar_kelimeler if anahtar in kullanici_kelimeleri
    )
    temel_oran = eslesen_sayisi / len(kural.anahtar_kelimeler)

    bonus = 0.0
    # Tam soru kalıbı cümle içinde geçiyorsa ek puan verilir.
    if kural.soru_kalibi.lower() in ham_soru.lower():
        bonus = TAM_KALIP_BONUSU

    return temel_oran + bonus


def en_iyi_cevabi_bul(
    ham_soru: str,
    kurallar: list[SoruKurali],
    esik_puan: float = VARSAYILAN_ESIK_PUAN,
) -> AramaSonucu:
    """Tüm kurallar içinde en yüksek puanı alan kuralı bulur ve sonucu döndürür."""
    kullanici_kelimeleri = metni_normallestir(ham_soru)
    en_iyi_kural: SoruKurali | None = None
    en_yuksek_puan = 0.0

    for kural in kurallar:
        puan = kural_puani_hesapla(kullanici_kelimeleri, ham_soru, kural)
        if puan > en_yuksek_puan:
            en_yuksek_puan = puan
            en_iyi_kural = kural

    sonuc = AramaSonucu(en_iyi_kural, en_yuksek_puan)
    if sonuc.eslesme_var_mi(esik_puan) and en_iyi_kural is not None:
        en_iyi_kural.kullanimi_artir()
        return sonuc

    return AramaSonucu(None, en_yuksek_puan)