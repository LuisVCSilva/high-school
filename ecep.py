mass = p.getDynamicsInfo(cube, -1)[0]  # massa do cubo

for i in range(1000):
    p.stepSimulation()
    pos, _ = p.getBasePositionAndOrientation(cube)
    vel, _ = p.getBaseVelocity(cube)
    v = vel[2]  # velocidade vertical
    h = pos[2]

    KE = 0.5 * mass * v**2
    PE = mass * 9.8 * h
    E_total = KE + PE
    print(f"h={h:.2f} m | v={v:.2f} m/s | KE={KE:.2f} J | PE={PE:.2f} J | E={E_total:.2f} J")
    time.sleep(1./240.)
