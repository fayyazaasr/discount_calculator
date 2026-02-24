import tkinter as tk
from tkinter import messagebox

def calculate_discount():
    try:
        price = float(entry_price.get())
        discount = float(entry_discount.get())
        quantity = int(entry_quantity.get())

        total_price = price * quantity
        discount_amount = total_price * (discount / 100)
        final_price = total_price - discount_amount

        result_label.config(
            text=f"Final Price: Rp {final_price:,.2f}"
        )
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Window setup
window = tk.Tk()
window.title("Discount Calculator")
window.geometry("350x300")

# Title
tk.Label(window, text="Discount Calculator", font=("Arial", 14, "bold")).pack(pady=10)

# Price
tk.Label(window, text="Original Price").pack()
entry_price = tk.Entry(window)
entry_price.pack()

# Discount
tk.Label(window, text="Discount (%)").pack()
entry_discount = tk.Entry(window)
entry_discount.pack()

# Quantity
tk.Label(window, text="Quantity").pack()
entry_quantity = tk.Entry(window)
entry_quantity.pack()

# Button
tk.Button(window, text="Calculate", command=calculate_discount).pack(pady=10)

# Result
result_label = tk.Label(window, text="Final Price: Rp 0.00", font=("Arial", 11))
result_label.pack(pady=10)

window.mainloop()