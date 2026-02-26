'''
Here, the physical and numerical constants for the shallow ice approximation 
(SIA) model are presented. Note that SI units do not suit ice-flow problems, 
so the units used are megapascals (MPa), years (a) and metres (m).
'''

yearinsec = 365.25*24*60*60               # needed for conversion to m, MPa, a
fluidity = 1e-24*yearinsec*1.0e18         # ice fluidity (softness)
glen_exponent = 3                         # Glen's flow law exponent
density = 910.0 / (1.0e6*yearinsec**2)    # ice density
gravity = -9.8*yearinsec**2               # gravitational acceleration
accumulation = 0.3                        # surface accumulation in metres per year
melting = 0.0                             # surface melting in metres per year
epsilon = 1e-5                            # stabilisation term
timestep = 0.01                           # time step
num_timesteps = 100000                    # number of time steps
                                          # dt*nt: the total simulation length
length = 100e3                            # length of domain
num_nodes = 101                           # number of horizontal nodes

