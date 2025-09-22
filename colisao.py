ball = p.loadURDF("sphere_small.urdf", [0,0,2])
plane = p.loadURDF("plane.urdf")

for i in range(500):
    p.stepSimulation()
    pos, _ = p.getBasePositionAndOrientation(ball)
    vel, _ = p.getBaseVelocity(ball)
    KE = 0.5 * mass * vel[2]**2
    PE = mass * 9.8 * pos[2]
    print(f"h={pos[2]:.2f} | KE={KE:.2f} | PE={PE:.2f} | E_total={KE+PE:.2f}")
    time.sleep(1./240.)
