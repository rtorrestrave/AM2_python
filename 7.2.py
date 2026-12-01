## Exercici 7.1 ##
'''
Considerem l’equaci´o en derivades parcials el·l´ıptica:
∂
2u
∂x2
+
∂
2u
∂y2
= 0, 1 < x < 2, 0 < y < 1
amb condicions de contorn
u(x, 0) = 2 ln x, u(x, 1) = ln(x
2 + 1), 1 ≤ x ≤ 2,
u(1, y) = ln(y
2 + 1), u(2, y) = ln(y
2 + 4), 0 < y < 1.
(a) Aproxima la soluci´o de l’equaci´o fent servir ∆x = ∆y =
1
3
.
'''
import numpy as np
import matplotlib.pyplot as plt

Dx = 1/3
Dy = 1/3

x0=1
xF=2
y0=0
yF=1

n = int(round((xF-x0)/Dx)) #divisions en x
m = int(round((yF-y0)/Dy)) #divisions en y

w= np.zeros((n+1,m+1))  #w[i,j] = u(x_i,y_j)

x = np.linspace(x0,xF,n+1)
y = np.linspace(x0,xF,m+1)

#Condicions de contorn
for i in range (0,n+1):
    w[i,0]= 2 * np.log(x[1])       # u(x,0)
    w[i,m] = np.log(x[i]**2 + 1)   # u(1,y)

for j in range (0,m+1):
    w[0,j] = np.log(y[j]**2 + 1)  # u(1,y)
    w[n,j] = np.log(y[j]**2 + 4)  # u(2,y)

print(w)              #disposició matriu
print(np.flipud(w.T)) #disposicicó malla (flipud per fer mirall // w.T per transposar)

A = np.array([[4,-1,-1,0],
              [-1,4,0,-1],
              [-1,0,4,-1],
              [0,-1,-1,4]])

b= np.array([w[0,1]+w[1,0],
             w[3,1]+w[2,0],
             w[0,2]+w[1,3],
             w[3,2]+w[2,3]])
print ('b=',b)

#Resolem el sistema
W = np.linalg.solve(A,b)       # W = (w11, w,21, w12, w22)
print ('W=',W)

## Per alguna raó els resultats no són correctes ##

# Posem w en forma de matriu
w.reshape = (m-1,n-1)             # [[u11, u21],[u12, u22]]
W[1:n, 1:m] = w.T                 # [[u11, u12],[u21, u22]]
print ('W matriz=',W)
print ('W malla = ' ,np.flipud(W.T))

# Fem la grafica de la grafica de la solució

X,Y = np.meshgrid(x,y)

fig = plt.figure(figsize = [8,6])
ax = plt.axes(projection='3d')
ax.set_xlabel('x')
ax.set_ylabel('y')
plt.show()
