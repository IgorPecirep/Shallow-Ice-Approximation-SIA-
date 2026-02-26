# Import necessary packages


import numpy as np
import matplotlib.pyplot as plt
import constants as c #Import contants file

# Here, details about the spatial resolution are defined

x = np.linspace(0, c.length, c.num_nodes)                 # array of horizontal nodes
h0 = 500 * np.sin(np.pi * x / c.length) + 1000          # initial ice surface height
dx = c.length / (c.num_nodes - 1)                         # distance between nodes

# Calculate the horizontal ice velocity

def horizontal_velocity(height):
    '''
    

    Parameters
    ----------
    height : Array of heights.

    Returns
    -------
    vel_x : Array of Horizontal Velocities.

    '''
    
    part_1 = 2* c.fluidity*(c.density*c.gravity)**c.glen_exponent
    part_2 = height**(c.glen_exponent+1)/(c.glen_exponent+1)
    part_3 = np.gradient(height,dx)*((abs(np.gradient(height,dx)))**(c.glen_exponent-1))
    vel_x = part_1*part_2*part_3
    return vel_x

# Define a function which calculates the vertical velocity at the surface

def vert_velocity(horizontalvel, height):
    '''
    

    Parameters
    ----------
    horizontalvel : Array of horizontal Velocities
    height : Array of heights.
    
    Returns
    -------
    vel_z : Array of vertical Velocities
    '''
    part_1 = -height
    part_2 = np.gradient(horizontalvel, dx)
    vel_z = part_1*part_2
    return vel_z

# Define a funciton for updating the surface elevation

def surface(height, horizontalvel, verticalvel):
    '''
    

    Parameters
    ----------
    height : Array of heights
    horizontalvel : Array of horizontal Velocities
    verticalvel : Array of vertical Velocities

    Returns
    -------
    height_new : Array of update heights over time

    '''
    part_1 = height
    part_2 = c.timestep #dt
    part_3 = -horizontalvel*np.gradient(height,dx)+verticalvel+(c.accumulation-c.melting)
    height_new = part_1+part_2*part_3
    return height_new

# Perform a simulation. To do this, you will need to write a for loop

h = h0.copy()

for i in range(c.num_timesteps):
    v_x = horizontal_velocity(h)
    v_z = vert_velocity(v_x, h)
    h = surface(h, v_x, v_z)
    h = np.maximum(h,10)     #Height cannot be thinner than 10m, if thickness less than 10, replace value with 10.
    
    if np.max(h) == 10:
        print(f"All of the ice melted after {i * c.timestep:.2f} years.")   #For Part 8, Approximation.
        break

    

    

'''
For every time step, calculate v_x, v_z and the updated height h, defined as numpy arrays.
t
'''

# Plot ice thickness and horizontal velocity

#Graph definitions
fig, ax1 = plt.subplots()
ax2 = ax1.twinx()
ax1.set_ylim([0, 2500])

#Titles/Labels
ax1.set_title('Shallow Ice Aproximation: Thickness and Velocity')
ax1.set_ylabel("Ice Thickness [m]", color ="blue")
ax1.set_xlabel("Distance[m]")
ax2.set_ylabel("Velocity [m/a]", color = "red")

#Plots
ax1.plot(x,h0, linestyle = "dashed", label = "Initial Thickness [m]")
ax1.plot(x,h, color = "blue", label = "Final Thickness [m]")
ax2.plot(x,v_x, color = "red", label = "Velocity [m/a]")
ax2.tick_params(axis='y', colors='red')

#Legends
ax1.legend(loc="lower right")
ax2.legend(loc="upper left")
plt.show()








