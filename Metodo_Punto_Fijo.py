import numpy as np
import matplotlib.pyplot as plt

def g(x):
    # --- MODIFICA AQUÍ TU FUNCIÓN DESPEJADA g(x) ---
    return np.sqrt(10 / (x + 4))

def punto_fijo(x0, tol, max_iter=100):
    print(f"{'Iter':<5} | {'xi':<10} | {'g(xi)':<10} | {'Ea (%)':<10}")
    print("-" * 50)

    xi = x0
    for i in range(1, max_iter + 1):
        gi = g(xi)
        
        ea = abs((gi - xi) / gi) * 100 if gi != 0 else 0
        
        print(f"{i:<5} | {xi:<10.6f} | {gi:<10.6f} | {ea:<10.4f}")

        if ea < tol:
            return gi
        
        xi = gi
            
    print("Se alcanzó el máximo de iteraciones.")
    return xi

# --- PARÁMETROS DE ENTRADA ---
x_inicial = 1.5    # Valor inicial (x0)
tolerancia = 0.0001 # Elije tu tolerancia

raiz = punto_fijo(x_inicial, tolerancia)

if raiz is not None:
    print("-" * 50)
    print(f"La raíz aproximada por Punto Fijo es: {raiz:.6f}")

    # Gráfica del método (y = x vs y = g(x))
    x_graf = np.linspace(raiz - 2, raiz + 2, 100)
    plt.plot(x_graf, g(x_graf), label='g(x)')
    plt.plot(x_graf, x_graf, '--', label='y = x', color='gray') # Línea de identidad
    plt.plot(raiz, g(raiz), 'ro', label=f'Intersección: {raiz:.4f}')
    plt.axhline(0, color='black', linewidth=0.5)
    plt.title("Método de Punto Fijo")
    plt.grid()
    plt.legend()
    plt.show()