"""
Two-Chamber Pin Fin Heat Transfer Optimization Solver & Verification
=====================================================================
Calculates:
- Dry air thermophysical properties (rho, mu, nu, k_f, cp, Pr) at chamber temperatures
- External cross-flow Churchill-Bernstein correlation for cylinder forced convection (Nu, h)
- Fin conduction parameters (m, M)
- Analytical optimum rod insertion length 'd' exposed in the hot chamber
- Series thermal resistance network and maximum heat transfer rate q_max
- 1D temperature profile along the pin fin
"""

import math

def get_air_properties(T_celsius):
    """
    Computes thermophysical properties of dry air at 1 atm (101.325 kPa)
    as a function of temperature T in Celsius.
    """
    T_k = T_celsius + 273.15
    # Density via ideal gas law: P / (R_spec * T)
    R_spec = 287.058  # J/(kg*K)
    rho = 101325.0 / (R_spec * T_k)

    # Dynamic viscosity using Sutherland's law (T0 = 273.15 K, mu0 = 1.716e-5 Pa*s, S = 110.4 K)
    T0 = 273.15
    mu0 = 1.716e-5
    S_mu = 110.4
    mu = mu0 * ((T_k / T0)**1.5) * (T0 + S_mu) / (T_k + S_mu)
    nu = mu / rho

    # Thermal conductivity using Sutherland-type formula (k0 = 0.0241 W/(m*K), Sk = 194.4 K)
    k0 = 0.0241
    S_k = 194.4
    k_f = k0 * ((T_k / T0)**1.5) * (T0 + S_k) / (T_k + S_k)

    # Specific heat at constant pressure
    # Accurate empirical polynomial fit for air around 250 - 450 K
    theta = T_k / 1000.0
    cp = (1.04841 - 0.383719 * theta + 0.945373 * (theta**2) - 0.549031 * (theta**3) + 0.0792981 * (theta**4)) * 1000.0

    # Prandtl number
    Pr = (mu * cp) / k_f

    return {
        'T_k': T_k,
        'rho': rho,
        'mu': mu,
        'nu': nu,
        'k_f': k_f,
        'cp': cp,
        'Pr': Pr
    }

def churchill_bernstein(V, D, air_props):
    """
    Churchill-Bernstein correlation for cross-flow over a circular cylinder.
    Re_D = V * D / nu
    Nu_D = 0.3 + [0.62 * Re^(1/2) * Pr^(1/3) / (1 + (0.4/Pr)^(2/3))^(1/4)] * [1 + (Re / 282000)^(5/8)]^(4/5)
    h = Nu_D * k_f / D
    """
    Re = (V * D) / air_props['nu']
    Pr = air_props['Pr']

    term1 = 0.62 * math.sqrt(Re) * (Pr ** (1.0 / 3.0))
    term2 = (1.0 + (0.4 / Pr) ** (2.0 / 3.0)) ** 0.25
    term3 = (1.0 + (Re / 282000.0) ** (5.0 / 8.0)) ** 0.8
    Nu = 0.3 + (term1 / term2) * term3
    h = (Nu * air_props['k_f']) / D

    return {
        'Re': Re,
        'Nu': Nu,
        'h': h
    }

