import pybullet as p
import pybullet_data
import time

# --- Inicialização ---
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.8)

# --- Plano de referência ---
plane = p.loadURDF("plane.urdf")

# --- DEMO 1: Lei de Hooke (mola) ---
cube_spring = p.loadURDF("cube_small.urdf", [0, 0, 1])

spring_cid = p.createConstraint(
    parentBodyUniqueId=-1, parentLinkIndex=-1,
    childBodyUniqueId=cube_spring, childLinkIndex=-1,
    jointType=p.JOINT_POINT2POINT,
    jointAxis=[0,0,0],
    parentFramePosition=[0,0,2],
    childFramePosition=[0,0,0]
)
p.changeConstraint(spring_cid, maxForce=50)  # mola fraca

# --- DEMO 2: Queda livre e energia ---
cube_fall = p.loadURDF("cube_small.urdf", [2,0,2])
mass_fall = p.getDynamicsInfo(cube_fall, -1)[0]

# --- DEMO 3: Trabalho (força) ---
cube_work = p.loadURDF("cube_small.urdf", [4,0,0.5])
force = 20.0
displacement = 0.0
last_pos_work, _ = p.getBasePositionAndOrientation(cube_work)

# --- DEMO 4: Bola quicando (colisão) ---
ball = p.loadURDF("sphere_small.urdf", [6,0,2])
mass_ball = p.getDynamicsInfo(ball, -1)[0]

# --- Loop de simulação ---
dt = 1./240.
for i in range(2000):
    p.stepSimulation()
    time.sleep(dt)

    # --- Hooke ---
    pos_spring, _ = p.getBasePositionAndOrientation(cube_spring)
    vel_spring, _ = p.getBaseVelocity(cube_spring)
    KE_spring = 0.5 * mass_fall * vel_spring[2]**2
    PE_spring = mass_fall * 9.8 * pos_spring[2]
    print(f"[Mola] z={pos_spring[2]:.2f} | KE={KE_spring:.2f} | PE={PE_spring:.2f} | E_total={KE_spring+PE_spring:.2f}")

    # --- Queda livre ---
    pos_fall, _ = p.getBasePositionAndOrientation(cube_fall)
    vel_fall, _ = p.getBaseVelocity(cube_fall)
    KE_fall = 0.5 * mass_fall * vel_fall[2]**2
    PE_fall = mass_fall * 9.8 * pos_fall[2]
    print(f"[Queda] z={pos_fall[2]:.2f} | KE={KE_fall:.2f} | PE={PE_fall:.2f} | E_total={KE_fall+PE_fall:.2f}")

    # --- Trabalho ---
    pos_work, _ = p.getBasePositionAndOrientation(cube_work)
    dx = pos_work[0] - last_pos_work[0]
    displacement += dx
    W = force * displacement
    last_pos_work = pos_work
    p.applyExternalForce(cube_work, -1, [force,0,0], [0,0,0], p.WORLD_FRAME)
    print(f"[Trabalho] x={pos_work[0]:.2f} | Trabalho W={W:.2f} J")

    # --- Bola quicando ---
    pos_ball, _ = p.getBasePositionAndOrientation(ball)
    vel_ball, _ = p.getBaseVelocity(ball)
    KE_ball = 0.5 * mass_ball * vel_ball[2]**2
    PE_ball = mass_ball * 9.8 * pos_ball[2]
    print(f"[Bola] z={pos_ball[2]:.2f} | KE={KE_ball:.2f} | PE={PE_ball:.2f} | E_total={KE_ball+PE_ball:.2f}")
