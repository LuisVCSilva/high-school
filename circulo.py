import matplotlib.pyplot as plt
import numpy as np

# --- Parâmetros do círculo ---
raio = 1.0
centro = (0, 0)

# --- Gerando pontos do círculo ---
theta = np.linspace(0, 2*np.pi, 100)
x = centro[0] + raio * np.cos(theta)
y = centro[1] + raio * np.sin(theta)

# --- Plotando ---
plt.figure(figsize=(5,5))
plt.plot(x, y, 'b-', label='Círculo')
plt.gca().set_aspect('equal')  # mantém proporção correta
plt.grid(True)
plt.legend()
plt.title("Círculo no Matplotlib")
plt.show()
