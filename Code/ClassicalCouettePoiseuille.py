import numpy as np
import matplotlib.pyplot as plt

def u_profile(y, P, rho, V, U, h, nu):
    R = V * h / nu
    return (P / (rho * V)) * y + U * (1 - (P * h) / (rho * U * V)) * (1 - np.exp(V * y / nu)) / (1 - np.exp(R))

P = 1.0
rho = 1.0
V = 0.5
U = -1.0
h = 1.0
nu = 0.1
L = 5.0

ny, nx = 300, 500
y = np.linspace(0, h, ny)
x = np.linspace(0, L, nx)

Y, X = np.meshgrid(y, x, indexing='ij')
U_field = u_profile(Y, P, rho, V, U, h, nu)

plt.figure(figsize=(9, 3.5))
plt.pcolormesh(X, Y, U_field, shading='auto')
plt.colorbar(label='u(y)')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Kanal i brzina u x smjeru (Couette-Poiseuille)')
plt.tight_layout()
plt.show()