import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import sympy as sp

# formula de simpson compuesto

def simpson_compuesto(func, a, b, n):
    if n % 2 != 0:
        return None, "Error: n debe ser par."

    h = (b - a) / n
    x_points = np.linspace(a, b, n + 1)
    y_points = func(x_points)

    sum_impar = np.sum(y_points[1:n:2])
    sum_par = np.sum(y_points[2:n:2])

    approx = (h / 3) * (y_points[0] + 4 * sum_impar + 2 * sum_par + y_points[n])
    return approx, (x_points, y_points)

# estilo de Gui
root = tk.Tk()
root.title("Método de Simpson 1/3 - GUI Simple")
root.geometry("650x650")
root.configure(bg="#e9e7ff") 
title_frame = tk.Frame(root, bg="#90AFE1", pady=10)
title_frame.pack(fill="x")

# este es el encabesado
tk.Label(
    title_frame,
    text="Método de Simpson 1/3",
    font=("Arial", 16),
    bg="#90AFE1",
).pack()

main_frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# todas las entradas 

label_style = {"bg": "#f0f0f0", "font": ("Arial", 13)}

tk.Label(main_frame, text="Función f(x):", **label_style).grid(row=0, column=0, sticky="w")
entry_func = tk.Entry(main_frame, width=20)
entry_func.insert(0, "7*sqrt(x)")
entry_func.grid(row=0, column=1, pady=5,sticky="w")


tk.Label(main_frame, text="Límite inferior a:", **label_style).grid(row=1, column=0, sticky="w")
entry_a = tk.Entry(main_frame, width=20)
entry_a.insert(0, "1")
entry_a.grid(row=1, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="Límite superior b:", **label_style).grid(row=2, column=0, sticky="w")
entry_b = tk.Entry(main_frame, width=20)
entry_b.insert(0, "3")
entry_b.grid(row=2, column=1, pady=5, sticky="w")

tk.Label(main_frame, text="n (par):", **label_style).grid(row=3, column=0, sticky="w")
entry_n = tk.Entry(main_frame, width=20)
entry_n.insert(0, "8")
entry_n.grid(row=3, column=1, pady=5, sticky="w")

# área de resultados
result_frame = tk.Frame(main_frame, bg="#dde6ff", bd=2, relief="groove")
result_frame.grid(row=5, column=0, columnspan=4, pady=20, sticky="nsew")

tk.Label(
    result_frame,
    text="Resultados",
    font=("Arial", 12, "bold"),
    bg="#e8e9fe",
    fg="#333333"
).pack(pady=5)

text_results = tk.Text(result_frame, width=73, height=20, bg="#FFFFFF")
text_results.pack(padx=10, pady=5)


#funcion de alculo
def calcular():
    text_results.delete("1.0", tk.END)
    func_str = entry_func.get()
    a = float(entry_a.get())
    b = float(entry_b.get())
    n = int(entry_n.get())

    # Función simbólica → numérica
    x = sp.symbols('x')
    try:
        f_sym = sp.sympify(func_str)
        f_num = sp.lambdify(x, f_sym, 'numpy')
    except:
        messagebox.showerror("Error", "La función ingresada no es válida.")
        return

    # Valor exacto
    try:
        exact = float(sp.integrate(f_sym, (x, a, b)))
    except:
        exact = None

    # Simpson
    approx, data = simpson_compuesto(f_num, a, b, n)
    if approx is None:
        text_results.insert(tk.END, "Error: n debe ser par.\n")
        return

    x_points, y_points = data

    # muestra todos los resultados en la pantala

    text_results.insert(tk.END, "== RESULTADOS DEL MÉTODO DE SIMPSON ==\n\n")

    if exact is not None:
        text_results.insert(tk.END, f"Valor exacto:       {exact:.10f}\n")
        text_results.insert(tk.END, f"Valor aproximado:   {approx:.10f}\n")
        text_results.insert(tk.END, f"Error real:         {abs(exact - approx):.10f}\n\n")
    else:
        text_results.insert(tk.END, f"Valor aproximado: {approx:.10f}\n")
        text_results.insert(tk.END, "No se pudo integrar simbólicamente.\n\n")

    # Puntos
    text_results.insert(tk.END, "== PUNTOS USADOS ==\n")
    for i in range(len(x_points)):
        text_results.insert(tk.END, f"x={x_points[i]:.4f}\tf(x)={y_points[i]:.4f}\n")


# boton de calcular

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
