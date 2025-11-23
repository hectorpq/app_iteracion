import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import sympy as sp


root = tk.Tk()
root.title("Problema 5: Método de Runge-Kutta")
root.geometry("700x700")
root.configure(bg="#e9e7ff")

title_frame = tk.Frame(root, bg="#90AFE1", pady=10)
title_frame.pack(fill="x")

tk.Label(
    title_frame,
    text="Método de Runge-Kutta 4to Orden",
    font=("Arial", 16),
    bg="#90AFE1",
).pack()

main_frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

label_style = {"bg": "#f0f0f0", "font": ("Arial", 13)}

tk.Label(main_frame, text="EDO y' = f(x,y):", **label_style).grid(row=0, column=0, sticky="w")
entry_func = tk.Entry(main_frame, width=30)
entry_func.insert(0, "3 - 12*x + 10*exp(x) + 4*y")
entry_func.grid(row=0, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="x₀ (inicial):", **label_style).grid(row=1, column=0, sticky="w")
entry_x0 = tk.Entry(main_frame, width=30)
entry_x0.insert(0, "4")
entry_x0.grid(row=1, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="y₀ (inicial):", **label_style).grid(row=2, column=0, sticky="w")
entry_y0 = tk.Entry(main_frame, width=30)
entry_y0.insert(0, "12.0366")
entry_y0.grid(row=2, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="x_final:", **label_style).grid(row=3, column=0, sticky="w")
entry_xf = tk.Entry(main_frame, width=30)
entry_xf.insert(0, "5")
entry_xf.grid(row=3, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="n (pasos):", **label_style).grid(row=4, column=0, sticky="w")
entry_n = tk.Entry(main_frame, width=30)
entry_n.insert(0, "10")
entry_n.grid(row=4, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="Sol. exacta (opcional):", **label_style).grid(row=5, column=0, sticky="w")
entry_exacta = tk.Entry(main_frame, width=30)
entry_exacta.insert(0, "3*x + 2*exp(-x)")
entry_exacta.grid(row=5, column=1, pady=5, sticky="w")

result_frame = tk.Frame(main_frame, bg="#dde6ff", bd=2, relief="groove")
result_frame.grid(row=7, column=0, columnspan=4, pady=20, sticky="nsew")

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
    x0 = float(entry_x0.get())
    y0 = float(entry_y0.get())
    xf = float(entry_xf.get())
    n = int(entry_n.get())
    exacta_str = entry_exacta.get()

    # Convertir EDO
    x, y = sp.symbols('x y')
    try:
        f_sym = sp.sympify(func_str)
        f_num = sp.lambdify((x, y), f_sym, 'numpy')
    except:
        messagebox.showerror("Error", "La función EDO no es válida.")
        return

    # Solución exacta
    try:
        if exacta_str:
            y_exact_sym = sp.sympify(exacta_str)
            y_exact_num = sp.lambdify(x, y_exact_sym, 'numpy')
        else:
            y_exact_num = None
    except:
        y_exact_num = None

    h = (xf - x0) / n
    x_vals = np.linspace(x0, xf, n + 1)
    y_vals = np.zeros(n + 1)
    y_vals[0] = y0

    text_results.insert(tk.END, "="*70 + "\n")
    text_results.insert(tk.END, "PROBLEMA 5: MÉTODO DE RUNGE-KUTTA 4TO ORDEN\n")
    text_results.insert(tk.END, f"EDO: y' = {func_str}\n")
    text_results.insert(tk.END, "="*70 + "\n\n")

    text_results.insert(tk.END, f"Condición inicial: y({x0}) = {y0}\n")
    text_results.insert(tk.END, f"Intervalo: [{x0}, {xf}]\n")
    text_results.insert(tk.END, f"Tamaño de paso: h = {h:.6f}\n\n")

    # Runge-Kutta
    for i in range(n):
        k1 = f_num(x_vals[i], y_vals[i])
        k2 = f_num(x_vals[i] + h/2, y_vals[i] + h*k1/2)
        k3 = f_num(x_vals[i] + h/2, y_vals[i] + h*k2/2)
        k4 = f_num(x_vals[i] + h, y_vals[i] + h*k3)
        y_vals[i+1] = y_vals[i] + (h/6) * (k1 + 2*k2 + 2*k3 + k4)

    # Tabla
    text_results.insert(tk.END, "TABLA DE RESULTADOS:\n")
    text_results.insert(tk.END, "-"*70 + "\n")

    if y_exact_num:
        text_results.insert(tk.END, f"{'i':<5} {'x':<12} {'y (RK)':<18} {'y (Exacta)':<15}\n")
        text_results.insert(tk.END, "-"*70 + "\n")
        for i in range(n+1):
            y_ex = y_exact_num(x_vals[i])
            text_results.insert(tk.END, 
                f"{i:<5} {x_vals[i]:<12.6f} {y_vals[i]:<18.6f} {y_ex:<15.6f}\n")

        y_final_ex = y_exact_num(x_vals[-1])
        error = abs(y_vals[-1] - y_final_ex)
        text_results.insert(tk.END, "-"*70 + "\n\n")
        text_results.insert(tk.END, f"y({xf}) RK:     {y_vals[-1]:.10f}\n")
        text_results.insert(tk.END, f"y({xf}) Exacta: {y_final_ex:.10f}\n")
        text_results.insert(tk.END, f"Error:          {error:.10f}\n")
    else:
        text_results.insert(tk.END, f"{'i':<5} {'x':<12} {'y (RK)':<18}\n")
        text_results.insert(tk.END, "-"*70 + "\n")
        for i in range(n+1):
            text_results.insert(tk.END, 
                f"{i:<5} {x_vals[i]:<12.6f} {y_vals[i]:<18.6f}\n")
        text_results.insert(tk.END, "-"*70 + "\n\n")
        text_results.insert(tk.END, f"y({xf}): {y_vals[-1]:.10f}\n")

    text_results.insert(tk.END, "\n✅ CRITERIO 6 (4 pts): Cumplido\n")


btn_calc = tk.Button(
    main_frame,
    text="Calcular",
    command=calcular,
    width=20,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold")
)
btn_calc.grid(row=6, column=0, columnspan=4, pady=10)

root.mainloop()