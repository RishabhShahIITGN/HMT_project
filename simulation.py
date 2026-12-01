"""
Two-Chamber Pin Fin Heat Transfer Optimization & Error Propagation Solver
========================================================================
Calculates:
- Dry air thermophysical properties (rho, mu, nu, k_f, cp, Pr) at chamber temperatures
- External cross-flow Churchill-Bernstein correlation for cylinder forced convection (Nu, h)
- Fin conduction parameters (m, M)
- Analytical optimum rod insertion length 'd' exposed in the hot chamber
- Series thermal resistance network and maximum heat transfer rate q_max
- Kline-McClintock (Gauss) Error Propagation for:
    * Thermocouple uncertainty (+/- 2.0 °C)
    * Velocity anemometer uncertainty (+/- 5.0 %)
    * Vernier caliper least count (+/- 0.02 mm)
- Uncertainty breakdown and feasible range for optimum length d
"""

import math

def get_air_properties(T_celsius):
    T_k = T_celsius + 273.15
    R_spec = 287.058
    rho = 101325.0 / (R_spec * T_k)

    T0 = 273.15
    mu0 = 1.716e-5
    S_mu = 110.4
    mu = mu0 * ((T_k / T0)**1.5) * (T0 + S_mu) / (T_k + S_mu)
    nu = mu / rho

    k0 = 0.0241
    S_k = 194.4
    k_f = k0 * ((T_k / T0)**1.5) * (T0 + S_k) / (T_k + S_k)

    theta = T_k / 1000.0
    cp = (1.04841 - 0.383719 * theta + 0.945373 * (theta**2) - 0.549031 * (theta**3) + 0.0792981 * (theta**4)) * 1000.0
    Pr = (mu * cp) / k_f

    return {'T_k': T_k, 'rho': rho, 'mu': mu, 'nu': nu, 'k_f': k_f, 'cp': cp, 'Pr': Pr}

def churchill_bernstein(V, D, air_props):
    Re = (V * D) / air_props['nu']
    Pr = air_props['Pr']

    term1 = 0.62 * math.sqrt(Re) * (Pr ** (1.0 / 3.0))
    term2 = (1.0 + (0.4 / Pr) ** (2.0 / 3.0)) ** 0.25
    term3 = (1.0 + (Re / 282000.0) ** (5.0 / 8.0)) ** 0.8
    Nu = 0.3 + (term1 / term2) * term3
    h = (Nu * air_props['k_f']) / D
    return {'Re': Re, 'Nu': Nu, 'h': h}

def calc_d_opt(T1, T2, v1, v2, L, D, t_wall):
    L_eff = L - t_wall
    air1 = get_air_properties(T1)
    conv1 = churchill_bernstein(v1, D, air1)
    air2 = get_air_properties(T2)
    conv2 = churchill_bernstein(v2, D, air2)
    ratio = math.sqrt(conv1['h'] / conv2['h'])
    return L_eff / (1.0 + ratio)

def calc_velocity_from_pressure(delta_P, T_celsius):
    air = get_air_properties(T_celsius)
    v = math.sqrt(2.0 * max(1e-6, delta_P) / air['rho'])
    return v, air['rho']

def calc_q_raw(T1, T2, v1, v2, d, L=0.100, D=0.01952, t_wall=0.006, k_al=170.0):
    L_eff = L - t_wall
    d_cold = L_eff - d
    if d <= 1e-6 or d_cold <= 1e-6:
        return 0.0

    Ac = math.pi * (D ** 2) / 4.0
    P = math.pi * D

    air1 = get_air_properties(T1)
    conv1 = churchill_bernstein(v1, D, air1)
    h1 = conv1['h']

    air2 = get_air_properties(T2)
    conv2 = churchill_bernstein(v2, D, air2)
    h2 = conv2['h']

    m1 = math.sqrt((4.0 * h1) / (k_al * D))
    m2 = math.sqrt((4.0 * h2) / (k_al * D))

    M1 = math.sqrt(h1 * P * k_al * Ac)
    M2 = math.sqrt(h2 * P * k_al * Ac)

    R1 = 1.0 / (M1 * math.tanh(m1 * d))
    R2 = 1.0 / (M2 * math.tanh(m2 * d_cold))
    R_wall = t_wall / (k_al * Ac)
    R_total = R1 + R_wall + R2

    return (T1 - T2) / R_total

