import tkinter as tk
from tkinter import messagebox

def hitung_harga():
    try:
        # Mengambil nilai langsung dengan list comprehension
        h, d, j = [float(entries[f].get()) for f in fields]
        total = (h * j) * (1 - d / 100)
        label_hasil.config(text=f"Total Akhir: Rp {total:,.2f}")
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka yang valid!")

root = tk.Tk()
root.title("Kalkulator Diskon")
root.geometry("300x320")

fields = ["Harga Satuan (Rp)", "Diskon (%)", "Jumlah Barang"]
entries = {}

# Membuat Label dan Entry secara otomatis menggunakan loop
for field in fields:
    tk.Label(root, text=field).pack(pady=2)
    e = tk.Entry(root)
    e.pack(pady=5)
    if "Jumlah" in field: e.insert(0, "1") # Default jumlah
    entries[field] = e

tk.Button(root, text="Hitung", command=hitung_harga, bg="blue", fg="white").pack(pady=15)
label_hasil = tk.Label(root, text="Total Akhir: Rp 0", font=("Arial", 11, "bold"))
label_hasil.pack()

root.mainloop()