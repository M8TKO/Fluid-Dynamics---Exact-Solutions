import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib import cm
from matplotlib.colors import Normalize
matplotlib.use('TkAgg')
# parameters
P = 1.0
mu = 1.0
h = 1.0
a = -np.sqrt(3)
b = np.sqrt(3)

Lx = 4.0

def u_velocity(y, z):
    return -(P/(4*mu*h))*(y-h)*(y-a*z)*(y-b*z)

# triangle vertices in (y,z)
v1 = np.array([h, -h/np.sqrt(3)])
v2 = np.array([h,  h/np.sqrt(3)])
v3 = np.array([0.0, 0.0])

# sample points inside triangle
ys, zs, us = [], [], []

n = 15
for i in range(n+1):
    for j in range(n+1-i):
        alpha = i/n
        beta = j/n
        gamma = 1-alpha-beta

        p = alpha*v1 + beta*v2 + gamma*v3
        y,z = p

        u = u_velocity(y,z)
        if u > 1e-6:
            ys.append(y)
            zs.append(z)
            us.append(u)

ys = np.array(ys)
zs = np.array(zs)
us = np.array(us)

# arrow placement along channel
x_positions = np.linspace(0.5, Lx-0.5, 6)

X,Y,Z,U,V,W = [],[],[],[],[],[]

for x in x_positions:
    for y,z,u in zip(ys,zs,us):
        X.append(x)
        Y.append(y)
        Z.append(z)

        U.append(0.6*u/np.max(us))
        V.append(0)
        W.append(0)

X = np.array(X)
Y = np.array(Y)
Z = np.array(Z)
U = np.array(U)
V = np.array(V)
W = np.array(W)

# color arrows by velocity magnitude
norm = Normalize(vmin=np.min(us), vmax=np.max(us))
colors = cm.viridis(norm(us))

# repeat colors for each x slice
colors = np.tile(colors,(len(x_positions),1))

# channel faces
front = [[0,v1[0],v1[1]],[0,v2[0],v2[1]],[0,v3[0],v3[1]]]
back  = [[Lx,v1[0],v1[1]],[Lx,v2[0],v2[1]],[Lx,v3[0],v3[1]]]

side1 = [[0,v1[0],v1[1]],[Lx,v1[0],v1[1]],[Lx,v2[0],v2[1]],[0,v2[0],v2[1]]]
side2 = [[0,v2[0],v2[1]],[Lx,v2[0],v2[1]],[Lx,v3[0],v3[1]],[0,v3[0],v3[1]]]
side3 = [[0,v3[0],v3[1]],[Lx,v3[0],v3[1]],[Lx,v1[0],v1[1]],[0,v1[0],v1[1]]]

faces = [front,back,side1,side2,side3]

fig = plt.figure(figsize=(12,8))
ax = fig.add_subplot(111,projection='3d')

poly = Poly3DCollection(faces,alpha=0.15,facecolor='lightgray',edgecolor='black')
ax.add_collection3d(poly)

# plot arrows
for i in range(len(X)):
    ax.quiver(X[i],Y[i],Z[i],U[i],V[i],W[i],color=colors[i])

# axis labels
ax.set_xlabel("x (flow direction)")
ax.set_ylabel("y")
ax.set_zlabel("z")

ax.set_xlim(0,Lx)
ax.set_ylim(-0.1,1.1)
ax.set_zlim(-h/np.sqrt(3)-0.1,h/np.sqrt(3)+0.1)

ax.set_title("3D triangular channel flow with velocity vectors")

ax.view_init(elev=25,azim=-60)

plt.show(block=True)