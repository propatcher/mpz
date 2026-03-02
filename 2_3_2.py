import tkinter as tk

def add(a, b):
    return a + b

def calculate_sum():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        result_label.config(text=f"Сумма равна: {add(num1, num2)}")
    except:
        result_label.config(text="Введите числа")

def run_app():
    global entry_num1, entry_num2, result_label

    root = tk.Tk()
    root.title("Сумматор")

    tk.Label(root, text="Первое число:").pack()
    entry_num1 = tk.Entry(root)
    entry_num1.pack()

    tk.Label(root, text="Второе число:").pack()
    entry_num2 = tk.Entry(root)
    entry_num2.pack()

    tk.Button(root, text="Вычислить", command=calculate_sum).pack()

    result_label = tk.Label(root, text="")
    result_label.pack()

    root.mainloop()

if __name__ == "__main__":
    run_app()