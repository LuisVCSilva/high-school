import pybullet as p
import pybullet_data
import time

# --- Inicialização ---
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0,0,-9.8)

# --- Criando plano e objeto ---
plane = p.loadURDF("plane.urdf")
cube = p.loadURDF("cube_small.urdf", [0,0,1])

# --- Configurando mola (spring joint) ---
cid = p.createConstraint(
    parentBodyUniqueId=-1, parentLinkIndex=-1,
    childBodyUniqueId=cube, childLinkIndex=-1,
    jointType=p.JOINT_POINT2POINT,
    jointAxis=[0,0,0],
    parentFramePosition=[0,0,2],
    childFramePosition=[0,0,0]
)

p.changeConstraint(cid, maxForce=50)  # força máxima da mola
# O PyBullet aplica a força proporcional à deformação automaticamente

# --- Simulação ---
for i in range(1000):
    p.stepSimulation()
    pos, _ = p.getBasePositionAndOrientation(cube)
    print(f"Altura da mola: {pos[2]:.3f}")
    time.sleep(1./240.)
import pybullet as p
import pybullet_data
import time

# --- Inicialização ---
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0,0,-9.8)

# --- Criando plano e objeto ---
plane = p.loadURDF("plane.urdf")
cube = p.loadURDF("cube_small.urdf", [0,0,1])

# --- Configurando mola (spring joint) ---
cid = p.createConstraint(
    parentBodyUniqueId=-1, parentLinkIndex=-1,
    childBodyUniqueId=cube, childLinkIndex=-1,
    jointType=p.JOINT_POINT2POINT,
    jointAxis=[0,0,0],
    parentFramePosition=[0,0,2],
    childFramePosition=[0,0,0]
)

p.changeConstraint(cid, maxForce=50)  # força máxima da mola
# O PyBullet aplica a força proporcional à deformação automaticamente

# --- Simulação ---
for i in range(1000):
    p.stepSimulation()
    pos, _ = p.getBasePositionAndOrientation(cube)
    print(f"Altura da mola: {pos[2]:.3f}")
    time.sleep(1./240.)
