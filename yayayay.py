import tkinter as tk

def calculate_interest():
    try:
        principal = float(entry_principal.get())
        rate = float(entry_rate.get())
        time = float(entry_time.get())

        simple_interest = (principal * rate * time) / 100
        compound_interest = principal * ((1 + rate / 100) ** time) - principal

        label_result.config(text=f"Simple Interest: {simple_interest:.2f}\nCompound Interest: {compound_interest:.2f}")
    except ValueError:
        label_result.config(text="Please enter valid numbers!")

# create main window
root = tk.Tk()
root.title("Interest Calculator 🏦")
root.geometry("350x300")

# labels and entries
tk.Label(root, text="Principal Amount:").pack(pady=5)
entry_principal = tk.Entry(root)
entry_principal.pack(pady=5)

tk.Label(root, text="Rate of Interest (%):").pack(pady=5)
entry_rate = tk.Entry(root)
entry_rate.pack(pady=5)

tk.Label(root, text="Time Period (years):").pack(pady=5)
entry_time = tk.Entry(root)
entry_time.pack(pady=5)

# calculate button
tk.Button(root, text="Calculate", command=calculate_interest).pack(pady=10)

# result label
label_result = tk.Label(root, text="", font=("Arial", 12), fg="blue")
label_result.pack(pady=10)

# run app
root.mainloop()
