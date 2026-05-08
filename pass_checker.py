import tkinter as tk
import string


def check_strength():
    password = entry.get()
    score = 0

    if len(password) >= 8: score += 1
    if any(char.isdigit() for char in password): score += 1
    if any(char.isupper() for char in password) and any(char.islower() for char in password): score += 1
    if any(char in string.punctuation for char in password): score += 1

    if password == "":
        result_label.config(text="الرجاء إدخال كلمة مرور", fg="black")
    elif score == 4:
        result_label.config(text="قوية جداً ✅", fg="green")
    elif score >= 2:
        result_label.config(text="متوسطة ⚠️", fg="orange")
    else:
        result_label.config(text="ضعيفة جداً ❌", fg="red")



root = tk.Tk()
root.title("مشروع تقنية الشبكات - فحص الأمان")
root.geometry("400x300")

tk.Label(root, text="Password Strength Checker", font=("Arial", 14, "bold")).pack(pady=20)
entry = tk.Entry(root, show="*", width=30, font=("Arial", 12))
entry.pack(pady=10)

tk.Button(root, text="افحص القوة", command=check_strength, bg="#2196F3", fg="white", font=("Arial", 10, "bold")).pack(
    pady=10)
result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=20)

root.mainloop()
root = tk.Tk()
root.title("فحص أمان كلمة المرور")
root.geometry("400x350")

tk.Label(root, text="Password Checker", font=("Arial", 16, "bold")).pack(pady=20)

entry = tk.Entry(root, show="*", width=25, font=("Arial", 12))
entry.pack(pady=10)

tk.Button(root, text="افحص الآن", command=check_strength, bg="#2196F3", fg="white", font=("Arial", 10)).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=20)

root.mainloop()
