import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import sympy as sp

# ------------------------------
#   SIMPSON COMPUESTO
# ------------------------------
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

# ------------------------------
#   GUI COMPLETA
# ------------------------------

root = tk.Tk()
root.title("Método de Simpson 1/3 - Interfaz Completa")
root.geometry("1100x700")

# Frames
left_frame = tk.Frame(root, padx=10, pady=10)
left_frame.pack(side=tk.LEFT, fill=tk.Y)

right_frame = tk.Frame(root, padx=10, pady=10)
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

# ------------------------------
#   ENTRADAS
# ------------------------------
tk.Label(left_frame, text="Función f(x):").pack(anchor="w")
entry_func = tk.Entry(left_frame, width=30)
entry_func.insert(0, "7*sqrt(x)")
entry_func.pack()

tk.Label(left_frame, text="Límite inferior a:").pack(anchor="w")
entry_a = tk.Entry(left_frame, width=10)
entry_a.insert(0, "1")
entry_a.pack()

tk.Label(left_frame, text="Límite superior b:").pack(anchor="w")
entry_b = tk.Entry(left_frame, width=10)
entry_b.insert(0, "3")
entry_b.pack()

tk.Label(left_frame, text="n (par):").pack(anchor="w")
entry_n = tk.Entry(left_frame, width=10)
entry_n.insert(0, "8")
entry_n.pack()

# Área de resultados
tk.Label(left_frame, text="Resultados:", font=("Arial", 12, "bold")).pack(anchor="w", pady=20)
text_results = tk.Text(left_frame, width=40, height=20)
text_results.pack()

# ------------------------------
#   FUNCIÓN PARA CALCULAR
# ------------------------------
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

    # Valor exacto (si se puede integrar simbólicamente)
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

    # Mostrar resultados
    if exact is not None:
        text_results.insert(tk.END, f"Valor exacto: {exact:.10f}\n")
        text_results.insert(tk.END, f"Valor aproximado: {approx:.10f}\n")
        text_results.insert(tk.END, f"Error real: {abs(exact - approx):.10f}\n\n")
    else:
        text_results.insert(tk.END, f"Valor aproximado: {approx:.10f}\n")
        text_results.insert(tk.END, "Valor exacto no disponible simbólicamente.\n\n")

    # Mostrar tabla de puntos
    text_results.insert(tk.END, "Puntos utilizados:\n")
    for i in range(len(x_points)):
        text_results.insert(tk.END, f"x={x_points[i]:.4f}, f(x)={y_points[i]:.4f}\n")

    # Graficar
    plot_graph(f_num, a, b, x_points)

# ------------------------------
#   GRÁFICA
# ------------------------------
def plot_graph(f, a, b, x_points):
    global graph_canvas

    plt.close()  # limpiar backend previo

    fig = plt.Figure(figsize=(6, 5), dpi=100)
    ax = fig.add_subplot(111)

    X = np.linspace(a, b, 400)
    Y = f(X)

    ax.plot(X, Y)
    ax.scatter(x_points, f(x_points))

    ax.set_title("Gráfica de f(x) y nodos de Simpson")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")

    graph_canvas = FigureCanvasTkAgg(fig, master=right_frame)
    graph_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    graph_canvas.draw()

# Botón calcular
btn = tk.Button(left_frame, text="Calcular", command=calcular, width=20, bg="#4CAF50", fg="white")
btn.pack(pady=10)

root.mainloop()
