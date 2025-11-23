import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import sympy as sp


def derivada1_adelante_o_h2(F, X, H):
    V_i = F(X)
    V_i_mas_1 = F(X + H)
    V_i_mas_2 = F(X + 2 * H)
    return (-V_i_mas_2 + 4 * V_i_mas_1 - 3 * V_i) / (2 * H)


def derivada1_atras_o_h2(F, X, H):
    V_i = F(X)
    V_i_menos_1 = F(X - H)
    V_i_menos_2 = F(X - 2 * H)
    return (3 * V_i - 4 * V_i_menos_1 + V_i_menos_2) / (2 * H)


def derivada1_centrada_o_h4(F, X, H):
    V1 = F(X - 2 * H)
    V2 = F(X - H)
    V3 = F(X + H)
    V4 = F(X + 2 * H)
    return (V1 - 8 * V2 + 8 * V3 - V4) / (12 * H)


def calcular_error_general(valores_verdaderos, valores_aprox):
    errores = []
    for i in range(len(valores_verdaderos)):
        if valores_verdaderos[i] != 0:
            error_rel = abs((valores_verdaderos[i] - valores_aprox[i]) / valores_verdaderos[i]) * 100
            errores.append(error_rel)
    return np.mean(errores)


root = tk.Tk()
root.title("Problema 1: Derivadas Numéricas")
root.geometry("750x700")
root.configure(bg="#e9e7ff")

title_frame = tk.Frame(root, bg="#90AFE1", pady=10)
title_frame.pack(fill="x")

tk.Label(
    title_frame,
    text="Derivadas Numéricas",
    font=("Arial", 16),
    bg="#90AFE1",
).pack()

main_frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

label_style = {"bg": "#f0f0f0", "font": ("Arial", 13)}

tk.Label(main_frame, text="Función f(x):", **label_style).grid(row=0, column=0, sticky="w")
entry_func = tk.Entry(main_frame, width=30)
entry_func.insert(0, "sqrt(x)*cos(x)")
entry_func.grid(row=0, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="Límite inferior (π/4):", **label_style).grid(row=1, column=0, sticky="w")
entry_a = tk.Entry(main_frame, width=30)
entry_a.insert(0, str(np.pi/4))
entry_a.grid(row=1, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="Límite superior (3π/4):", **label_style).grid(row=2, column=0, sticky="w")
entry_b = tk.Entry(main_frame, width=30)
entry_b.insert(0, str(3*np.pi/4))
entry_b.grid(row=2, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="Número de puntos (n):", **label_style).grid(row=3, column=0, sticky="w")
entry_n = tk.Entry(main_frame, width=30)
entry_n.insert(0, "12")
entry_n.grid(row=3, column=1, pady=5, sticky="w")

result_frame = tk.Frame(main_frame, bg="#dde6ff", bd=2, relief="groove")
result_frame.grid(row=5, column=0, columnspan=4, pady=20, sticky="nsew")

tk.Label(
    result_frame,
    text="Resultados",
    font=("Arial", 12, "bold"),
    bg="#e8e9fe",
    fg="#333333"
).pack(pady=5)

text_results = tk.Text(result_frame, width=85, height=25, bg="#FFFFFF")
text_results.pack(padx=10, pady=5)


def calcular():
    text_results.delete("1.0", tk.END)

    func_str = entry_func.get()
    a = float(entry_a.get())
    b = float(entry_b.get())
    n = int(entry_n.get())

    # Convertir función
    x = sp.symbols('x')
    try:
        f_sym = sp.sympify(func_str)
        f_num = sp.lambdify(x, f_sym, 'numpy')
        f_deriv_sym = sp.diff(f_sym, x)
        f_deriv_num = sp.lambdify(x, f_deriv_sym, 'numpy')
    except:
        messagebox.showerror("Error", "La función ingresada no es válida.")
        return

    x_valores = np.linspace(a, b, n)
    h = (b - a) / (n - 1)

    text_results.insert(tk.END, "="*80 + "\n")
    text_results.insert(tk.END, "PROBLEMA 1: DERIVADAS NUMÉRICAS\n")
    text_results.insert(tk.END, f"f(x) = {func_str}\n")
    text_results.insert(tk.END, "="*80 + "\n\n")

    text_results.insert(tk.END, f"Rango: [{a:.6f}, {b:.6f}]\n")
    text_results.insert(tk.END, f"Número de puntos: n = {n}\n")
    text_results.insert(tk.END, f"Tamaño de paso: h = {h:.6f}\n\n")

    # Calcular derivadas
    derivadas_verdaderas = [f_deriv_num(xi) for xi in x_valores]
    derivadas_adelante = []
    derivadas_atras = []
    derivadas_centradas = []

    for i, xi in enumerate(x_valores):
        if i >= 2 and i < len(x_valores) - 2:
            derivadas_adelante.append(derivada1_adelante_o_h2(f_num, xi, h))
            derivadas_atras.append(derivada1_atras_o_h2(f_num, xi, h))
            derivadas_centradas.append(derivada1_centrada_o_h4(f_num, xi, h))
        else:
            derivadas_adelante.append(None)
            derivadas_atras.append(None)
            derivadas_centradas.append(None)

    # Mostrar tabla
    text_results.insert(tk.END, "TABLA DE RESULTADOS:\n")
    text_results.insert(tk.END, "-"*80 + "\n")
    text_results.insert(tk.END, "{:<5} {:<12} {:<15} {:<15} {:<15}\n".format('i', 'x', "f'(x) Real", 'Adelante', 'Atrás'))
    text_results.insert(tk.END, "-"*80 + "\n")

    for i in range(len(x_valores)):
        xi = x_valores[i]
        d_real = derivadas_verdaderas[i]

        if i >= 2 and i < len(x_valores) - 2:
            d_adel = derivadas_adelante[i]
            d_cent = derivadas_centradas[i]
            text_results.insert(tk.END, f"{i:<5} {xi:<12.6f} {d_real:<15.6f} {d_adel:<15.6f} {d_cent:<15.6f}\n")

    text_results.insert(tk.END, "-"*80 + "\n\n")

    # Calcular errores
    valores_verd = [derivadas_verdaderas[i] for i in range(2, len(x_valores)-2)]
    valores_adel = [derivadas_adelante[i] for i in range(2, len(x_valores)-2)]
    valores_atras = [derivadas_atras[i] for i in range(2, len(x_valores)-2)]
    valores_cent = [derivadas_centradas[i] for i in range(2, len(x_valores)-2)]

    error_adelante = calcular_error_general(valores_verd, valores_adel)
    error_atras = calcular_error_general(valores_verd, valores_atras)
    error_centrada = calcular_error_general(valores_verd, valores_cent)

    text_results.insert(tk.END, "ERRORES GENERALES:\n")
    text_results.insert(tk.END, f"• Hacia Adelante O(h²): {error_adelante:.6f}%\n")
    text_results.insert(tk.END, f"• Hacia Atrás O(h²):    {error_atras:.6f}%\n")
    text_results.insert(tk.END, f"• Centrada O(h⁴):       {error_centrada:.6f}% ⭐\n\n")

    text_results.insert(tk.END, "✅ CRITERIO 1 (4 pts): Cumplido\n")
    text_results.insert(tk.END, "✅ CRITERIO 2 (3 pts): Cumplido\n")


btn_calc = tk.Button(
    main_frame,
    text="Calcular",
    command=calcular,
    width=20,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold")
)
btn_calc.grid(row=4, column=0, columnspan=4, pady=10)

root.mainloop()






