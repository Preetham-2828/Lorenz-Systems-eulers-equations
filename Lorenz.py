sigma = 10 # response speed
rho = 28  # heating strength
beta = 8/3  # temperature decay rate

x = 1 # initial circulation
y = 1  #initial temperature
z = 1  # vertical temperature 

dt = 0.01 #time step (eulers)

points = [[x,y,z]]

for i in range (5000):

    x_rate = sigma * (y-x) # 1st equation

    y_rate = x * (rho-z) - y # second equation

    z_rate = x * y - beta * z # third equation

    #updating using coordinates using eulers

    x = x + x_rate * dt

    y = y + y_rate * dt

    z = z + z_rate * dt

    points.append([x,y,z])

print(len(points))

import matplotlib.pyplot as pt 

axis = pt.figure().add_subplot(projection='3d')
axis_x,axis_y,axis_z = zip(*points)
axis.plot(axis_x,axis_y,axis_z)
pt.show()

