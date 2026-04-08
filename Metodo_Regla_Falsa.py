import numpy as np
import matplotlib.pyplot as plt

def f(x):
    # --- MODIFICA AQUÍ TU FUNCIÓN ---
    # Ejemplo inciso c: -0.4x^2 + 2.3x + 2.2
    return -0.4*x**2 + 2.3*x + 2.2

def regla_falsa(a, b, tol, max_iter=100):
    if f(a) * f(b) >= 0:
        print("Error: La función no cambia de signo en el intervalo.")
        return None

    print(f"{'Iter':<5} | {'a':<10} | {'b':<10} | {'xr':<10} | {'Ea (%)':<10}")
    print("-" * 60)

    xr_anterior = 0
    
    for i in range(1, max_iter + 1):
        fa = f(a)
        fb = f(b)
        xr = b - (fb * (a - b)) / (fa - fb)
        
    
        ea = 0
        if i > 1:
            ea = abs((xr - xr_anterior) / xr) * 100
        
        print(f"{i:<5} | {a:<10.4f} | {b:<10.4f} | {xr:<10.4f} | {ea:<10.2f}")

        if i > 1 and ea < tol:
            return xr

        if fa * f(xr) < 0:
            b = xr
        else:
            a = xr
            
        xr_anterior = xr
            
    return xr

# --- PARÁMETROS DE ENTRADA  ---
a_val = 5        # Límite inferior
b_val = 8        # Límite superior
tolerancia = 3   # pon tu tolerancia

raiz = regla_falsa(a_val, b_val, tolerancia)

if raiz is not None:
    print("-" * 60)
    print(f"La raíz aproximada por Regla Falsa es: {raiz:.6f}")

    # Gráfica
    x = np.linspace(a_val - 1, b_val + 1, 100)
    plt.axhline(0, color='black', linewidth=1)
    plt.plot(x, f(x), label='f(x)')
    plt.plot(raiz, f(raiz), 'ro', label=f'Raíz: {raiz:.4f}')
    plt.title("Método de Regla Falsa")
    plt.grid()
    plt.legend()
    plt.show()