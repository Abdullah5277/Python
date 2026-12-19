import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("Product Info")
root.geometry("400x420")

# Variables to store input
pid_var = tk.StringVar()
pdesc_var = tk.StringVar()
pqty_var = tk.StringVar()
price_var = tk.StringVar()
pcat_var = tk.StringVar(value="Cat 1")

# ----- Product Info Frame -----
frame = tk.LabelFrame(root, text="Product info", padx=15, pady=15)
frame.pack(padx=15, pady=15, fill="both", expand=True)

# Pid
tk.Label(frame, text="Pid").grid(row=0, column=0, sticky="w", pady=5)
tk.Entry(frame, textvariable=pid_var, width=30).grid(row=0, column=1, pady=5)

# Pdesc
tk.Label(frame, text="Pdesc").grid(row=1, column=0, sticky="w", pady=5)
tk.Entry(frame, textvariable=pdesc_var, width=30).grid(row=1, column=1, pady=5)

# Pqty
tk.Label(frame, text="Pqty").grid(row=2, column=0, sticky="w", pady=5)
tk.Entry(frame, textvariable=pqty_var, width=30).grid(row=2, column=1, pady=5)

# Pcat - 2 radio buttons
tk.Label(frame, text="Pcat").grid(row=3, column=0, sticky="w", pady=5)
tk.Radiobutton(frame, text="", variable=pcat_var, value="Cat 1").grid(row=3, column=1, sticky="w")
tk.Radiobutton(frame, text="", variable=pcat_var, value="Cat 2").grid(row=3, column=1, sticky="e")

# Price
tk.Label(frame, text="Price").grid(row=4, column=0, sticky="w", pady=5)
tk.Entry(frame, textvariable=price_var, width=20).grid(row=4, column=1, sticky="w", pady=5)

# ----- Functions -----
def add_product():
    print("Add:", pid_var.get(), pdesc_var.get(), pqty_var.get(), pcat_var.get(), price_var.get())
    messagebox.showinfo("Add", "Product Added!")

def update_product():
    messagebox.showinfo("Update", "Product Updated!")

def delete_product():
    messagebox.showinfo("Delete", "Product Deleted!")

def clear_all():
    pid_var.set("")
    pdesc_var.set("")
    pqty_var.set("")
    price_var.set("")
    pcat_var.set("Cat 1")

# ----- Buttons Frame -----
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", width=10, command=add_product).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update", width=10, command=update_product).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Del", width=10, command=delete_product).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Clear", width=10, command=clear_all).grid(row=1, column=1, padx=5, pady=5)

root.mainloop()