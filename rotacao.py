import pyvista as pv
import numpy as np


def Transforma(malha, M):
    new_points = malha.points @ M.T
    new_malha = malha.copy()
    new_malha.points = new_points
    return new_malha


# --- Definição de um triângulo irregular no plano XY ---
vertices = np.array([
    [0, 0, 0],   # v0
    [2, 0, 0],   # v1
    [1, 1.5, 0], # v2
])

faces = np.hstack([
    [3, 0, 1, 2],  # triângulo
])

triangle = pv.PolyData(vertices, faces)

# --- Matrizes de transformação (2D embutido em 3D) ---
S = np.array([[2, 0, 0],   # escala x2 em X
              [0, 0.5, 0], # escala 0.5 em Y
              [0, 0, 1]])  # mantém Z

theta = np.radians(45)
R = np.array([[np.cos(theta), -np.sin(theta), 0],  # rotação em torno do Z
              [np.sin(theta),  np.cos(theta), 0],
              [0,              0,             1]])

H = np.array([[1, 0.5, 0],   # cisalhamento
              [0,   1, 0],
              [0,   0, 1]])

# --- Aplicando transformações ---
tri_scaled   = Transforma(triangle, S)
tri_rotated  = Transforma(triangle, R)
tri_sheared  = Transforma(triangle, H)

# --- Plotando ---
plotter = pv.Plotter(shape=(2,2))

plotter.subplot(0,0)
plotter.add_text("Original", font_size=12)
plotter.add_mesh(triangle, color="lightblue", show_edges=True)

plotter.subplot(0,1)
plotter.add_text("Escalado", font_size=12)
plotter.add_mesh(tri_scaled, color="lightgreen", show_edges=True)

plotter.subplot(1,0)
plotter.add_text("Rotacionado", font_size=12)
plotter.add_mesh(tri_rotated, color="orange", show_edges=True)

plotter.subplot(1,1)
plotter.add_text("Cisalhado", font_size=12)
plotter.add_mesh(tri_sheared, color="pink", show_edges=True)

plotter.link_views()
plotter.show()

