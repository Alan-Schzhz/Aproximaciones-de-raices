import numpy as np
import matplotlib.pyplot as plt

def f(x):
    # --- EDITA AQUÍ TU FUNCIÓN ---
    return x**3 + 4*x**2 - 10

def biseccion(a, b, tol, max_iter=100):
    if f(a) * f(b) >= 0:
        print("Error: La función no cambia de signo en el intervalo dado.")
        return None

    print(f"{'Iter':<5} | {'a':<10} | {'b':<10} | {'pm (Raíz)':<10} | {'f(pm)':<10}")
    print("-" * 60)

    for i in range(1, max_iter + 1):
        pm = (a + b) / 2 # Punto medio
        f_pm = f(pm)
        
        print(f"{i:<5} | {a:<10.6f} | {b:<10.6f} | {pm:<10.6f} | {f_pm:<10.6f}")

        if abs(f_pm) < tol or (b - a) / 2 < tol:
            return pm

        if f(a) * f_pm < 0:
            b = pm
        else:
            a = pm
            
    print("Se alcanzó el máximo de iteraciones.")
    return pm

# --- PARÁMETROS DE ENTRADA ---
a_val = 1      # Límite inferior
b_val = 2      # Límite superior
tolerancia = 0.0001

raiz = biseccion(a_val, b_val, tolerancia)

if raiz is not None:
    print("-" * 60)
    print(f"La raíz aproximada es: {raiz:.6f}")

    # --- GRÁFICA PARA SPYDER ---
    x = np.linspace(a_val - 1, b_val + 1, 100)
    plt.axhline(0, color='black', linewidth=1) # Eje X
    plt.plot(x, f(x), label='f(x)')
    plt.plot(raiz, f(raiz), 'ro', label=f'Raíz: {raiz:.4f}')
    plt.title("Método de Bisección")
    plt.legend()
    plt.grid()
    plt.show()