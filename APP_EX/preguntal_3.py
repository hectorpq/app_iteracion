import numpy as np

def simpson_compuesto(func, a, b, n):

    if n % 2 != 0:
        return
    
    h = (b - a) / n
    x_points = np.linspace(a, b, n + 1)
    y_points = func(x_points)
    
    sum_impar = np.sum(y_points[1:n:2])
    
    sum_par = np.sum(y_points[2:n:2])
    
    integral_aprox = (h / 3) * (y_points[0] + 4 * sum_impar + 
                                 2 * sum_par + y_points[n])
    
    return integral_aprox



def f_ejemplo_1(x):
    return 7 * np.sqrt(x)

a = 1.0
b = 3.0
n = 8

valor_aproximado = simpson_compuesto(f_ejemplo_1, a, b, n)
valor_exacto = 19.5820446393
error_real = abs(valor_exacto - valor_aproximado)

print("EJEMPLO 1: ∫[1,3] 7√x dx")
print(f"Valor Aproximado: {valor_aproximado:.10f}")
print(f"Valor Exacto:     {valor_exacto:.10f}")
print(f"Error Real:       {error_real:.10f}")
print()



def f_ejemplo_2(x):
    return x * np.exp(3 * x)

a2 = 0.0
b2 = 2.0
n2 = 10

valor_aproximado_2 = simpson_compuesto(f_ejemplo_2, a2, b2, n2)
valor_exacto_2 = 224.2382186071
error_real_2 = abs(valor_exacto_2 - valor_aproximado_2)

print("EJEMPLO 2: ∫[0,2] xe^(3x) dx")
print(f"Valor Aproximado: {valor_aproximado_2:.10f}")
print(f"Valor Exacto:     {valor_exacto_2:.10f}")
print(f"Error Real:       {error_real_2:.10f}")
print()



def simpson_compuesto_detallado(func, a, b, n):

    if n % 2 != 0:
        return "Error: n debe ser par."
    
    h = (b - a) / n
    x_points = np.linspace(a, b, n + 1)
    y_points = func(x_points)
    
    print(f"Tamaño de paso h = (b-a)/n = ({b}-{a})/{n} = {h:.6f}")
    print()
    print("Tabla de Puntos:")
    print(f"{'i':<5} {'xi':<12} {'f(xi)':<15} {'Coef':<8} {'Contrib':<15}")
    print("-" * 65)
    
    suma_total = 0
    for i in range(n + 1):
        if i == 0 or i == n:
            coef = 1
        elif i % 2 == 1:
            coef = 4
        else:
            coef = 2
        
        contrib = coef * y_points[i]
        suma_total += contrib
        
        print(f"{i:<5} {x_points[i]:<12.6f} {y_points[i]:<15.6f} "
              f"{coef:<8} {contrib:<15.6f}")
    
    print("-" * 65)
    print()
    
    sum_impar = np.sum(y_points[1:n:2])
    sum_par = np.sum(y_points[2:n:2])
    
    print(f"Suma de puntos impares: {sum_impar:.6f}")
    print(f"Suma de puntos pares:   {sum_par:.6f}")
    print()
    
    integral = (h / 3) * (y_points[0] + 4 * sum_impar + 
                          2 * sum_par + y_points[n])
    
    print(f"Integral ≈ (h/3) × [f(x₀) + 4×Σ(impares) + 2×Σ(pares) + f(xₙ)]")
    print(f"Integral ≈ ({h:.6f}/3) × [{y_points[0]:.4f} + "
          f"4×{sum_impar:.4f} + 2×{sum_par:.4f} + {y_points[n]:.4f}]")
    print(f"Integral ≈ {integral:.10f}")
    
    return integral

resultado = simpson_compuesto_detallado(f_ejemplo_1, 1.0, 3.0, 8)