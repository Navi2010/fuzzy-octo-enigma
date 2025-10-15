import tkinter as tk

def check_strength():
    password = entry_password.get()
    length = len(password)
    
    if length == 0:
        strength = ""
    elif length < 6:
        strength = "Weak 😬"
    elif 6 <= length < 10:
        strength = "Medium 🙂"
    else:
        strength = "Strong 💪"
    
    label_result.config(text=f"Password Strength: {strength}")

# create main window
root = tk.Tk()
root.title("Password Strength Checker 🔒")
root.geometry("350x200")

# labels and entry
tk.Label(root, text="Enter Password:").pack(pady=10)
entry_password = tk.Entry(root, show="*")
entry_password.pack(pady=5)

# check button
tk.Button(root, text="Check Strength", command=check_strength).pack(pady=10)

# result label
label_result = tk.Label(root, text="", font=("Arial", 12), fg="blue")
label_result.pack(pady=10)

# run app
root.mainloop()
