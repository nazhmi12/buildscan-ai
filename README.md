# 🏗️ Sistem Verifikasi Barang Masuk Toko Bangunan Berbasis Machine Learning

Proyek penelitian Machine Learning untuk otomatisasi verifikasi barang masuk di toko bahan bangunan. Mengintegrasikan **Ekstraksi Bon Tulis Tangan (Document AI)** dengan **Deteksi Jenis Barang Fisik (Computer Vision)** menggunakan pendekatan *Human-in-the-Loop* (AI mendeteksi jenis barang, petugas mengonfirmasi jumlah fisik aktual).

---

## 📌 Latar Belakang & Rumusan Masalah

Pada proses logistik toko bahan bangunan (*receiving goods*), petugas sering menghadapi kendala:
1. **Surat jalan / nota kontan berbentuk tulisan tangan** dengan berbagai gaya tulisan, singkatan lokal (*"smn tgrd"*, *"cat avn pth"*), dan kertas karbon yang buram.
2. **Pengecekan fisik yang memakan waktu**: Petugas harus mencocokkan satu per satu barang yang diturunkan dari truk dengan kertas bon.
3. **Risiko selisih barang**: Kesalahan hitung atau barang tertinggal di truk distributor yang merugikan toko.

**Solusi Sistem:**
* **Modul 1 (Bon Reader)**: AI membaca foto bon tulis tangan secara otomatis dan mengekstrak tabel barang, kuantitas, dan satuan ke format terstruktur (JSON).
* **Modul 2 (Item Detector)**: Petugas memotret barang yang diturunkan, AI secara otomatis mengenali **jenis/kategori/merek barang** (*Object Detection/Classification*), lalu petugas menginput jumlah fisik yang dihitung di lapangan.
* **Modul 3 (Reconciliation Engine)**: Sistem mencocokkan otomatis (*fuzzy matching*) antara bon dan data fisik, serta langsung mengeluarkan status: **COCOK**, **KURANG (Selisih)**, atau **BELUM DITERIMA**.

---

## 📁 Struktur Direktori Proyek

```text
Machine learning Deteksi bon/
├── data/
│   ├── bon/                # Dataset foto bon tulis tangan
│   │   ├── raw/
│   │   └── processed/
│   └── barang/             # Dataset foto fisik barang material
│       ├── raw/
│       └── processed/
├── models/                 # Bobot model terlatih (weights .pt / checkpoints)
├── src/
│   ├── ocr_bon/            # Modul ekstraksi bon tulis tangan (VLM / OCR)
│   │   └── extractor.py
│   ├── object_detection/   # Modul deteksi jenis barang (YOLO / Classifier)
│   │   └── detector.py
│   └── reconciliation/     # Modul pencocokan & rekonsiliasi data
│       └── matcher.py
├── app/
│   └── main.py             # Dashboard interaktif Streamlit
├── notebooks/              # Jupyter Notebook untuk eksperimen & pelatihan
├── requirements.txt
└── README.md
```

---

## 🚀 Cara Menjalankan Prototipe

### 1. Buat Virtual Environment & Install Dependensi
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Jalankan Dashboard Aplikasi
```bash
streamlit run app/main.py
```

Aplikasi web akan terbuka otomatis di browser Anda (`http://localhost:8501`).

---

## 🧪 Metodologi Penelitian & Rekomendasi Skripsi

Untuk penyusunan laporan skripsi / tugas akhir, berikut metrik dan pengujian yang disarankan:

### 1. Evaluasi Modul Pembacaan Bon (Document AI)
* **Metrik**: 
  * *Character Error Rate (CER)* & *Word Error Rate (WER)* untuk keakuratan teks.
  * *Precision*, *Recall*, dan *F1-Score* untuk keakuratan ekstraksi entitas baris (Nama Barang, Qty, Satuan).
* **Perbandingan (Benchmark)**:
  * Bandingkan performa OCR tradisional (**Tesseract / PaddleOCR**) vs Vision-Language Model (**Gemini Vision / Qwen2-VL**) pada bon tulis tangan.

### 2. Evaluasi Modul Deteksi Barang Fisik (Computer Vision)
* **Model**: YOLOv8 / YOLOv11 (Ultralytics).
* **Metrik**: 
  * *Confusion Matrix*, *Top-1 Accuracy*, *Precision*, *Recall*, dan *mAP@50*.
* **Kelas Barang Tahap Awal (Contoh 5 Kelas)**:
  1. `Semen Tiga Roda`
  2. `Semen Gresik`
  3. `Cat Avian`
  4. `Pipa PVC Wavin`
  5. `Bata Ringan (Hebel)`

### 3. Evaluasi Usability & Sistem Rekonsiliasi
* Menguji efisiensi waktu verifikasi barang: perbandingan waktu pengecekan manual vs bantuan sistem AI.

