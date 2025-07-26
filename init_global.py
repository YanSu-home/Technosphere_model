# == Initialize arrays ==

# --- labour ---
human = np.zeros((1,nts))            # kg C the global human being
human_ind = np.zeros((1,nts))        # labour for industry
human_agr = np.zeros((1,nts))        # labour for agriculture

# --- mass balance ---
# agriculture
Food = np.zeros((1,nts))             # kg C d-1
f = np.zeros((1,nts)) 
# technosphere
Tool = np.zeros((1,nts))   # kg C (tool)
t = np.zeros((1, nts))

# --- Time Allocation ---
A_F = np.zeros((1,nts))
A_T = np.zeros((1,nts))

# --- Motivation ---
# agriculture 
w = np.zeros((1,nts)) 
F_supply = np.zeros((1,nts))             # kg C d-1
F_surplus = np.zeros((1,nts))          # kgC kgChuman-1 d-1
phi_F = np.zeros((1,nts)) 
phi_F0 = np.zeros((1,nts)) 
phi_dF0 = np.zeros((1,nts)) 

# technosphere 
T_need = np.zeros((1, nts))
T_supply = np.zeros((1, nts))
T_surplus = np.zeros((1,nts))     
phi_T = np.zeros((1,nts)) 
phi_T0 = np.zeros((1,nts)) 
phi_dT0 = np.zeros((1,nts)) 

# --- Efficiency ---
eff_f1 = np.zeros((1,nts)) 
eff_t1 = np.zeros((1,nts)) 


# ------------ Set initial conditions --------------
human = np.reshape(pop_glob,(1,nts))     # input population data
Food[0] = r_waste * w_min * human[0]* dts  # gather enough to survive
f[:,0] = r_waste * w_min
Tool[0] =  35157417.46 # 10 to make the model close to reality I have to set the real initial technosphere stock data
phi_F[0] = 0.682
phi_T[0] = 0.15
phi_F0[0] = 0.68
phi_T0[0] = 0.15
human_agr[:,0] = human[:,0] * phi_F[:,0] * phi_labour
human_ind[:,0] = human[:,0] * phi_T[:,0] * phi_labour
t[:,0] = Tool[:,0]/human[:,0]
T_need[:,0] = t[:,0]
w[:,0] = 1297650