# 💕 Daily Life with Kasumi

> *A short slice-of-life visual novel about spending time with Kasumi.*

![Ren'Py](https://img.shields.io/badge/Engine-Ren'Py-ff69b4?style=flat-square)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=flat-square)
![Language](https://img.shields.io/badge/Language-Indonesian-green?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=flat-square)

---

## 📖 Tentang Game

**Daily Life with Kasumi** adalah visual novel berbahasa Indonesia yang dibuat menggunakan engine [Ren'Py](https://www.renpy.org/). Pemain mengambil peran sebagai **Ryota**, yang diajak oleh teman sekelasnya, **Kasumi**, untuk jalan-jalan bersama. Pilihan yang diambil akan menentukan bagaimana hubungan mereka berkembang.

Game ini cocok dimainkan oleh siapa saja yang menyukai visual novel slice-of-life ringan dengan cerita yang hangat dan sederhana.

---

## 🎮 Fitur

- 🗺️ **Multiple Ending** — Pilihan dialogmu menentukan akhir cerita
- 🎵 **Background Music & Voice** — Dilengkapi musik latar dan audio karakter
- 🖼️ **Ilustrasi Karakter & Latar** — Sprite karakter ekspresif dengan berbagai emosi
- 💬 **Dialog Bahasa Indonesia** — Seluruh cerita ditulis dalam Bahasa Indonesia
- ⚡ **Transisi Halus** — Efek fade, dissolve, dan punch yang dinamis

---

## 🌿 Alur Cerita

Kasumi menghampiri Ryota sepulang sekolah dan mengajaknya untuk jalan-jalan. Dari satu percakapan sederhana ini, cerita bisa berkembang ke berbagai arah tergantung pilihanmu:

| Pilihan | Akhir |
|--------|-------|
| Setuju langsung sehabis sekolah | 🌸 **Happy End** — Jalan-jalan sore ke taman bersama Kasumi |
| Menunda ke hari Minggu | 🌼 **Alternate End** — Janjian pagi hari di taman hari Minggu |
| Selalu menolak | 😤 **Bad End** — Kasumi pergi kesal, cerita diulang dari awal |

---

## 📁 Struktur Proyek

```
DailylifewithKasumi/
├── game/
│   ├── script.rpy          # Skrip utama & alur cerita
│   ├── options.rpy         # Konfigurasi game (nama, versi, audio)
│   ├── screens.rpy         # Tampilan UI & layar menu
│   ├── gui.rpy             # Pengaturan antarmuka grafis
│   ├── images/             # Aset gambar (splash, background, sprite)
│   │   ├── splash.png
│   │   └── ...
│   ├── audio/
│   │   ├── musik/
│   │   │   └── bgmusic.mp3
│   │   └── *.ogg           # File audio karakter
│   └── gui/
│       └── window_icon.png
└── DailylifewithKasumi.py  # Entry point Ren'Py
```

---

## 🚀 Cara Menjalankan

### Prasyarat

- [Ren'Py SDK](https://www.renpy.org/latest.html) versi terbaru

### Langkah-langkah

1. **Clone repositori ini**
   ```bash
   git clone https://github.com/username/DailylifewithKasumi.git
   ```

2. **Buka Ren'Py Launcher**

3. **Klik "preferences"** dan arahkan ke folder proyek ini

4. **Pilih proyek** `DailylifewithKasumi` dari daftar

5. **Klik "Launch Project"** — selesai! 🎉

### Alternatif (jika sudah ada build)

Jalankan langsung executable yang tersedia di folder distribusi:
- Windows: `DailylifewithKasumi.exe`
- macOS: `DailylifewithKasumi.app`
- Linux: `DailylifewithKasumi.sh`

---

## ⚙️ Konfigurasi

Pengaturan utama game ada di `game/options.rpy`:

| Pengaturan | Nilai |
|-----------|-------|
| Nama Game | Daily life with Kasumi |
| Versi | 1.0 |
| Kecepatan Teks | 38 karakter/detik |
| Auto-forward | 15 detik |
| Musik | ✅ Aktif |
| Sound Effect | ✅ Aktif |
| Voice | ✅ Aktif |

---

## 🛠️ Teknologi

- **Engine**: [Ren'Py](https://www.renpy.org/) — Python-based visual novel engine
- **Bahasa Skrip**: Ren'Py Script (`.rpy`) + Python
- **Format Audio**: `.mp3`, `.ogg`
- **Format Gambar**: `.png`

---

## 👤 Karakter

### Kasumi
Teman sekelas Ryota yang ceria dan aktif. Ia yang pertama mengambil inisiatif untuk mengajak jalan-jalan. Kasumi memiliki berbagai ekspresi — dari senang (`happyend`), penasaran (`interested1`), hingga marah (`angry3`) — tergantung bagaimana Ryota meresponsnya.

### Ryota *(Karakter Pemain)*
Tokoh utama yang dikendalikan pemain. Kepribadiannya ditentukan dari pilihan dialog yang kamu buat.

---

## 📝 Lisensi

Proyek ini dibuat menggunakan Ren'Py Engine. File `DailylifewithKasumi.py` mengikuti lisensi MIT dari Ren'Py (Copyright 2004-2023 Tom Rothamel). Aset game (gambar, audio, skrip cerita) adalah karya original pengembang.

---

## 🙏 Kredit

- **Ren'Py Engine** oleh [Tom Rothamel](https://github.com/renpytom)
- Dibuat dengan ❤️ menggunakan Ren'Py

---

*"Bro, peka dikit lah"* — Kasumi, probably.
