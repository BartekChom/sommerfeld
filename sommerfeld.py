import matplotlib as mpl
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import random

def orbital_s(n, nr):
   #E=-1/n^2
   #V=-1/r
   r = n**2
   t = np.linspace(-1, 1, pktow)
   while True:
      x0 = random.uniform(-1, 1)
      y0 = random.uniform(-1, 1)
      z0 = random.uniform(-1, 1)
      r02 = x0**2+y0**2+z0**2
      if 0!=r02<=1:
         break
   r0 = np.sqrt(r02)
   x0 *= r/r0
   y0 *= r/r0
   z0 *= r/r0
   x = abs(t)*x0
   y = abs(t)*y0
   z = abs(t)*z0
   ax.plot(x, y, z, label=f'{n}s^{nr}')

def orbital_nibyp():
   theta = np.linspace(-np.pi, np.pi, pktow)
   r = 1 + np.sin(theta)/2
   x = r * np.sin(theta)
   y = r * np.cos(theta)
   z = theta*0
   ax.plot(x, y, z, label='nibyorbita')

def orbital_nibyp2():
   theta = np.linspace(-np.pi, np.pi, pktow)
   phi = np.pi/4
   r = 1 + np.sin(theta)/2
   x = r * np.sin(theta)*np.cos(phi)
   y = r * np.cos(theta)
   z = r * np.sin(theta)*np.sin(phi)
   ax.plot(x, y, z, label='nibyorbita2')

pktow = 1000 # stała globalna

mpl.rcParams['legend.fontsize'] = 10

fig = plt.figure()
ax = fig.add_subplot(projection='3d')

ax.scatter(0, 0, 0, label='jądro')#, c='red', marker='*', s=1000)

theta = np.linspace(-np.pi, np.pi, pktow)
r = theta*0+1
x = r * np.sin(theta)
y = r * np.cos(theta)
z = theta*0
ax.plot(x, y, z, label='jeden')

orbital_s(1, 1)
orbital_s(1, 2)
orbital_s(2, 1)
orbital_s(2, 2)

orbital_nibyp()
orbital_nibyp2()

ax.legend()

plt.show()
