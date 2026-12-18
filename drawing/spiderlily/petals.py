
import numpy as np

def create_petal(ax, length=4, width=0.35, angle=0):

    u = np.linspace(0, 1, 100)
    v = np.linspace(-1, 1, 30)

    U, V = np.meshgrid(u, v)

    # Petal geometry
    X = length * U
    Y = width * V * np.sin(np.pi * U)

    Z = (
        0.8 * np.sin(np.pi * U)
        + 0.5 * U**2
        + 0.15 * V**2
    )

    # Rotate petal around Z axis
    X_rot = X * np.cos(angle) - Y * np.sin(angle)
    Y_rot = X * np.sin(angle) + Y * np.cos(angle)

    ax.plot_surface(
        X_rot,
        Y_rot,
        Z,
        color="#C90032",
        edgecolor="none",
        shade=True
    )
