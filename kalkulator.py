import tkinter as tk

# Membuat jendela utama
root = tk.Tk()
root.title("Kalkulator Sederhana")

# Entry untuk menampilkan input/output
entry = tk.Entry(root, width=20, font=('Arial', 18), borderwidth=5, justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Fungsi untuk tombol
def klik(tombol):
    if tombol == "=":
        try:
            hasil = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(hasil))
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif tombol == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, tombol)

# Daftar tombol
tombol_list = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "C", "0", "=", "+"
]

# Membuat tombol-tombol
row_val = 1
col_val = 0

for tombol in tombol_list:
    tk.Button(root, text=tombol, width=5, height=2, font=('Arial', 18),
              command=lambda t=tombol: klik(t)).grid(row=row_val, column=col_val)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

root.mainloop()