def calc_q_with_pressure(T1, T2, P1, P2, d, L=0.100, D=0.01952, t_wall=0.006, k_al=170.0):
    v1, _ = calc_velocity_from_pressure(P1, T1)
    v2, _ = calc_velocity_from_pressure(P2, T2)
    return calc_q_raw(T1, T2, v1, v2, d, L, D, t_wall, k_al)

def solve_heat_transfer_for_d(T1, T2, P1=2.22, P2=0.59, v1=None, v2=None, d=0.040,
                              L=0.100, D=0.01952, t_wall=0.006, k_al=170.0,
                              err_T=2.0, err_p_pct=5.0, err_p_pa=None, err_d=0.0005, err_caliper=0.00002,
                              err_k=2.0):
    """Solve 1D conjugate fin heat transfer, conductance G, and Kline-McClintock uncertainty."""
    # If velocities not explicitly given, compute from micromanometer dynamic pressure
    air1 = get_air_properties(T1)
    air2 = get_air_properties(T2)
    if v1 is None:
        v1 = math.sqrt(2.0 * max(1e-6, P1) / air1['rho'])
    else:
        P1 = 0.5 * air1['rho'] * (v1 ** 2)

    if v2 is None:
        v2 = math.sqrt(2.0 * max(1e-6, P2) / air2['rho'])
    else:
        P2 = 0.5 * air2['rho'] * (v2 ** 2)

    L_eff = L - t_wall
    d_cold = L_eff - d
    P_rod = math.pi * D
    Ac = math.pi * (D ** 2) / 4.0

    conv1 = churchill_bernstein(v1, D, air1)
    h1 = conv1['h']

    conv2 = churchill_bernstein(v2, D, air2)
    h2 = conv2['h']

    m1 = math.sqrt((4.0 * h1) / (k_al * D))
    m2 = math.sqrt((4.0 * h2) / (k_al * D))
    M1 = math.sqrt(h1 * P_rod * k_al * Ac)
    M2 = math.sqrt(h2 * P_rod * k_al * Ac)
    R_wall = t_wall / (k_al * Ac)

    R1 = 1.0 / (M1 * math.tanh(m1 * d))
    R2 = 1.0 / (M2 * math.tanh(m2 * d_cold))
    R_total = R1 + R_wall + R2
    G_conductance = 1.0 / R_total
    delta_T = T1 - T2
    q_rod = delta_T / R_total

    # Theoretical peak comparison
    d_opt_hot = L_eff / (1.0 + math.sqrt(h1 / h2))
    d_opt_cold = L_eff - d_opt_hot
    R1_opt = 1.0 / (M1 * math.tanh(m1 * d_opt_hot))
    R2_opt = 1.0 / (M2 * math.tanh(m2 * d_opt_cold))
    R_total_opt = R1_opt + R_wall + R2_opt
    q_max = delta_T / R_total_opt
    efficiency_pct = (q_rod / q_max) * 100.0

    # Error propagation on q (Kline-McClintock)
    delta_T1 = err_T
    delta_T2 = err_T
    delta_P1 = err_p_pa if err_p_pa is not None else (err_p_pct / 100.0) * P1
    delta_P2 = err_p_pa if err_p_pa is not None else (err_p_pct / 100.0) * P2
    delta_d_val = err_d
    delta_L = err_caliper
    delta_D = err_caliper
    delta_tw = err_caliper
    delta_k = err_k

    param_list = [
        ('T1',  T1, delta_T1, lambda val: calc_q_with_pressure(val, T2, P1, P2, d, L, D, t_wall, k_al)),
        ('T2',  T2, delta_T2, lambda val: calc_q_with_pressure(T1, val, P1, P2, d, L, D, t_wall, k_al)),
        ('ΔP1', P1, delta_P1, lambda val: calc_q_with_pressure(T1, T2, val, P2, d, L, D, t_wall, k_al)),
        ('ΔP2', P2, delta_P2, lambda val: calc_q_with_pressure(T1, T2, P1, val, d, L, D, t_wall, k_al)),
        ('d',   d,  delta_d_val, lambda val: calc_q_with_pressure(T1, T2, P1, P2, val, L, D, t_wall, k_al)),
        ('L',   L,  delta_L,  lambda val: calc_q_with_pressure(T1, T2, P1, P2, d, val, D, t_wall, k_al)),
        ('D',   D,  delta_D,  lambda val: calc_q_with_pressure(T1, T2, P1, P2, d, L, val, t_wall, k_al)),
        ('tw',  t_wall, delta_tw, lambda val: calc_q_with_pressure(T1, T2, P1, P2, d, L, D, val, k_al)),
        ('k',   k_al, delta_k, lambda val: calc_q_with_pressure(T1, T2, P1, P2, d, L, D, t_wall, val)),
    ]

    unc_breakdown = {}
    sum_sq = 0.0
    worst_case_sum = 0.0

    for name, val, err, fn in param_list:
        step = err * 1e-3 if err != 0 else 1e-6
        deriv = (fn(val + step) - fn(val - step)) / (2.0 * step)
        c_i = abs(deriv * err)
        sum_sq += c_i ** 2
        worst_case_sum += c_i
        unc_breakdown[name] = {
            'value': val,
            'uncertainty': err,
            'derivative': deriv,
            'contribution_w': c_i
        }

    sigma_q = math.sqrt(sum_sq)
    q_range_gauss = (max(0, q_rod - sigma_q), q_rod + sigma_q)

    return {
        'P1': P1,
        'P2': P2,
        'v1': v1,
        'v2': v2,
        'rho1': air1['rho'],
        'rho2': air2['rho'],
        'd': d,
        'd_cold': d_cold,
        'q_rod': q_rod,
        'sigma_q': sigma_q,
        'q_range_gauss': q_range_gauss,
        'worst_case_sum': worst_case_sum,
        'R1': R1,
        'R2': R2,
        'R_wall': R_wall,
        'R_total': R_total,
        'G': G_conductance,
        'd_opt_hot': d_opt_hot,
        'q_max': q_max,
        'efficiency_pct': efficiency_pct,
        'h1': h1,
        'h2': h2,
        'm1': m1,
        'm2': m2,
        'unc_breakdown': unc_breakdown
    }

