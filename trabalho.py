cube_id = p.loadURDF("cube_small.urdf", [0,0,0.5])
force = 10.0  # N
displacement = 0.0
last_pos, _ = p.getBasePositionAndOrientation(cube_id)

for i in range(300):
    p.applyExternalForce(cube_id, -1, [force,0,0], [0,0,0], p.WORLD_FRAME)
    p.stepSimulation()
    pos, _ = p.getBasePositionAndOrientation(cube_id)
    dx = pos[0] - last_pos[0]
    displacement += dx
    W = force * displacement
    last_pos = pos
    print(f"x={pos[0]:.2f} m | Trabalho W={W:.2f} J")
    time.sleep(1./240.)
