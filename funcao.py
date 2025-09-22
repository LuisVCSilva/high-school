import pyvista as pv
import numpy as np

# Define grid
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

# Build StructuredGrid
grid = pv.StructuredGrid()
grid.points = np.c_[X.ravel(), Y.ravel(), Z.ravel()]
grid.dimensions = (X.shape[0], X.shape[1], 1)   # note the "1"

# Plot
plotter = pv.Plotter()
plotter.add_mesh(grid, show_edges=False, cmap="viridis")
plotter.show()

