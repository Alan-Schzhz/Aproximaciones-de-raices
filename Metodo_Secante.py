import numpy as np
import matplotlib.pyplot as plt

def f(x):
    # --- MODIFICA AQUÍ TU FUNCIÓN ---
    return x**3 + 4*x**2 - 10

def secante(x0, x1, tol, max_iter=100):
    print(f"{'Iter':<5} | {'xi':<10} | {'f(xi)':<10} | {'Ea (%)':<10}")
    print("-" * 50)

    for i in range(1, max_iter + 1):
        f_x0 = f(x0)
        f_x1 = f(x1)
        
        if abs(f_x1 - f_x0) < 1e-12:
            print("Error: División por cero. f(x1) y f(x0) son iguales.")
            return None
        
        xi_siguiente = x1 - (f_x1 * (x1 - x0)) / (f_x1 - f_x0)
        
        ea = abs((xi_siguiente - x1) / xi_siguiente) * 100 if xi_siguiente != 0 else 0
        
        print(f"{i:<5} | {x1:<10.6f} | {f_x1:<10.6f} | {ea:<10.4f}")

        if ea < tol:
            return xi_siguiente
        
        x0 = x1
        x1 = xi_siguiente
            
    return x1

# --- PARÁMETROS DE ENTRADA ---
# La secante requiere DOS puntos iniciales
x_0 = 0.0          # Primer punto inicial
x_1 = 1.0          # Segundo punto inicial
tolerancia = 0.0001 #Elije la tolerancia

raiz = secante(x_0, x_1, tolerancia)

if raiz is not None:
    print("-" * 50)
    print(f"La raíz aproximada por la Secante es: {raiz:.6f}")

    # Gráfica
    x_graf = np.linspace(raiz - 2, raiz + 2, 100)
    plt.axhline(0, color='black', linewidth=1)
    plt.plot(x_graf, f(x_graf), label='f(x)')
    plt.plot(raiz, f(raiz), 'ro', label=f'Raíz: {raiz:.4f}')
    plt.title("Método de la Secante")
    plt.grid()
    plt.legend()
    plt.show()