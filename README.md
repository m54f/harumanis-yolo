# Ringkasan Run Training YOLO

Tiap kali `model.train()` dijalankan, Ultralytics menyimpan hasilnya ke folder
baru di dalam `runs/`. Setelah beberapa kali percobaan — ganti learning rate,
ganti resolusi, tambah epoch — folder itu mulai menumpuk. Ada
`mango_yolov8n_cls`, ada `..._improved`, ada `...-2`, `-3`, dan seterusnya.
Mencari run mana yang paling bagus jadi melelahkan karena harus buka
`results.csv` satu per satu.

`summarize_runs.py` dibuat untuk merapikan itu. Script menyusuri folder `runs`,
membaca artefak yang ada, lalu menulis satu laporan Markdown dan dua file CSV
sebagai bahan perbandingan. Script ini hanya membaca file — tidak menjalankan
training, tidak butuh GPU, dan tidak menyentuh isi folder `runs`.

## Apa yang dikerjakan script

- Mencari semua `results.csv` di dalam `runs` dan subfoldernya.
- Membaca metrik per epoch dari file tersebut.
- Membaca konfigurasi training dari `args.yaml` kalau tersedia.
- Menentukan epoch terbaik. Patokannya Top-1 accuracy pada data validasi;
  kalau kolom itu tidak ada, script beralih ke validation loss terendah.
- Mencatat apakah `best.pt` dan `last.pt` ada di folder run.

## Struktur folder

`summarize_runs.py`, `requirements.txt`, dan `README.md` ditaruh di root
proyek, sejajar dengan `runs`:

```text
harumanis-yolo/
├── dataset/
├── runs/
│   ├── mango_yolov8n_cls/
│   ├── mango_yolov8n_cls_improved/
│   ├── mango_yolov8n_cls-2/
│   └── ...
├── summarize_runs.py
├── requirements.txt
└── README.md
```

Folder run yang tidak punya `results.csv` akan dilewati, karena tanpa file itu
metrik per epoch tidak bisa dibaca ulang.

## Yang dibutuhkan

- Python 3.9 atau lebih baru
- PyYAML, untuk membaca `args.yaml`

PyTorch, CUDA, dan Ultralytics tidak perlu terpasang. Script hanya membaca file
hasil training yang sudah ada.

## Instalasi

Aktifkan virtual environment proyek:

```powershell
.\venv\Scripts\Activate.ps1
```

atau, kalau environment-nya bernama `.venv`:

```powershell
.\.venv\Scripts\Activate.ps1
```

lalu pasang dependensinya:

```powershell
python -m pip install -r requirements.txt
```

Isi `requirements.txt` cukup satu baris:

```text
PyYAML>=6.0
```

## Menjalankan

Jalankan dari root proyek, yaitu folder yang berisi `summarize_runs.py` dan
`runs`:

```powershell
python summarize_runs.py
```

## Hasil

Setelah selesai, muncul tiga file di root proyek:

| File | Isi |
|---|---|
| `training_report.md` | Laporan per eksperimen: konfigurasi, ringkasan metrik, checkpoint, dan tabel per epoch |
| `training_summary.csv` | Satu baris per run — untuk membandingkan eksperimen secara cepat |
| `training_epochs.csv` | Metrik setiap epoch dari seluruh run, digabung dalam satu file |

Di `training_report.md`, tiap run memuat jumlah epoch yang tercatat, epoch
terbaik beserta Top-1 (dan Top-5 kalau ada), train loss dan validation loss,
nilai metrik di epoch terakhir, status `best.pt`/`last.pt`, konfigurasi dari
`args.yaml`, tabel metrik per epoch, dan daftar file pendukung yang ditemukan.

## Catatan saat membaca hasilnya

- Top-1 accuracy adalah metrik utama di sini: seberapa sering prediksi kelas
  teratas benar pada data validasi yang tercatat di log.
- Top-5 accuracy tidak banyak membantu untuk dataset 4 kelas, karena semua
  kelas hampir selalu masuk lima prediksi teratas. Jangan dijadikan patokan.
- Train loss dan validation loss sebaiknya dibaca berpasangan. Kalau validation
  loss mulai naik sementara train loss terus turun, itu tanda overfitting.
- Epoch terbaik di laporan dipilih dari metrik validasi yang tercatat di
  `results.csv`, bukan dari evaluasi ulang di data test. Untuk angka final,
  evaluasi `best.pt` sendiri.
- `best.pt` adalah checkpoint dengan validasi terbaik selama training,
  `last.pt` adalah checkpoint di akhir training.
- Tanda "—" berarti data tersebut tidak ada di file hasil training. Tidak
  semua run menyimpan kolom yang sama.
- Laporan ini hanya merekonstruksi apa yang tersimpan di disk. Log terminal
  yang sudah hilang, detail per batch, atau tahapan yang tidak tercatat tidak
  bisa dimunculkan lagi.

## Kalau ada masalah

**Folder `runs` tidak ditemukan.** Pastikan script dijalankan dari root proyek
yang memang punya folder `runs`.

**Tidak ada `results.csv` yang ditemukan.** Berarti run tersebut hanya
menyimpan checkpoint atau gambar, tanpa log metrik per epoch. Run seperti ini
tidak bisa diringkas.

**`args.yaml` gagal dibaca.** PyYAML belum terpasang. Jalankan
`python -m pip install PyYAML`.

**Hanya sebagian run yang muncul.** Cek `results.csv` pada run yang tidak
muncul — kemungkinan kosong atau tidak berisi data per epoch.

## Dataset

Dataset mangga yang dipakai dalam proyek ini:
https://data.mendeley.com/datasets/x6bcr3fkj5

---

Script ini hanya membaca. Folder `runs` asli tidak diubah maupun dihapus.
