import pybullet as p
import pybullet_data
import time
import numpy as np

# --- Conectar à simulação com GUI ---
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.8)

# --- Criar plano e objeto ---
plane_id = p.loadURDF("plane.urdf")
cube_id = p.loadURDF("r2d2.urdf", basePosition=[0,0,10])

# --- Parâmetros ---
dt = 1./240.  # passo de simulação
z0 = 0.5       # altura inicial
g = 9.8       # gravidade
positions_bullet = []
velocities_bullet = []
times = []

t = 0
while True:
    # Atualiza simulação
    p.stepSimulation()
    time.sleep(dt)

    # Pega posição e orientação do objeto
    pos, _ = p.getBasePositionAndOrientation(cube_id)
    z = pos[2]
    
    # Calcula velocidade aproximada (delta z / delta t)
    if len(positions_bullet) == 0:
        vz = 0
    else:
        vz = (z - positions_bullet[-1]) / dt

    # Armazena dados
    positions_bullet.append(z)
    velocities_bullet.append(vz)
    times.append(t)

    # Exibe no console
    print(f"t={t:.2f}s | z={z:.3f}m | vz={vz:.3f}m/s")

    # Condição de parada
    if z <= 0.0:
        break

    t += dt

# --- Desconectar ---
p.disconnect()

# --- Trajetória teórica ---
times_np = np.array(times)
positions_theory = z0 - 0.5 * g * times_np**2
positions_theory = np.clip(positions_theory, 0, None)

# --- Plot para comparação ---
import matplotlib.pyplot as plt

plt.plot(times, positions_bullet, label='PyBullet')
plt.plot(times, positions_theory, '--', label='Teoria')
plt.xlabel('Tempo (s)')
plt.ylabel('Altura (m)')
plt.title('Queda Livre: PyBullet vs Teoria')
plt.legend()
plt.show()

