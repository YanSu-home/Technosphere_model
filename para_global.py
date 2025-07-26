# ==== Human earth technosphere global-scale model parameters =====
ems = 1e-6   # the extremely small number

# --- Motivations ---
# agriculture
K_m_f = 10           # control the S curve shape of provision motivation
r_waste = 1.08 #2.39  # human needs more food than their metabolism   The other foods are necessarily wasted. This para can be later edited
k_F = 7000 # 7000; # adjust the effect of increasing food supply on human metabolism need
w_min = 1600*1000# 1800*1000  # metabolism calory
w_max = 2600*1000  # calory

# technosphere
K_m_t = 18.753 # 18.77 #0.5           # control the S curve shape of technosphere motivation
k_T = 2e-3         # adjust the effect of increasing technophere supply on human technology need
k_tech =  6e-6 # inner growth of the technosphere need
T_need_min = 1e-4 # 1e-2
T_need_max = 20

# --- Time Allocation ---
phi_labour = 0.4    # the fraction of worker in the population
theta_F = 0.37    # the fraction of working hours of agricultural labour per day
theta_T = 0.37    # the fraction of working hours of industrial labour per day

# --- Efficiency ---
alpha_f = 1.8e7 # cal /person / day
alpha_t =  1.3e-4 # kton tech/person/day
f_food =  0.01 # the fraction of technosphere for food among the whole technosphere
f_tech =  0.1 # the fraction of technosphere for building technosphere among the whole technosphere
rho_f = 5  # cal/person/day/kt tool 
rho_t = 6e-12 # kt tool/person/day/kt tool
alpha_f = 5.5e8 # 256647868.37433714
rho_f = 0.818 # 0.4184905049988816
alpha_t = 0.0016 # 0.0011377060127299391
rho_t = 0.26 # 0.2398596584296953

# --- Mass Balance ---
lamba = 1e-4 # technosphere decay daily