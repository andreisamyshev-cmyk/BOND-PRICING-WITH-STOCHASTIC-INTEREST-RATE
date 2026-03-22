import tkinter as tk
from tkinter import messagebox
from math import sqrt, exp

# Создаем главное окно
root = tk.Tk()
root.title("Расчет ценообразования облигаций")
root.geometry("500x450")
root.resizable(False, False)

# Заголовок
title_label = tk.Label(root, text="Введите значения", font=("Arial", 14, "bold"))
title_label.pack(pady=10)

# Параметр 1
frame1 = tk.Frame(root)
frame1.pack(pady=5)
label1 = tk.Label(frame1, text="n", width=12, anchor="w")
label1.pack(side=tk.LEFT, padx=5)
entry1 = tk.Entry(frame1, width=15)
entry1.insert(0, "10")
entry1.pack(side=tk.LEFT, padx=5)
percent_label1 = tk.Label(frame1, text="период модели", width=25)
percent_label1.pack(side=tk.LEFT)

# Параметр 2
frame2 = tk.Frame(root)
frame2.pack(pady=5)
label2 = tk.Label(frame2, text="T", width=12, anchor="w")
label2.pack(side=tk.LEFT, padx=5)
entry2 = tk.Entry(frame2, width=15)
entry2.insert(0, "10")
entry2.pack(side=tk.LEFT, padx=5)
percent_label2 = tk.Label(frame2, text="период времени (годы)", width=25)
percent_label2.pack(side=tk.LEFT)

# Параметр 3
frame3 = tk.Frame(root)
frame3.pack(pady=5)
label3 = tk.Label(frame3, text="r0", width=12, anchor="w")
label3.pack(side=tk.LEFT, padx=5)
entry3 = tk.Entry(frame3, width=15)
entry3.insert(0, "5")
entry3.pack(side=tk.LEFT, padx=5)
percent_label3 = tk.Label(frame3, text="начальная ставка (%)", width=25)
percent_label3.pack(side=tk.LEFT)

# Параметр 4
frame4 = tk.Frame(root)
frame4.pack(pady=5)
label4 = tk.Label(frame4, text="σ", width=12, anchor="w")
label4.pack(side=tk.LEFT, padx=5)
entry4 = tk.Entry(frame4, width=15)
entry4.insert(0, "0.1")
entry4.pack(side=tk.LEFT, padx=5)
percent_label4 = tk.Label(frame4, text="волатильность %-ой ставки", width=25)
percent_label4.pack(side=tk.LEFT)

# Параметр 5
frame5 = tk.Frame(root)
frame5.pack(pady=5)
label5 = tk.Label(frame5, text="t", width=12, anchor="w")
label5.pack(side=tk.LEFT, padx=5)
entry5 = tk.Entry(frame5, width=15)
entry5.insert(0, "6")
entry5.pack(side=tk.LEFT, padx=5)
percent_label5 = tk.Label(frame5, text="период экспирации форварда", width=25)
percent_label5.pack(side=tk.LEFT)

# Параметр 6
frame6 = tk.Frame(root)
frame6.pack(pady=5)
label6 = tk.Label(frame6, text="k", width=12, anchor="w")
label6.pack(side=tk.LEFT, padx=5)
entry6 = tk.Entry(frame6, width=15)
entry6.insert(0, "4")
entry6.pack(side=tk.LEFT, padx=5)
percent_label6 = tk.Label(frame6, text="период экспирации фьючерса", width=25)
percent_label6.pack(side=tk.LEFT)

# Кнопка "Рассчитать"
calc_button = tk.Button(root, text="Рассчитать", font=("Arial", 12), bg="lightblue", width=20)
calc_button.pack(pady=20)

# Параметр 8 (окно вывода)
frame8 = tk.Frame(root)
frame8.pack(pady=5)
label8 = tk.Label(frame8, text="Цена форварда на бескупонную облигацию:", width=52, anchor="w")
label8.pack(side=tk.LEFT, padx=5)
output_entry8 = tk.Entry(frame8, width=7, state="readonly", readonlybackground="white")
output_entry8.pack(side=tk.LEFT, padx=5)
percent_label8 = tk.Label(frame8, text="", width=2)
percent_label8.pack(side=tk.LEFT)

# Параметр 9 (окно вывода)
frame9 = tk.Frame(root)
frame9.pack(pady=5)
label9 = tk.Label(frame9, text="Цена фьючерса на бескупонную облигацию:", width=52, anchor="w")
label9.pack(side=tk.LEFT, padx=5)
output_entry9 = tk.Entry(frame9, width=7, state="readonly", readonlybackground="white")
output_entry9.pack(side=tk.LEFT, padx=5)
percent_label9 = tk.Label(frame9, text="", width=2)
percent_label9.pack(side=tk.LEFT)

# Параметр 10 (окно вывода)
frame10 = tk.Frame(root)
frame10.pack(pady=5)
label10 = tk.Label(frame10, text="Цена опциона американского типа на фьючерс со страйком 70%:", width=52, anchor="w")
label10.pack(side=tk.LEFT, padx=5)
output_entry10 = tk.Entry(frame10, width=7, state="readonly", readonlybackground="white")
output_entry10.pack(side=tk.LEFT, padx=5)
percent_label10 = tk.Label(frame10, text="", width=2)
percent_label10.pack(side=tk.LEFT)

