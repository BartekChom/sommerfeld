import matplotlib as mpl
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.pyplot as plt

mpl.rcParams['legend.fontsize'] = 10

fig = plt.figure()
ax = fig.add_subplot(projection='3d')

ax.scatter(0, 0, 0, label='jądro')#, c='red', marker='*', s=1000)

theta = np.linspace(-np.pi, np.pi, 1000)
r = theta*0+1
x = r * np.sin(theta)
y = r * np.cos(theta)
z = theta*0
ax.plot(x, y, z, label='orbita')

ax.legend()

plt.show()
