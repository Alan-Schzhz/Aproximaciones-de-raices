import numpy as np
import matplotlib.pyplot as plt

def f(x):
    # --- MODIFICA AQUÍ TU FUNCIÓN ---
    return x**4 + 3*x**2 - 2

def df(x):
    # --- MODIFICA AQUÍ LA DERIVADA DE TU FUNCIÓN ---
    return 4*x**3 + 6*x

def newton_raphson(x0, tol, max_iter=100):
    print(f"{'Iter':<5} | {'xi':<10} | {'f(xi)':<10} | {'Ea (%)':<10}")
    print("-" * 50)

    xi = x0
    for i in range(1, max_iter + 1):
        f_val = f(xi)
        df_val = df(xi)
        
        if abs(df_val) < 1e-12:
            print("Error: Derivada nula. El método no puede continuar.")
            return None
        
        xi_siguiente = xi - f_val / df_val
        
        ea = abs((xi_siguiente - xi) / xi_siguiente) * 100 if xi_siguiente != 0 else 0
        
        print(f"{i:<5} | {xi:<10.6f} | {f_val:<10.6f} | {ea:<10.4f}")

        if ea < tol:
            return xi_siguiente
        
        xi = xi_siguiente
            
    return xi

# --- PARÁMETROS DE ENTRADA ---
x_inicial = 1.0    # Valor inicial
tolerancia = 0.0001 # Ea = 0.0001

raiz = newton_raphson(x_inicial, tolerancia)

if raiz is not None:
    print("-" * 50)
    print(f"La raíz aproximada por Newton-Raphson es: {raiz:.6f}")

    # Gráfica
    # Definimos el rango de la gráfica cerca de la raíz encontrada
    x_graf = np.linspace(raiz - 2, raiz + 2, 100)
    plt.axhline(0, color='black', linewidth=1)
    plt.plot(x_graf, f(x_graf), label='f(x)')
    plt.plot(raiz, f(raiz), 'ro', label=f'Raíz: {raiz:.4f}')
    plt.title("Método de Newton-Raphson")
    plt.grid()
    plt.legend()
    plt.show()