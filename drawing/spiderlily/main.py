import matplotlib.pyplot as plt
import numpy as np

from petals import create_petal

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection="3d")

# Generate six petals
for i in range(6):

    angle = i * (2 * np.pi / 6)

    create_petal(
        ax,
        length=4,
        width=0.35,
        angle=angle
    )

ax.set_title("Spider Lily - 3D Model", color="white")

ax.set_facecolor("#101014")
fig.patch.set_facecolor("#101014")

ax.set_axis_off()

ax.set_xlim(-4, 4)
ax.set_ylim(-4, 4)
ax.set_zlim(0, 2)

plt.show()