# Параметр 11 (окно вывода)
frame11 = tk.Frame(root)
frame11.pack(pady=5)
label11 = tk.Label(frame11, text="Цена опциона американского типа на фьючерс со страйком 80%:", width=52, anchor="w")
label11.pack(side=tk.LEFT, padx=5)
output_entry11 = tk.Entry(frame11, width=7, state="readonly", readonlybackground="white")
output_entry11.pack(side=tk.LEFT, padx=5)
percent_label11 = tk.Label(frame11, text="", width=2)
percent_label11.pack(side=tk.LEFT)


def calculate():
    """Функция для расчета и вывода результатов"""
    if '.' in entry1.get():
        return  messagebox.showerror("Ошибка", "Значение n должно быть целым!") # Прерываем выполнение, если введено не целое число
    if '.' in entry2.get():
        return  messagebox.showerror("Ошибка", "Значение T должно быть целым!")
    if '.' in entry3.get():
        return  messagebox.showerror("Ошибка", "Значение r0 должно быть целым!")
    if '.' in entry5.get():
        return  messagebox.showerror("Ошибка", "Значение t должно быть целым!")
    if '.' in entry6.get():
        return  messagebox.showerror("Ошибка", "Значение k должно быть целым!")
    # Получаем значения из полей ввода
    n = int(entry1.get())
    T = int(entry2.get())
    r0 = int(entry3.get()) / 100
    sigma = float(entry4.get())
    t = int(entry5.get())
    k = int(entry6.get())
    # Выполняем расчеты
    u = exp(sigma * sqrt(T / n))
    d = 1 / u
    p = (exp(r0 * T / n) - d) / (u - d)
    q = 1 - p

    # Матрица процентных ставок St
    St = [['' for i in range(n + 1)] for j in range(n + 1)]
    St[-1][0] = r0 * 100
    for i in range(1, n + 1):
        St[-i - 1][i] = u * St[-i][i - 1]
        for j in range(i, n + 1):
            St[-i][j] = d * St[-i][j - 1]

    # Матрица ZCB10
    ZCB10 = [['' if i != n else 100 for i in range(n + 1)] for j in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(n - i, n + 1):
            ZCB10[j][i] = (p * ZCB10[j - 1][i + 1] + q * ZCB10[j][i + 1]) / ((100 + St[j][i]) / 100)

    # Матрица ZCBt
    ZCBt = [['' if i != t else 100 for i in range(t + 1)] for j in range(t + 1)]
    for i in range(t - 1, -1, -1):
        for j in range(t - i, t + 1):
            ZCBt[j][i] = (p * ZCBt[j - 1][i + 1] + q * ZCBt[j][i + 1]) / ((100 + St[j + n - t][i]) / 100)

    # Матрица Ft
    Ft = [['' if i != k else ZCB10[j + n - k][i] for i in range(k + 1)] for j in range(k + 1)]
    for i in range(k - 1, -1, -1):
        for j in range(k - i, k + 1):
            Ft[j][i] = (p * Ft[j - 1][i + 1] + q * Ft[j][i + 1])

    # Матрица US70
    US70 = [['' if i != k else max(Ft[j][i] - 70, 0) for i in range(k + 1)] for j in range(k + 1)]
    for i in range(k - 1, -1, -1):
        for j in range(k - i, k + 1):
            US70[j][i] = max((p * US70[j - 1][i + 1] + q * US70[j][i + 1]) / exp(T * r0 / k), max(Ft[j][i] - 70, 0))

    # Матрица US80
    US80 = [['' if i != k else max(Ft[j][i] - 80, 0) for i in range(k + 1)] for j in range(k + 1)]
    for i in range(k - 1, -1, -1):
        for j in range(k - i, k + 1):
            US80[j][i] = max((p * US80[j - 1][i + 1] + q * US80[j][i + 1]) / exp(T * r0 / k), max(Ft[j][i] - 80, 0))

    # Выводим результаты в поля вывода
    output_entry8.config(state="normal")
    output_entry8.delete(0, tk.END)
    output_entry8.insert(0, f"{round(ZCB10[-1][0]/ZCBt[-1][0]*100, 3)}")
    output_entry8.config(state="readonly")

    output_entry9.config(state="normal")
    output_entry9.delete(0, tk.END)
    output_entry9.insert(0, f"{round(Ft[-1][0], 3)}")
    output_entry9.config(state="readonly")

    output_entry10.config(state="normal")
    output_entry10.delete(0, tk.END)
    output_entry10.insert(0, f"{round(US70[-1][0], 3)}")
    output_entry10.config(state="readonly")

    output_entry11.config(state="normal")
    output_entry11.delete(0, tk.END)
    output_entry11.insert(0, f"{round(US80[-1][0], 3)}")
    output_entry11.config(state="readonly")

# Привязываем функцию к кнопке
calc_button.config(command=calculate)

# Запускаем главный цикл приложения
root.mainloop()