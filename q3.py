import numpy as np
import matplotlib.pyplot as plt

# Creating a custom 100 x 100 grid
x = np.linspace(0,1e-3,100)
y = np.linspace(0,1e-3,100)
delta = 1e-3/99

# Creating an empty 100 x 100 array for storing the potentials at all grid points
phi = np.zeros((100,100))

# Setting top cloud potential at 100V
phi[99,:] = 100

# Creating a copy for Jacobi Iteration
phi_old = np.copy(phi)

#Jacobi Iteration
for n in range(5000):
    # Implementing the Finite Differences formula using Vectorisation in Python
    phi[1:99,1:99] = (phi_old[1:99,2:100] + phi_old[1:99,0:98] + phi_old[2:100,1:99] + phi_old[0:98,1:99])/4

    # Since side boundaries are not specified; they are made equal to their immediate inner neighbours
    phi[:,0] = phi[:,1]
    phi[:,99] = phi[:,98]

    # Top cloud is maintained at 100V
    phi[99,:] = 100

    # Vertical line is maintained at 0V
    phi[0:50,50] = 0

    # phi_old is updated
    phi_old = phi


# 100 x 100 arrays created for field
Ex = np.zeros((100,100))
Ey = np.zeros((100,100))

# Fields calculated using inbuilt gradient calculating fucntion
Ey, Ex = np.gradient(-phi, delta)

# PLOT-1

#Plotting the upper 100V cloud and veritcal line conductor
plt.plot([0, 1e-3], [1e-3, 1e-3], color='black', linewidth=5)
plt.vlines(x[50], y[0], y[49], color='black', linewidth=3)
#Plotting the electric field lines
plt.streamplot(x,y,Ex,Ey, density= 2.5, color = "blue")
plt.title('Electric Field Lines', fontsize = 12)
plt.show()

# PLOT - 2
# Creating Heat-map of potential with color bar for reference
heatmap = plt.imshow(phi, cmap='plasma',extent=[0, 1e-3, 0, 1e-3], interpolation='bilinear', origin='lower')
cbar = plt.colorbar(heatmap)
cbar.set_label('Electric Potential (V)', rotation=270, labelpad=15)
plt.title('Electrostatic Potential Colour Map', fontsize=14, pad=15)
plt.tight_layout()
plt.show()

# PLOT - 3
# Overlaying field lines on the heatmap
plt.streamplot(x,y,Ex,Ey, density= 1.5, color = "white")
heatmap = plt.imshow(phi, cmap='plasma',extent=[0, 1e-3, 0, 1e-3], interpolation='bilinear', origin='lower')
cbar = plt.colorbar(heatmap)
cbar.set_label('Electric Potential (V)', rotation=270, labelpad=15)
plt.title("Combined Plot")
plt.tight_layout()
plt.show()