if __name__ == '__main__':
    T1, T2 = 45.0, 25.0
    P1_meas, P2_meas = 2.22, 0.59  # Dynamic pressure in Pascals measured by micromanometer
    d_chosen = 0.040  # 40 mm insertion in hot chamber

    res = solve_heat_transfer_for_d(T1=T1, T2=T2, P1=P1_meas, P2=P2_meas, d=d_chosen)

    print("==================================================================")
    print(" Two-Chamber Pin Fin Heat Transfer Solver (Steady-State)")
    print("==================================================================")
    print(f"Temperatures: T1 = {T1:.1f} °C, T2 = {T2:.1f} °C")
    print(f"Hot Chamber : ΔP1 = {res['P1']:.2f} Pa (Micromanometer) ➔ v1 = {res['v1']:.2f} m/s (ρ1 = {res['rho1']:.3f} kg/m³)")
    print(f"Cold Chamber: ΔP2 = {res['P2']:.2f} Pa (Micromanometer) ➔ v2 = {res['v2']:.2f} m/s (ρ2 = {res['rho2']:.3f} kg/m³)")
    print(f"Selected Hot Insertion Depth d : {res['d']*1000:.1f} mm (Cold Exposure: {res['d_cold']*1000:.1f} mm)")
    print(f"Total Thermal Resistance R_tot : {res['R_total']:.2f} K/W (R1={res['R1']:.2f}, R2={res['R2']:.2f}, R_wall={res['R_wall']:.3f})")
    print(f"\n>>> PRIMARY OUTPUT: Rod Heat Transfer Rate q = {res['q_rod']:.3f} +/- {res['sigma_q']:.3f} W ({(res['sigma_q']/res['q_rod'])*100:.1f}%)")
    print(f"    1-sigma Feasible Range      : [{res['q_range_gauss'][0]:.3f} W, {res['q_range_gauss'][1]:.3f} W]")
    print(f"    Theoretical Peak Reference  : q_max = {res['q_max']:.3f} W at d_opt = {res['d_opt_hot']*1000:.2f} mm")
    print(f"    Operating Performance Ratio : {res['efficiency_pct']:.1f}% of peak")

    print("\n--- Kline-McClintock Uncertainty Budget on Heat Rate q ---")
    for k, v in res['unc_breakdown'].items():
        var_pct = (v['contribution_w']**2 / (res['sigma_q']**2)) * 100.0 if res['sigma_q'] > 0 else 0
        print(f"  {k:3s}: sensitivity = {v['derivative']:+.3e}, error contrib = +/- {v['contribution_w']:.4f} W ({var_pct:5.1f}% variance)")

    print("\n==================================================================")
    print(" Parametric Sweep: Heat Transfer Rate q vs Insertion Depth d")
    print("==================================================================")
    print("  d (mm) | d_cold (mm) | R_total (K/W) | q_rod (W) | % of Peak")
    print(" --------+-------------+---------------+-----------+-----------")
    for d_test_mm in [10, 20, 30, 40, res['d_opt_hot']*1000, 47, 60, 70, 80, 85]:
        d_m = d_test_mm / 1000.0
        q_val = calc_q_with_pressure(T1, T2, res['P1'], res['P2'], d_m)
        r_tot = (T1 - T2) / q_val if q_val > 0 else 0
        pct = (q_val / res['q_max']) * 100.0
        marker = " <-- PEAK" if abs(d_test_mm - res['d_opt_hot']*1000) < 0.1 else (" <-- ACTIVE" if abs(d_test_mm - d_chosen*1000) < 0.1 else "")
        print(f"  {d_test_mm:6.1f} | {94.0 - d_test_mm:11.1f} | {r_tot:13.2f} | {q_val:9.3f} | {pct:8.1f}%{marker}")

    print("\n==================================================================")
    print(" Final Report Experimental Benchmark (hmt_project.pdf, d = 61 mm)")
    print("==================================================================")
    exp_res = solve_heat_transfer_for_d(
        T1=74.0, T2=31.0, P1=0.40, P2=0.50, d=0.061,
        err_T=2.0, err_p_pa=0.10, err_d=0.00002, err_caliper=0.00002, err_k=2.89
    )
    print(f"Temperatures : T1 = 74.0 °C, T2 = 31.0 °C (ΔT = 43.0 K)")
    print(f"Manometer ΔP : ΔP1 = 0.40 Pa -> v1 = {exp_res['v1']:.3f} m/s | ΔP2 = 0.50 Pa -> v2 = {exp_res['v2']:.3f} m/s")
    print(f"Exposures    : d_hot = 61.0 mm, d_cold = 33.0 mm")
    print(f"Resistances  : R1 = {exp_res['R1']:.2f}, R_wall = {exp_res['R_wall']:.3f}, R2 = {exp_res['R2']:.2f} => R_tot = {exp_res['R_total']:.2f} K/W")
    print(f"Conductance G: {exp_res['G']:.4f} W/K")
    print(f"Heat Rate q  : {exp_res['q_rod']:.3f} +/- {exp_res['sigma_q']:.3f} W (ANSYS Fluent CHT: 1.516 W)")

