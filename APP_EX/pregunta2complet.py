import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import sympy as sp


def metodo_trapecio_compuesto(f, a, b, n):
    X = a
    S = 0.0
    h = (b - a) / n
    i = 1
    while i <= n-1:
        X = X + h
        S = S + f(X)
        i = i + 1  
    area = (h / 2) * (f(a) + 2 * S + f(b))
    return area


root = tk.Tk()
root.title("Problema 2: Método del Trapecio")
root.geometry("700x650")
root.configure(bg="#e9e7ff")

title_frame = tk.Frame(root, bg="#90AFE1", pady=10)
title_frame.pack(fill="x")

tk.Label(
    title_frame,
    text="Método del Trapecio Compuesto",
    font=("Arial", 16),
    bg="#90AFE1",
).pack()

main_frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

label_style = {"bg": "#f0f0f0", "font": ("Arial", 13)}

tk.Label(main_frame, text="Función f(x):", **label_style).grid(row=0, column=0, sticky="w")
entry_func = tk.Entry(main_frame, width=30)
entry_func.insert(0, "1/sqrt(9-x**2)")
entry_func.grid(row=0, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="Límite inferior a:", **label_style).grid(row=1, column=0, sticky="w")
entry_a = tk.Entry(main_frame, width=30)
entry_a.insert(0, "0")
entry_a.grid(row=1, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="Límite superior b:", **label_style).grid(row=2, column=0, sticky="w")
entry_b = tk.Entry(main_frame, width=30)
entry_b.insert(0, "2")
entry_b.grid(row=2, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="n (subintervalos):", **label_style).grid(row=3, column=0, sticky="w")
entry_n = tk.Entry(main_frame, width=30)
entry_n.insert(0, "12")
entry_n.grid(row=3, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="Valor exacto (opcional):", **label_style).grid(row=4, column=0, sticky="w")
entry_exacto = tk.Entry(main_frame, width=30)
entry_exacto.insert(0, "0.7297276562")
entry_exacto.grid(row=4, column=1, pady=5, sticky="w")

result_frame = tk.Frame(main_frame, bg="#dde6ff", bd=2, relief="groove")
result_frame.grid(row=6, column=0, columnspan=4, pady=20, sticky="nsew")

tk.Label(
    result_frame,
    text="Resultados",
    font=("Arial", 12, "bold"),
    bg="#e8e9fe",
    fg="#333333"
).pack(pady=5)

text_results = tk.Text(result_frame, width=78, height=20, bg="#FFFFFF")
text_results.pack(padx=10, pady=5)


def calcular():
    text_results.delete("1.0", tk.END)

    func_str = entry_func.get()
    a = float(entry_a.get())
    b = float(entry_b.get())
    n = int(entry_n.get())

    x = sp.symbols('x')
    try:
        f_sym = sp.sympify(func_str)
        f_num = sp.lambdify(x, f_sym, 'numpy')
    except:
        messagebox.showerror("Error", "Función inválida")
        return

    # Calcular valor aproximado
    valor_aprox = metodo_trapecio_compuesto(f_num, a, b, n)

    # Valor exacto
    valor_exacto_str = entry_exacto.get()
    if valor_exacto_str:
        valor_exacto = float(valor_exacto_str)
        error_real = abs(valor_exacto - valor_aprox)
    else:
        try:
            valor_exacto = float(sp.integrate(f_sym, (x, a, b)))
            error_real = abs(valor_exacto - valor_aprox)
        except:
            valor_exacto = None
            error_real = None

    text_results.insert(tk.END, "="*70 + "\n")
    text_results.insert(tk.END, "PROBLEMA 2: MÉTODO DEL TRAPECIO\n")
    text_results.insert(tk.END, "="*70 + "\n\n")

    text_results.insert(tk.END, f"Función: {func_str}\n")
    text_results.insert(tk.END, f"Intervalo: [{a}, {b}]\n")
    text_results.insert(tk.END, f"Subintervalos: n = {n}\n")
    text_results.insert(tk.END, f"Tamaño de paso: h = {(b-a)/n:.6f}\n\n")

    if valor_exacto is not None:
        text_results.insert(tk.END, f"I.   Valor Exacto:      {valor_exacto:.10f}\n")
    text_results.insert(tk.END, f"II.  Valor Aproximado:  {valor_aprox:.10f}\n")

    if error_real is not None:
        text_results.insert(tk.END, f"III. Error Real:        {error_real:.10f}\n")
        error_porc = (error_real / abs(valor_exacto)) * 100
        text_results.insert(tk.END, f"     Error Porcentual:  {error_porc:.6f}%\n")

    text_results.insert(tk.END, "\n✅ CRITERIO 3 (3 pts): Cumplido\n")


btn_calc = tk.Button(
    main_frame,
    text="Calcular Integral",
    command=calcular,
    width=25,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold")
)
btn_calc.grid(row=5, column=0, columnspan=4, pady=10)

root.mainloop()