# YOLO Training Run Summarizer

Program ini digunakan untuk merangkum riwayat eksperimen training YOLO yang tersimpan di folder `runs`. Program membaca file hasil training seperti `results.csv` dan konfigurasi `args.yaml`, kemudian membuat laporan Markdown dan file CSV untuk analisis.

## 1. Fitur

- Mendeteksi folder eksperimen di dalam `runs` secara rekursif.
- Membaca metrik perkembangan training per epoch dari `results.csv`.
- Membaca konfigurasi training dari `args.yaml` jika tersedia.
- Mengidentifikasi epoch terbaik berdasarkan Top-1 Accuracy. Jika metrik tersebut tidak tersedia, program mencoba menggunakan validation loss terendah.
- Memeriksa keberadaan checkpoint `best.pt` dan `last.pt`.
- Membuat laporan gabungan untuk seluruh eksperimen yang ditemukan.

## 2. Struktur folder

Letakkan `summarize_runs.py`, `README.md`, dan `requirements.txt` di direktori utama proyek YOLO.

Contoh:

```text
harumanis-yolo/
├── dataset/
├── runs/
│   ├── classify/
│   ├── mango_yolov8n_cls/
│   ├── mango_yolov8n_cls_improved/
│   ├── mango_yolov8n_cls-2/
│   └── ...
├── summarize_runs.py
├── requirements.txt
└── README.md
```

Folder `runs` dan subfolder eksperimennya harus berisi artefak training Ultralytics. File `results.csv` digunakan untuk membaca perkembangan metrik epoch, sedangkan `args.yaml` digunakan untuk membaca konfigurasi.

## 3. Persyaratan

- Python 3.9 atau lebih baru.
- File hasil training Ultralytics yang memiliki `results.csv`.
- `PyYAML` untuk membaca konfigurasi `args.yaml`.

Program ini tidak menjalankan training YOLO dan tidak memerlukan PyTorch, CUDA, atau Ultralytics terpasang. Program hanya membaca file hasil training yang sudah ada.

## 4. Instalasi

Aktifkan virtual environment proyek terlebih dahulu.

### Windows PowerShell

Jika environment bernama `.venv`:

```powershell
.\.venv\Scripts\Activate.ps1
```

Jika environment bernama `venv`:

```powershell
.\venv\Scripts\Activate.ps1
```

Pasang dependensi:

```powershell
python -m pip install -r requirements.txt
```

## 5. Menjalankan program

Pastikan terminal berada di direktori utama proyek, yaitu direktori yang berisi `summarize_runs.py` dan folder `runs`.

```powershell
python summarize_runs.py
```

Program akan mencari file `results.csv` di dalam `runs` dan seluruh subfoldernya.

## 6. Hasil keluaran

Jika berhasil, program membuat tiga file di direktori utama proyek:

| File | Keterangan |
|---|---|
| `training_report.md` | Laporan setiap eksperimen, konfigurasi, metrik epoch, dan checkpoint |
| `training_summary.csv` | Ringkasan perbandingan eksperimen |
| `training_epochs.csv` | Data metrik setiap epoch dari seluruh eksperimen |

### Isi laporan Markdown

`training_report.md` berisi:
- Ringkasan seluruh eksperimen.
- Jumlah epoch yang tercatat.
- Epoch terbaik.
- Top-1 Accuracy dan Top-5 Accuracy jika tersedia.
- Train loss dan validation loss jika tersedia.
- Nilai metrik pada epoch terakhir.
- Informasi checkpoint `best.pt` dan `last.pt`.
- Konfigurasi training dari `args.yaml`.
- Tabel perkembangan metrik pada setiap epoch.
- Daftar beberapa file pendukung yang ditemukan.

## 7. Catatan interpretasi

- Top-1 Accuracy menunjukkan proporsi prediksi kelas teratas yang benar pada data evaluasi yang tercatat di log Ultralytics.
- Top-5 Accuracy kurang informatif untuk dataset dengan empat kelas karena seluruh kelas dapat masuk dalam lima prediksi teratas. Utamakan Top-1 Accuracy dan metrik lain yang relevan.
- Train loss dan validation loss perlu dibaca bersama. Validation loss yang memburuk ketika train loss terus membaik dapat menjadi indikasi overfitting.
- Epoch terbaik dalam laporan dipilih dari metrik validasi yang tersedia di `results.csv`. Program tidak menjalankan evaluasi ulang terhadap dataset test.
- `best.pt` adalah checkpoint terbaik yang disimpan oleh proses training, sedangkan `last.pt` adalah checkpoint terakhir yang tersimpan.
- Tidak semua eksperimen pasti memiliki semua file atau kolom metrik. Jika tidak tersedia, laporan menampilkan tanda `—` atau status tidak ditemukan.
- Program merekonstruksi riwayat berdasarkan artefak yang tersimpan. Program tidak dapat menampilkan detail batch, log terminal yang sudah hilang, atau tahapan yang tidak dicatat ke file.

## 8. Troubleshooting

### `Folder runs tidak ditemukan`

Pastikan file `summarize_runs.py` berada di direktori utama proyek yang memiliki folder `runs`.

### `Tidak ditemukan results.csv`

Pastikan eksperimen training menyimpan file `results.csv`. Jika folder hanya berisi checkpoint atau gambar, program tidak dapat merekonstruksi metrik per epoch untuk run tersebut.

### Konfigurasi tidak terbaca

Pastikan `PyYAML` telah dipasang:

```powershell
python -m pip install PyYAML
```

Periksa apakah file `args.yaml` tersedia di folder eksperimen.

### Hanya sebagian eksperimen muncul

Program hanya memasukkan folder yang memiliki `results.csv` berisi data epoch. Periksa kembali artefak pada folder eksperimen yang tidak muncul.

---

**Catatan:** Simpan folder `runs` asli. Program ini hanya membaca artefak training dan membuat file laporan; tidak mengubah atau menghapus hasil eksperimen.
dataset : [https://data.mendeley.com/datasets/x6bcr3fkj5?utm_source=chatgpt.com]