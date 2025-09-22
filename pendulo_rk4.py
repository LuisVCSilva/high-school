import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- Parâmetros do pêndulo ---
L = 1.0       # comprimento do pêndulo (m)
g = 9.8       # gravidade (m/s^2)
theta0 = np.pi / 4  # ângulo inicial (rad)
omega0 = 0.0        # velocidade angular inicial (rad/s)
dt = 0.01
t_max = 10.0

# --- Funções RK4 ---
def f(t, y):
    theta, omega = y
    dtheta = omega
    domega = - (g / L) * np.sin(theta)
    return np.array([dtheta, domega])

def rk4_step(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt/2, y + dt/2 * k1)
    k3 = f(t + dt/2, y + dt/2 * k2)
    k4 = f(t + dt, y + dt * k3)
    return y + dt/6 * (k1 + 2*k2 + 2*k3 + k4)

# --- Inicialização ---
y = np.array([theta0, omega0])
theta_list = []
omega_list = []

# --- Configurando figura para animação ---
fig, ax = plt.subplots(figsize=(5,5))
ax.set_xlim(-L-0.2, L+0.2)
ax.set_ylim(-L-0.2, L+0.2)
ax.set_aspect('equal')
line, = ax.plot([], [], 'o-', lw=2)
time_text = ax.text(0.02, 0.95, '', transform=ax.transAxes)

# --- Função de atualização da animação ---
def animate(frame):
    global y
    t = frame * dt
    y = rk4_step(f, t, y, dt)
    theta = y[0]
    
    # Coordenadas do pêndulo
    x = L * np.sin(theta)
    z = -L * np.cos(theta)
    
    # Atualiza linha do pêndulo
    line.set_data([0, x], [0, z])
    time_text.set_text(f't = {t:.2f} s')
    return line, time_text

# --- Criar animação ---
frames = int(t_max/dt)
ani = FuncAnimation(fig, animate, frames=frames, interval=dt*1000, blit=True)
plt.title("Pêndulo Simulado com RK4")
plt.show()
