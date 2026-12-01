import numpy as np

def rtbp(t,x):
    # Paràmetres:p
    # t = temps
    # x = vector de posicions i velocitats
    # Sortida:
    # dy = vector de derivades

    mu = 1/2
    r12 = (x[0]-mu+1)**2 + x[1]**2 + x[2]**2
    r22 = (x[0]-mu)**2 + x[1]**2 + x[2]**2
    r13 = r12*np.sqrt(r12)
    r23 = r22*np.sqrt(r22)

    Ox = x[0]-((1-mu)*(x[0]-mu)/r23 + mu*(x[0]-mu+1)/r13)
    Oy = x[1]-((1-mu)*x[1]/r23 + mu*x[1]/r13)
    Oz = -((1-mu)*x[2]/r23 + mu*x[2]/r13)

    xdot = np.zeros(6)
    xdot[0]=x[3]
    xdot[1]=x[4]
    xdot[2]=x[5]

    xdot[3]=2*x[4] + Ox
    xdot[4]=-2*x[3] + Oy
    xdot[5] = Oz

    dy = xdot
    return dy

a = [1,2,3,4,5,6,7,8,9]
b = [9,8,7,6,5,4,3,2,1]
print(rtbp(a,b))

