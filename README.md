# Quick Sort Iteratif vs Rekursif — Transaksi Kartu Kredit

Tugas Besar Analisis Kompleksitas Algoritma (Topik 43).
Membandingkan running time Quick Sort **iteratif** (stack eksplisit) dan
**rekursif** untuk mengurutkan nominal transaksi pada
[Credit Card Fraud Detection Dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud).

**Demo:** _(isi link Streamlit Community Cloud setelah deploy)_
**Laporan:** [docs/Laporan_TB_AKA.docx](docs/Laporan_TB_AKA.docx)

## Anggota Kelompok
| Nama | NIM |
|------|-----|
| ...  | ... |

## Fitur Aplikasi
- Pilih algoritma: iteratif, rekursif, atau keduanya
- Tentukan ukuran input (n) atau pakai preset
- Skenario data: acak, terurut, hampir terurut, terbalik
- Strategi pivot: elemen terakhir, tengah, acak
- Tabel perbandingan running time + jumlah perbandingan, swap, kedalaman stack
- Grafik interaktif (skala log & kurva teoritis n log n / n²)
- Preview data sebelum & sesudah diurutkan, unduh hasil CSV

## Menjalankan Secara Lokal
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Unit Test
```powershell
python -m pytest -v
```

## Mengulang Eksperimen Laporan
```powershell
python scripts/run_experiments.py
```
Hasil (CSV & grafik PNG) tersimpan di folder `results/`.

## Dataset
File asli `creditcard.csv` (150 MB) tidak disertakan karena melebihi batas
GitHub. Repository ini menyertakan `data/transactions.csv` (kolom id, Time,
Amount, Class) yang dibuat dengan `python scripts/make_subset.py`.

## Struktur Proyek
```
app.py                      # antarmuka Streamlit
src/quicksort.py            # Quick Sort rekursif & iteratif
src/dataset.py              # loader dataset & skenario uji
src/benchmark.py            # pengukuran running time
src/charts.py               # grafik Plotly
scripts/make_subset.py      # membuat data/transactions.csv
scripts/run_experiments.py  # eksperimen E1-E6 untuk laporan
tests/                      # unit test (pytest)
results/                    # hasil eksperimen (CSV & PNG)
docs/                       # laporan akhir
```
