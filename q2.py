import numpy as np
import matplotlib.pyplot as plt

x_1 = np.linspace(-6,6,120)
y_1 = np.linspace(-6,6,120)

# Creating a matrix of x,y values
x,y = np.meshgrid(x_1, y_1)

R = 2.0
d = 4.0
q = 10e-6
k = 9e9

# For Using Method Of Images

# location of imaginary charge
d1 = R**2/d

# Value of charge
q1 = -(q*R)/d

# Distance of any point on grid from the charges (r from q and r1 from q1)
r = np.sqrt((x-d)**2 + y**2) + 1e-6
r1 = np.sqrt((x-d1)**2 + y**2) + 1e-6
# +1e-6 is added to ensure that division by zero does not occur exactly at the location of the charge. 

# Formula for potential
phi = k*(q/r + q1/r1)

#Formula for electric field
Ex = k * ((q*(x-d))/r**3 + (q1*(x-d1))/r1**3)
Ey = k * y * (q/r**3 + q1/r1**3)
# Magnitude
E = np.sqrt(Ex**2 + Ey**2)

# Setting the potential and E inside the sphere to 0
# This is the computational method to ensure that fixed boundary conditions are met
sphere = (x**2 + y**2 <= R**2)
Ex[sphere] = 0
Ey[sphere] = 0
phi[sphere] = 0

# Defining thetas
theta = np.linspace(0, 2*np.pi, 250)

#Formula of induced surface charge density as a function of theta
sigma = -(q*(d**2 - R**2))/(4*np.pi*R*(R**2 + d**2 - 2*R*d*np.cos(theta))**(3/2))

# PLOT - 1
# Plot of induced surface charge density vs angle
plt.plot(theta, sigma*1e6, color = 'blue')
plt.grid(True)
plt.xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi], ['0', 'π/2', 'π', '3π/2', '2π'])
plt.xlabel("Angle (in Radians)")
plt.ylabel("σ (in μC/m²)")
plt.show()

# defining levels for equipotential contour
levels = np.linspace( np.min(phi), np.max(phi), 200)

# PLOT - 2: Equipotential Contours
contour = plt.contour(x,y,phi, levels = levels, cmap= 'plasma', extend = 'max')
plt.colorbar(contour, label = 'Electrostatic Potential (V)')
circle = plt.Circle((0,0), R, color = 'cyan') #plotting the sphere
plt.gca().add_patch(circle)
plt.show()
# The point charge is not plotted in order to clearly observe the contour lines in its proximity

# PLOT - 3: Second contour plot: TO give visibility contour lines corresponding to smaller potential values 
levels2 = np.linspace(0, 5000, 100)
contour2 = plt.contour(x,y,phi, levels = levels2, cmap= 'plasma', extend = 'max')
plt.colorbar(contour2, label = 'Electrostatic Potential (V)')
circle = plt.Circle((0,0), R, color = 'cyan') #plotting the sphere
plt.gca().add_patch(circle)
plt.plot(4, 0, 'ro', markersize=8)
plt.show()

# PLOT - 4
# Plotting Electric Field Lines
plt.figure(figsize=(7, 6)) 

# For the colour-coding of field lines as per magnitude
E_plot = np.log10(E + 1e-9)
# Plotting
stream = plt.streamplot(x, y, Ex, Ey, color=E_plot, cmap='viridis', density=1.5, linewidth=1.2)
plt.colorbar(stream.lines, label=r'$\text{Log}_{10}$(E)')
plt.plot(4, 0, 'ro', markersize=8)
circle = plt.Circle((0,0), R, color='cyan')
plt.gca().add_patch(circle)
plt.xlim((-6, 6))
plt.ylim((-6, 6))
plt.title('Electric Field Streamlines')
plt.tight_layout()
plt.show()
