import numpy as np
import matplotlib.pyplot as plt

#Creating the NxN grid (N = 120)
x = np.linspace(-2.5e-3, 2.5e-3, 120)
y = np.linspace(-2.5e-3, 2.5e-3, 120)
delta = 5e-3/119

#Calculating the position of 5/3mm in the matrix
y1 = (5e-3)/3
y_val = int(y1*(60/(2.5e-3))) #evaluates to 40

#creating a 120x120 grid of zeros
phi = np.zeros((120,120))
  
# Fixing the potentials of the capacitor plates (excapt the last two points, which are given to be 0; boundary condition of simulaiton region)
phi[60+y_val-1, 1:119] = 5 
phi[60-y_val, 1:119] = -5
# grid indices are from 0 to 119; 100 would have only 19 rows above it, while 20 would have 20 rows below it
# Hence the -1 is introduced.  

# Creating an 'old' array to use in iteration
phi_old = np.copy(phi)

# JACOBI Iteration for 4000 Iterations
for n in range(4000):
     # Computing phi value using Finite Differences method with nearest neighbours
     phi[1:119, 1:119] = (phi_old[1:119,2:120] + phi_old[1:119,0:118] + phi_old[2:120,1:119] + phi_old[0:118,1:119])/4
     # Keeping boundary conditions in-tact
     phi[60+y_val-1, 1:119] = 5
     phi[60-y_val, 1:119] = -5

     # Updating phi_old after operation
     phi_old[:] = phi[:]


# Initialising two arrays for storing electric field values at each point
Ex = np.zeros((120,120))
Ey = np.zeros((120,120))

# Computing Ex and Ey using inbuilt Gradient calculating function
Ey, Ex = np.gradient(-phi, delta)

# Computing magnitude of E-field along vertial mid-line
r = np.zeros(120)
r = np.sqrt(Ex[:,60]**2 + Ey[:,60]**2)

# Defining levels for equipotential contour plot
levels = np.linspace(-5, 5, 21)

# PLOT - 1
# Plotting electric field lines
plt.streamplot(x,y,Ex, Ey, density = 1.5)
#Creating the Plates
plt.axhline(y=y1, color = 'red', linewidth =3)
plt.axhline(y = -y1, color = 'red', linewidth =3)

plt.title("Electric Field Lines")
plt.xlim(-2.5e-3, 2.5e-3)
plt.ylim(-2.5e-3, 2.5e-3)
plt.show()

# PLOT - 2
# Simple black-line equipotential contour plot
plt.contour(x, y, phi, levels=levels, colors='black', linewidths=0.8)
#Creating the Plates
plt.axhline(y=y1, color = 'red', linewidth =3)
plt.axhline(y = -y1, color = 'red', linewidth =3)

plt.title("Equipotential Contour Lines") 
plt.show()

# PLOT - 3
#Contour Plot with colour coding for value of voltage
cp = plt.contour(x, y, phi, levels=50, cmap='RdBu_r', linewidths=1.5)
plt.colorbar(cp, label="Electric Potential (Volts)")
# Creating the plates
plt.axhline(y=y1, color='black', linewidth=4)
plt.axhline(y=-y1, color='black', linewidth=4)

plt.title("Equipotential Contour Lines")
plt.show()


# PLOT - 4
#Plotting the field vs veritcal coordinates
plt.plot(y, r, color = "red")
plt.title("Electric Field vs y (Along Veritcal Mid-Line)")
plt.grid(True)
plt.show()
