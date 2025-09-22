import numpy as np
import pyvista as pv
import time

# --- Funções RK4 ---
def f(t, y, L=1.0, g=9.8):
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

# --- Parâmetros ---
theta0 = np.pi / 4
omega0 = 0.0
y = np.array([theta0, omega0])
dt = 0.01
t_max = 10.0
L = 1.0

# --- PyVista ---
plotter = pv.Plotter()
plotter.add_axes()
plotter.show(auto_close=False)  # não fecha ao terminar

# Cria esfera inicial do pêndulo
x0 = L * np.sin(theta0)
y0 = 0
z0 = -L * np.cos(theta0)
sphere = pv.Sphere(radius=0.05, center=(x0, y0, z0))
sphere_actor = plotter.add_mesh(sphere, color='red')

# Linha de rastro
trail_points = np.array([[x0, y0, z0]])
trail_line = pv.Spline(trail_points, 10)
trail_actor = plotter.add_mesh(trail_line, color='blue', line_width=2)

t = 0.0
while t <= t_max:
    # Integração RK4
    y = rk4_step(f, t, y, dt)
    t += dt

    # Atualiza posição
    x = L * np.sin(y[0])
    z = -L * np.cos(y[0])
    new_pos = np.array([x, 0, z])

    # Atualiza esfera
    sphere_actor.SetPosition(new_pos - np.array([x0, y0, z0]))  # move relativo
    x0, y0, z0 = new_pos

    # Atualiza rastro
    trail_points = np.vstack([trail_points, new_pos])
    plotter.remove_actor(trail_actor)
    trail_line = pv.Spline(trail_points, 50)
    trail_actor = plotter.add_mesh(trail_line, color='blue', line_width=2)

    plotter.render()
    time.sleep(dt)

