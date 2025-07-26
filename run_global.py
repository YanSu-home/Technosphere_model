import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from scipy.stats import qmc
import math

dpery = 363              # Number of days per year (for conversions)
dts = 33                # Days per timestep
year = 124             # years of simulation
nts = int(year * dpery / dts )             # Number of timesteps

# test the sensitivity with for loop
with open('para_global.py') as file:  # got the parameter range for the sensitivity tests
    exec(file.read())                   # need to be changed here!!!!!!

# == Call script to initialize matrix ==
with open('init_global.py') as file:
    exec(file.read())
       
# == Call script to run the human-earth model ==
with open('model_global.py') as file:
    exec(file.read())


    # Then I need an efficient way to save the data results (maybe consult with Claude or Zhu's code)
    # Or to avoid long time processing I can just plot the results?
    
