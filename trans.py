import numpy as np
import matplotlib.pyplot as plt

# --- Funções de transformação 2D ---
def translate(points, tx, ty):
    """Translada os pontos (Nx2)"""
    T = np.array([tx, ty])
    return points + T

def rotate(points, angle_deg):
    """Rotaciona os pontos em torno da origem"""
    angle_rad = np.deg2rad(angle_deg)
    R = np.array([[np.cos(angle_rad), -np.sin(angle_rad)],
                  [np.sin(angle_rad),  np.cos(angle_rad)]])
    return points @ R.T

def scale(points, sx, sy):
    """Escala os pontos em x e y"""
    S = np.array([[sx, 0],
                  [0, sy]])
    return points @ S.T

# --- Criando formas geométricas ---
# Quadrado unitário
square = np.array([[0,0],[1,0],[1,1],[0,1],[0,0]])

# Triângulo
triangle = np.array([[0,0],[1,0],[0.5,1],[0,0]])

# --- Aplicando transformações ---
square_rot = rotate(square, 45)
triangle_scaled = scale(triangle, 2, 0.5)
square_trans = translate(square, 2, 1)

# --- Plotando ---
fig, ax = plt.subplots(figsize=(6,6))

# Original
ax.plot(square[:,0], square[:,1], 'k--', label='Quadrado original')
ax.plot(triangle[:,0], triangle[:,1], 'k--', label='Triângulo original')

# Transformadas
ax.plot(square_rot[:,0], square_rot[:,1], 'r', label='Quadrado rotacionado 45°')
ax.plot(triangle_scaled[:,0], triangle_scaled[:,1], 'b', label='Triângulo escalado 2x0.5')
ax.plot(square_trans[:,0], square_trans[:,1], 'g', label='Quadrado transladado (2,1)')

ax.set_aspect('equal')
ax.grid(True)
ax.legend()
ax.set_title("Transformações 2D: Translação, Rotação e Escala")
plt.show()
import numpy as np
import matplotlib.pyplot as plt

# --- Funções de transformação 2D ---
def translate(points, tx, ty):
    """Translada os pontos (Nx2)"""
    T = np.array([tx, ty])
    return points + T

def rotate(points, angle_deg):
    """Rotaciona os pontos em torno da origem"""
    angle_rad = np.deg2rad(angle_deg)
    R = np.array([[np.cos(angle_rad), -np.sin(angle_rad)],
                  [np.sin(angle_rad),  np.cos(angle_rad)]])
    return points @ R.T

def scale(points, sx, sy):
    """Escala os pontos em x e y"""
    S = np.array([[sx, 0],
                  [0, sy]])
    return points @ S.T

# --- Criando formas geométricas ---
# Quadrado unitário
square = np.array([[0,0],[1,0],[1,1],[0,1],[0,0]])

# Triângulo
triangle = np.array([[0,0],[1,0],[0.5,1],[0,0]])

# --- Aplicando transformações ---
square_rot = rotate(square, 45)
triangle_scaled = scale(triangle, 2, 0.5)
square_trans = translate(square, 2, 1)

# --- Plotando ---
fig, ax = plt.subplots(figsize=(6,6))

# Original
ax.plot(square[:,0], square[:,1], 'k--', label='Quadrado original')
ax.plot(triangle[:,0], triangle[:,1], 'k--', label='Triângulo original')

# Transformadas
ax.plot(square_rot[:,0], square_rot[:,1], 'r', label='Quadrado rotacionado 45°')
ax.plot(triangle_scaled[:,0], triangle_scaled[:,1], 'b', label='Triângulo escalado 2x0.5')
ax.plot(square_trans[:,0], square_trans[:,1], 'g', label='Quadrado transladado (2,1)')

ax.set_aspect('equal')
ax.grid(True)
ax.legend()
ax.set_title("Transformações 2D: Translação, Rotação e Escala")
plt.show()
