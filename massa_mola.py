import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- Parâmetros ---
m = 1.0       # massa (kg)
k = 10.0      # constante da mola (N/m)
x0 = 1.0      # posição inicial (m)
v0 = 0.0      # velocidade inicial (m/s)
dt = 0.01
t_max = 10.0

# --- Funções RK4 ---
def f(t, y):
    x, v = y
    dx = v
    dv = - (k/m) * x
    return np.array([dx, dv])

def rk4_step(f, t, y, dt):
    k1 = f(t, y)
    k2 = f(t + dt/2, y + dt/2 * k1)
    k3 = f(t + dt/2, y + dt/2 * k2)
    k4 = f(t + dt, y + dt * k3)
    return y + dt/6 * (k1 + 2*k2 + 2*k3 + k4)

# --- Inicialização ---
y = np.array([x0, v0])
x_list = []
v_list = []

# --- Configurando figura para animação ---
fig, ax = plt.subplots(figsize=(6,4))
ax.set_xlim(-1.5*x0, 1.5*x0)
ax.set_ylim(-0.5, 0.5)
line, = ax.plot([], [], 'o-', lw=4, color='red')
spring_line, = ax.plot([], [], '-', lw=2, color='blue')
time_text = ax.text(0.02, 0.9, '', transform=ax.transAxes)

# --- Função de atualização ---
def animate(frame):
    global y
    t = frame * dt
    y = rk4_step(f, t, y, dt)
    x = y[0]

    # Posição da massa
    mass_pos = [x, 0]
    line.set_data([x], [0])

    # Linha representando mola (do ponto fixo x=0 até a massa)
    spring_line.set_data([0, x], [0, 0])

    time_text.set_text(f't = {t:.2f} s')
    return line, spring_line, time_text

# --- Criar animação ---
frames = int(t_max/dt)
ani = FuncAnimation(fig, animate, frames=frames, interval=dt*1000, blit=True)
plt.title("Sistema Massa-Mola Simulado com RK4")
plt.show()
