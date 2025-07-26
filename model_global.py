for ts in range(1 , nts):


    # == MOTIVATIONAL FACTORS ==
    
    # agriculture surplus
    w[0, ts] =  max(w_min, min(w_max, w[0, ts-1] + k_F * (f[0, ts-1]/w[0, ts-1]-1)))  # cal per person per day  

    F_supply[0,ts] = r_waste * human[0, ts-1] * w[0,ts] * dts ; # calories   
    
    F_surplus[0,ts] = ( Food[0,ts-1] - F_supply[0,ts]) / F_supply[0,ts] ;# normalization cal person-1 d-1

    # technosphere surplus
    T_need[0, ts] = max(T_need_min, min(T_need_max, T_need[0, ts-1] + k_tech * dts + k_T * (t[0, ts-1] / T_need[0, ts-1]-1))) # tool demand per capita

    T_supply[0, ts] = human[0, ts-1] * T_need[0,ts]

    T_surplus[0, ts] = (Tool[0, ts-1] - T_supply[0, ts]) / T_supply[0, ts]

    # motivation change 
    phi_dF0[0, ts] = - 0.005 + 0.01 / (1 + np.exp(K_m_f * F_surplus[0,ts]))
    phi_dT0[0, ts] = - 0.005 + 0.01 / (1 + np.exp(K_m_t * T_surplus[0,ts]))
    phi_F0[0, ts], phi_T0[0, ts] = adjust_two_numbers(phi_dF0[0, ts], phi_dT0[0, ts], a_i_motiv[ts-1])
    
    # fraction of workers
    phi_F[0, ts] = min(0.8,max(ems, phi_F[0,ts-1] + phi_F0[0, ts]))
    phi_T[0, ts] = min(0.5,max(ems, phi_T[0,ts-1] + phi_T0[0, ts]))# m_T_constant + factor_agr * m_F[0, ts]

    
    # # fraction of workers
    # phi_F[0, ts] = min(0.8,max(ems, phi_F[0,ts-1] - 0.005 + 0.01 / (1 + np.exp(K_m_f * F_surplus[0,ts]))))
    # phi_T[0, ts] = min(0.5,max(ems, phi_T[0,ts-1] - 0.005 + 0.01 / (1 + np.exp(K_m_t * T_surplus[0,ts]))))# m_T_constant + factor_agr * m_F[0, ts]

    
    # == Time Allocation ==
    human_agr[0, ts] = phi_F[0, ts] * phi_labour * human[0, ts-1]
    human_ind[0, ts] = phi_T[0, ts] * phi_labour * human[0, ts-1] 

    A_F[0, ts] = phi_F[0, ts] * phi_labour * theta_F
    A_T[0, ts] = phi_T[0, ts] * phi_labour * theta_T
    
    # == Efficiency == 
    # eff_f1[0, ts] = alpha_f + rho_f * f_food * Tool[0, ts-1]   # unit: cal/human person/day      
    # eff_t1[0, ts] = alpha_t + rho_t * f_tech * Tool[0, ts-1]   # unit: kt/human person/day      
    eff_f1[0, ts] = alpha_f * t[0, ts-1] / ( rho_f +  t[0, ts-1] )# unit: cal/human person/day      
    eff_t1[0, ts] = alpha_t * t[0, ts-1] / ( rho_t +  t[0, ts-1] ) # unit: kt/human person/day       
    
    # == MASS BALANCES ==
    Tool[0, ts] = max(0, Tool[0, ts-1] + A_T[0, ts] * eff_t1[0, ts] * human[0, ts-1] * dts - lamba * Tool[0, ts-1] * dts)
    t[0, ts] = Tool[0, ts] / human[0, ts]
    
    Food[0, ts] = max(0, A_F[0, ts] * eff_f1[0,ts] * human[0, ts-1] * dts) ;     # cal/month
    f[0, ts] = Food[0, ts] / human[0, ts] / dts   # cal/day/human with this to cal the supply food cal/month/person

   