def solve_pin_fin(T1, T2, v1, v2, L=0.100, D=0.01952, t_wall=0.006, k_al=170.0):
    """
    T1: Hot chamber temperature (C)
    T2: Cold chamber temperature (C)
    v1: Hot chamber air velocity (m/s)
    v2: Cold chamber air velocity (m/s)
    L: Total rod length (m), default 100 mm = 0.100 m
    D: Rod outer diameter (m), default 19.52 mm = 0.01952 m
    t_wall: Partition wall thickness (m), default 6 mm = 0.006 m
    k_al: Rod thermal conductivity (W/(m*K)), default 170.0 W/(m*K)
    """
    L_eff = L - t_wall
    P = math.pi * D
    Ac = math.pi * (D ** 2) / 4.0

    # Hot side properties (1)
    air1 = get_air_properties(T1)
    conv1 = churchill_bernstein(v1, D, air1)
    h1 = conv1['h']

    # Cold side properties (2)
    air2 = get_air_properties(T2)
    conv2 = churchill_bernstein(v2, D, air2)
    h2 = conv2['h']

    # Fin parameters
    # m = sqrt(h * P / (k * Ac)) = sqrt(4 * h / (k * D))
    m1 = math.sqrt((4.0 * h1) / (k_al * D))
    m2 = math.sqrt((4.0 * h2) / (k_al * D))

    M1 = math.sqrt(h1 * P * k_al * Ac)
    M2 = math.sqrt(h2 * P * k_al * Ac)

    # Separation wall axial rod conduction resistance
    R_wall = t_wall / (k_al * Ac)

    # Optimum length d in hot chamber:
    # d_opt_hot = L_eff / (1 + sqrt(h1 / h2)) = [m2 / (m1 + m2)] * L_eff
    d_opt_hot = L_eff / (1.0 + math.sqrt(h1 / h2))
    d_opt_cold = L_eff - d_opt_hot

    # Thermal resistances at optimum
    R1_opt = 1.0 / (M1 * math.tanh(m1 * d_opt_hot))
    R2_opt = 1.0 / (M2 * math.tanh(m2 * d_opt_cold))
    R_total_opt = R1_opt + R_wall + R2_opt

    # Maximum heat transfer rate
    delta_T = T1 - T2
    q_max = delta_T / R_total_opt

    # Base temperatures (at the wall interfaces)
    T_base1 = T1 - q_max * R1_opt
    T_base2 = T2 + q_max * R2_opt

    # Tip temperatures
    T_tip_hot = T1 - (T1 - T_base1) / math.cosh(m1 * d_opt_hot)
    T_tip_cold = T2 + (T_base2 - T2) / math.cosh(m2 * d_opt_cold)

    # Fin efficiencies
    eta_hot = math.tanh(m1 * d_opt_hot) / (m1 * d_opt_hot)
    eta_cold = math.tanh(m2 * d_opt_cold) / (m2 * d_opt_cold)

    return {
        'L': L,
        'D': D,
        't_wall': t_wall,
        'L_eff': L_eff,
        'Ac': Ac,
        'P': P,
        'air_hot': air1,
        'air_cold': air2,
        'conv_hot': conv1,
        'conv_cold': conv2,
        'm1': m1,
        'm2': m2,
        'M1': M1,
        'M2': M2,
        'R_wall': R_wall,
        'd_opt_hot': d_opt_hot,
        'd_opt_cold': d_opt_cold,
        'R1_opt': R1_opt,
        'R2_opt': R2_opt,
        'R_total_opt': R_total_opt,
        'q_max': q_max,
        'T_base1': T_base1,
        'T_base2': T_base2,
        'T_tip_hot': T_tip_hot,
        'T_tip_cold': T_tip_cold,
        'eta_hot': eta_hot,
        'eta_cold': eta_cold
    }

if __name__ == '__main__':
    res = solve_pin_fin(T1=45.0, T2=25.0, v1=2.0, v2=1.0)
    print("=== Two-Chamber Pin Fin Calculation Test ===")
    print(f"Optimal Hot Chamber Depth d: {res['d_opt_hot']*1000:.2f} mm")
    print(f"Optimal Cold Chamber Depth: {res['d_opt_cold']*1000:.2f} mm")
    print(f"Total Effective Length: {res['L_eff']*1000:.2f} mm")
    print(f"Hot Side h1: {res['conv_hot']['h']:.2f} W/(m^2*K)")
    print(f"Cold Side h2: {res['conv_cold']['h']:.2f} W/(m^2*K)")
    print(f"Max Heat Transfer Rate q_max: {res['q_max']:.3f} W")
    print(f"Tip Temp Hot: {res['T_tip_hot']:.2f} °C, Base Temp Hot: {res['T_base1']:.2f} °C")
    print(f"Base Temp Cold: {res['T_base2']:.2f} °C, Tip Temp Cold: {res['T_tip_cold']:.2f} °C")
