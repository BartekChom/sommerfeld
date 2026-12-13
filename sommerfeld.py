# klasyczne orbity elektronu (jak w modelu Sommerfelda, ale z momentem pędu wg modelu Schroedingera), w aktualnej wersji dla atomu neonu (powiedzmy, że Z=10 jest zaabsorbowane w jednostki)
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import random

def calkowita(n, blady, co):
   blad=False
   try:
      n1=int(n)
   except:
      blad=True
   if blad or not n==n1:
      return 0, blady+f'{co}="{n}" nie całkowite\n'
   return n1, blady

def orbital_s(n, nr):
   blady=''
   n, blady = calkowita(n, blady, 'n')
   if blady != '':
      raise TypeError(blady)
   if n<=0:
      raise ValueError('n<=0')
   #E=-1/(2*n^2)
   #V=-1/r
   r = 2*n**2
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

def orbital(n, l, m, nr):
   blady=''
   n, blady = calkowita(n, blady, 'n')
   l, blady = calkowita(l, blady, 'l')
   m, blady = calkowita(m, blady, 'm')
   if blady != '':
      raise TypeError(blady)

   if n<=0:
      raise ValueError('n<=0')
   if l<0:
      raise ValueError('l<0')
   if l>=n:
      raise ValueError('l>=n')
   if m<-l:
      raise ValueError('m<-l')
   if m>l:
      raise ValueError('m>l')

   if l==0:
      return orbital_s(n, nr)

   L2=l*(l+1)
   #L=np.sqrt(L2)
   #Lz=m
   Lxy2=L2-m**2
   Lxy=np.sqrt(Lxy2)
   phi = random.uniform(-np.pi, np.pi)
   Lx=Lxy*np.cos(phi)
   Ly=Lxy*np.sin(phi)

   # v_p=r*theta'
   # v_r=r'

   # r*v_p=L
   # r*r*theta'=L
   # theta'=L/r^2
   # dtheta=L*dt/r^2
   # dt=dtheta*r^2/L

   # v^2/2-1/r=-1/(2*n^2)
   # v_p^2/2+v_r^2/2-1/r=-1/(2*n^2)
   # r'^2/2+r^2*theta'^2/2-1/r=-1/(2*n^2)
   # r'^2/2+r^2*(L/r^2)^2/2-1/r=-1/(2*n^2)
   # r'^2/2+L^2/(2*r^2)-1/r=-1/(2*n^2)
   # (dr/dt)^2/2+L^2/(2*r^2)-1/r=-1/(2*n^2)
   # (dr/(dtheta*r^2/L))^2/2+L^2/(2*r^2)-1/r=-1/(2*n^2)
   # (dr/(dtheta*r^2/L))^2+L^2/r^2-2/r=-1/n^2
   # (dr*L/(dtheta*r^2))^2=2/r-1/n^2-L^2/r^2
   # (dr/dtheta)^2=2*r^3/L^2-r^4/(n^2*L^2)-r^2
   # dr/dtheta=sqrt(2*r^3/L^2-r^4/(n^2*L^2)-r^2)

   # perycentrum i apocentrum
   # 2*r^3/L^2-r^4/(n^2*L^2)-r^2=0
   # -r^2/n^2+2*r-L^2=0
   # Delta=2^2-4*(-1/n^2)*(-L^2)=4-4*L^2/n^2
   # r=(-2±sqrt(4-4*L^2/n^2))/(2*-1/n^2)=[±↔∓]=(1±sqrt(1-L^2/n^2))*n^2=(n^2±n*sqrt(n^2-L^2))

   # zmiana = n*sqrt(n^2-L^2)
   # r_sr = n^2

   # mimośród
   # e = (r_max-r_min)/(r_max+r_min) = 2*zmiana/(2*r_sr) = zmiana/r_st = n*sqrt(n^2-L^2)/n^2 = sqrt(n^2-L^2)/n
   # półoś wielka
   # a = r_sr = n^2
   # semilatus rectum
   # p = a * (1 - e^2) = n^2*(1-(sqrt(n^2-L^2)/n)^2) = n^2*(1-(n^2-L^2)/n^2) = n^2-(n^2-L^2) = L^2
   e = np.sqrt(n**2-L2)/n
   #a = n**2
   #p = L2

   # promień
   theta = np.linspace(-np.pi, np.pi, pktow)
   theta0 = random.uniform(-np.pi, np.pi)
   r = L2 / (1 + e * np.cos(theta + theta0))

   prax = r * np.cos(theta)
   pray = r * np.sin(theta)

   # normalizacja momentu pędu
   L_unit = np.array([Lx, Ly, m])
   L_unit /= np.linalg.norm(L_unit)

   # wektor pomocniczy wzdłóż kierunku z najniższą współrzędną
   if np.abs(L_unit[0]) <= np.abs(L_unit[1]) and np.abs(L_unit[0]) <= np.abs(L_unit[2]):
       helper = np.array([1.0, 0.0, 0.0])
   elif np.abs(L_unit[1]) <= np.abs(L_unit[0]) and np.abs(L_unit[1]) <= np.abs(L_unit[2]):
       helper = np.array([0.0, 1.0, 0.0])
   else:
       helper = np.array([0.0, 0.0, 1.0])

   # pierwszy wersor prostopadły
   u = np.cross(L_unit, helper)
   u /= np.linalg.norm(u)

   # drugi wersor prostopadły
   v = np.cross(L_unit, u)
   v /= np.linalg.norm(v)

   # rozkładanie wersorów
   ux, uy, uz = u
   vx, vy, vz = v

   # ostateczne współrzędne
   x = ux*prax+vx*pray
   y = uy*prax+vy*pray
   z = uz*prax+vz*pray

   # etykieta
   if l<len(litery):
      litera=litery[l]
   else:
      litera=f'({l})' # zamiast litery np. "(13)"

   # rysowanie
   ax.plot(x, y, z, label=f'{n}{litera} (m={m})^{nr}')

# stałe globalne
pktow = 1000
litery = ['s', 'p', 'd', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o']

# przygotowania

mpl.rcParams['legend.fontsize'] = 10

fig = plt.figure()
ax = fig.add_subplot(projection='3d')

# rysowanie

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

orbital(2, 1, -1, 1)
orbital(2, 1, -1, 2)
orbital(2, 1, 0, 1)
orbital(2, 1, 0, 2)
orbital(2, 1, 1, 1)
orbital(2, 1, 1, 2)

# końcówka

ax.legend()

plt.show()
