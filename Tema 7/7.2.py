## Exercici 7.1 ##
'''
P7.2 (EDP parabòlica, mètodes explícit o FTCS, i implícit simple o BTCS)
Considerem l’equació en derivades parcials parabòlica:
∂u/∂t − ∂^2 u/∂x2 = 0, 0 ≤ x ≤ 1, 0 ≤ t ≤ 0.2
amb:
u(0, t) = u(1, t) = 0, t > 0,
u(x, 0) = sin(πx), 0 ≤ x ≤ 1.

(a) Aproxima la solució de l’equació pel mètode explícit o FTCS, en una malla amb
quatre divisions espacials i quatre divisions temporals.
(b) Repeteix l’exercici fent servir el mètode implícit simple o BTCS.
(c) Compara els resultats amb la solució analítica u(x, t) = e^(−π^2*t) * sin(πx)
'''
import numpy as np
import matplotlib.pyplot as plt

Dx = 1/3
Dy = 1/3

x0 = 1
xF = 2
y0 = 0
yF = 1

n = int(round((xF - x0) / Dx))  # divisions en x
m = int(round((yF - y0) / Dy))  # divisions en y

w = np.zeros((n + 1, m + 1))    # w[i,j] = u(x_i,y_j)

x = np.linspace(x0, xF, n + 1)
y = np.linspace(y0, yF, m + 1)  # CORREGIT: y0, yF

# Condicions de contorn
for i in range(0, n + 1):
    w[i, 0] = 2 * np.log(x[i])       # CORREGIT: x[i] en lloc de x[1]
    w[i, m] = np.log(x[i]**2 + 1)    # u(x,1)

for j in range(0, m + 1):
    w[0, j] = np.log(y[j]**2 + 1)    # u(1,y)
    w[n, j] = np.log(y[j]**2 + 4)    # u(2,y)

print("Disposició matriu inicial:\n", w)
print("Disposició malla:\n", np.flipud(w.T))

A = np.array([[ 4, -1, -1,  0],
              [-1,  4,  0, -1],
              [-1,  0,  4, -1],
              [ 0, -1, -1,  4]])

b = np.array([w[0, 1] + w[1, 0],
              w[3, 1] + w[2, 0],
              w[0, 2] + w[1, 3],
              w[3, 2] + w[2, 3]])
print('b =', b)

# Resolem el sistema
W = np.linalg.solve(A, b)  # W = (w11, w21, w12, w22)
print('W =', W)

# Posem W dins de la matriu completa w (CORREGIT)
W = W.reshape((m - 1, n - 1))  # [[w11, w21], [w12, w22]]
w[1:n, 1:m] = W.T              # Assignem a la matriu 'w' minúscula

print('w matriu =\n', w)
print('w malla =\n', np.flipud(w.T))

# Fem la gràfica de la solució
X, Y = np.meshgrid(x, y)

fig = plt.figure(figsize=[8, 6])
ax = plt.axes(projection='3d')
ax.plot_surface(X, Y, w.T, cmap='viridis')  # AFEGIT: dibuixa la superfície
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('u(x,y)')
plt.show()