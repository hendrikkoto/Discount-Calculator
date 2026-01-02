# 🐍 DISKON CALCULATOR
## _Smart GUI-based Financial Tool for Daily Transactions_

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Library](https://img.shields.io/badge/Library-Tkinter-yellow?style=for-the-badge)](https://docs.python.org/3/library/tkinter.html)

Aplikasi desktop minimalis untuk menghitung harga akhir setelah diskon. Program ini dirancang dengan Python untuk memberikan kemudahan bagi pengguna dalam melakukan simulasi harga belanja.

- 📊 Input dinamis untuk Harga, Persentase Diskon, dan Jumlah Barang.
- 🛡️ Validasi data menggunakan *error message box*.
- 💡 Kode yang efisien dengan implementasi *list comprehension*.

## Core Features

- **Automatic Field Generation**: Label dan kolom input dibuat secara otomatis melalui perulangan (*loop*).
- **Error Handling**: Memberikan peringatan instan jika pengguna memasukkan karakter non-angka.
- **Instant Result**: Hasil perhitungan ditampilkan langsung dalam format mata uang yang rapi.

## Tech Stack

Program ini dibangun dengan modul standar Python tanpa perlu instalasi pihak ketiga:

| Library | Function |
| ------ | ------ |
| **Tkinter** | Library utama untuk membangun Graphical User Interface (GUI). |
| **Messagebox** | Mengelola jendela pop-up untuk interaksi error kepada pengguna. |

## Implementation Code

Bagian inti dari logika perhitungan menggunakan pendekatan Pythonic:

```python
# Contoh logika pengambilan data di dalam aplikasi
h, d, j = [float(entries[f].get()) for f in fields]
total = (h * j) * (1 - d / 100)
