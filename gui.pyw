"""Akilli SSS asistani icin tkinter arayuzu. main.py ile ayni klasore koyun."""

import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from src.arama_motoru import VARSAYILAN_ESIK_PUAN, en_iyi_cevabi_bul
from src.modeller import SoruKurali
from src.veri_yonetimi import (
    cevapsiz_soru_kaydet,
    kurallari_kaydet,
    kurallari_yukle,
)

VERI = Path(__file__).parent / "data"
KURALLAR = str(VERI / "kurallar.json")
CEVAPSIZ = str(VERI / "cevapsiz_sorular.json")


class Uygulama(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Akıllı SSS Asistanı")
        self.geometry("680x460")
        self.option_add("*Font", ("Segoe UI", 11))
        self.kurallar = kurallari_yukle(KURALLAR)

        sekmeler = ttk.Notebook(self)
        sekmeler.pack(fill="both", expand=True, padx=12, pady=12)
        sor = ttk.Frame(sekmeler, padding=12)
        ekle = ttk.Frame(sekmeler, padding=12)
        liste = ttk.Frame(sekmeler, padding=12)
        sekmeler.add(sor, text="Soru sor")
        sekmeler.add(ekle, text="Kural ekle")
        sekmeler.add(liste, text="Kurallar")

        # Soru sor
        ttk.Label(sor, text="Sorunuz").pack(anchor="w")
        self.soru = ttk.Entry(sor)
        self.soru.pack(fill="x", pady=6)
        self.soru.bind("<Return>", lambda _: self.sor())
        ttk.Button(sor, text="Yanıt bul", command=self.sor).pack(anchor="e")
        self.yanit = ttk.Label(sor, wraplength=600, justify="left")
        self.yanit.pack(anchor="w", pady=16)

        # Kural ekle
        self.alanlar = []
        for etiket in ("Örnek soru", "Anahtar kelimeler (virgülle ayırın)", "Yanıt"):
            ttk.Label(ekle, text=etiket).pack(anchor="w")
            alan = ttk.Entry(ekle)
            alan.pack(fill="x", pady=(4, 12))
            self.alanlar.append(alan)
        ttk.Button(ekle, text="Kuralı ekle", command=self.ekle).pack(anchor="e")

        # Kural listesi
        self.tablo = ttk.Treeview(liste, columns=("soru", "kullanim"), show="headings")
        self.tablo.heading("soru", text="Soru")
        self.tablo.heading("kullanim", text="Kullanım")
        self.tablo.column("soru", width=500)
        self.tablo.column("kullanim", width=90, anchor="center")
        self.tablo.pack(fill="both", expand=True)

        self.listeyi_yenile()
        self.soru.focus()

    def listeyi_yenile(self) -> None:
        self.tablo.delete(*self.tablo.get_children())
        for k in self.kurallar:
            self.tablo.insert("", "end", values=(k.soru_kalibi, k.kullanim_sayisi))

    def sor(self) -> None:
        soru = self.soru.get().strip()
        if not soru:
            return
        sonuc = en_iyi_cevabi_bul(soru, self.kurallar, VARSAYILAN_ESIK_PUAN)
        if sonuc.kural is not None:
            self.yanit.config(text=sonuc.kural.cevap)
            kurallari_kaydet(KURALLAR, self.kurallar)
            self.listeyi_yenile()
        else:
            cevapsiz_soru_kaydet(CEVAPSIZ, soru, sonuc.puan)
            self.yanit.config(text="Bu soruya uygun bir yanıt bulunamadı.")

    def ekle(self) -> None:
        soru, anahtar, cevap = (a.get().strip() for a in self.alanlar)
        kelimeler = [k.strip().lower() for k in anahtar.split(",") if k.strip()]
        if not (soru and kelimeler and cevap):
            messagebox.showwarning("Eksik bilgi", "Lütfen üç alanı da doldurun.")
            return
        yeni_id = max((k.kural_id for k in self.kurallar), default=0) + 1
        self.kurallar.append(SoruKurali(yeni_id, soru, kelimeler, cevap))
        if not kurallari_kaydet(KURALLAR, self.kurallar):
            messagebox.showerror("Hata", "Kural dosyaya yazılamadı.")
            return
        for alan in self.alanlar:
            alan.delete(0, "end")
        self.listeyi_yenile()
        messagebox.showinfo("Tamam", "Kural eklendi.")


if __name__ == "__main__":
    Uygulama().mainloop()