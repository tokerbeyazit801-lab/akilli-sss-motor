# Akıllı SSS ve Bilgi Asistanı (`AkilliSSS`)

Programlama 1 dönem sonu projesi kapsamında geliştirilen, harici ağır bağımlılıklara ihtiyaç duymayan **kural ve anahtar kelime tabanlı modüler Python konsol uygulaması**.

## Özellikler
- **Puanlamalı soru eşleştirme:** Kullanıcı sorularını normalleştirerek `data/kurallar.json` içindeki kurallarla karşılaştırır, anahtar kelime kapsama oranı ve tam kalıp bonusu üzerinden puan hesaplar.
- **Cevapsız soru takibi:** Eşik puanın altında kalan soruları inceleme amacıyla `data/cevapsiz_sorular.json` dosyasına kaydeder.
- **Dinamik kural yönetimi:** Yeni kural ekleme, mevcut kuralları ve kullanım sayaçlarını listeleme, özet istatistik görüntüleme.
- **Kalıcı veri ve güvenli akış:** JSON tabanlı kayıt, geçersiz menü girdilerinde çökmeden yeniden isteme ve çıkışta veri kaydı.

## Proje Yapısı
```text
akilli-sss-motoru/
├── main.py
├── .gitignore
├── README.md
├── src/
│   ├── __init__.py
│   ├── modeller.py
│   ├── arama_motoru.py
│   ├── veri_yonetimi.py
│   └── arayuz.py
├── data/
│   ├── kurallar.json
│   └── cevapsiz_sorular.json
└── docs/
    └── sunum.html
