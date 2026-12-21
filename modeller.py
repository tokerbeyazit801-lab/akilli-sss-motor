"""Projedeki temel veri modellerini ve siniflari barindiran modül."""


class SoruKurali:
    """Bilgi bankasindaki tek bir soru-cevap kuralini temsil eder."""

    def _init_(
        self,
        kural_id: int,
        soru_kalibi: str,
        anahtar_kelimeler: list[str],
        cevap: str,
        kullanim_sayisi: int = 0,
    ) -> None:
        self.kural_id = kural_id
        self.soru_kalibi = soru_kalibi
        self.anahtar_kelimeler = [k.lower().strip() for k in anahtar_kelimeler]
        self.cevap = cevap
        self.kullanim_sayisi = kullanim_sayisi

    def kullanimi_artir(self) -> None:
        """Kural her eşleştiğinde kullanim sayacini bir artirir."""
        self.kullanim_sayisi += 1

    def sozluge_cevir(self) -> dict:
        """JSON kaydi için nesneyi sözlük yapisina dönüştürür."""
        return {
            "kural_id": self.kural_id,
            "soru_kalibi": self.soru_kalibi,
            "anahtar_kelimeler": self.anahtar_kelimeler,
            "cevap": self.cevap,
            "kullanim_sayisi": self.kullanim_sayisi,
        }

    @classmethod
    def sozlukten_olustur(cls, veri: dict) -> "SoruKurali":
        """Sözlük verisinden SoruKurali nesnesi üretir."""
        return cls(
            kural_id=int(veri["kural_id"]),
            soru_kalibi=str(veri["soru_kalibi"]),
            anahtar_kelimeler=list(veri["anahtar_kelimeler"]),
            cevap=str(veri["cevap"]),
            kullanim_sayisi=int(veri.get("kullanim_sayisi", 0)),
        )


class AramaSonucu:
    """Kullanici sorusuna karşilik bulunan en iyi eşleşme sonucunu tutar."""

    def _init_(self, kural: SoruKurali | None, puan: float) -> None:
        self.kural = kural
        self.puan = round(puan, 2)

    def eslesme_var_mi(self, esik_deger: float) -> bool:
        """Bulunan puanin belirlenen eşik değerden yüksek olup olmadiğini kontrol eder."""
        return self.kural is not None and self.puan >= esik_deger


