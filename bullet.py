import pybullet as p
import pybullet_data
import time

# Conecta à simulação (GUI ou DIRECT)
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

# Adiciona plano e cubo
plane_id = p.loadURDF("plane.urdf")
cube_id = p.loadURDF("r2d2.urdf", basePosition=[0,0,1])

# Configura gravidade
p.setGravity(0, 0, -9.8)

# Loop de simulação
while True:
    p.stepSimulation()
    time.sleep(1./240.)
