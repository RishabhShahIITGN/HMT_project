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

def solve_with_uncertainty(T1, T2, v1, v2, L=0.100, D=0.01952, t_wall=0.006, k_al=170.0,
                           err_T=2.0, err_v_pct=5.0, err_caliper=0.00002):
    L_eff = L - t_wall
    P = math.pi * D
    Ac = math.pi * (D ** 2) / 4.0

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
    R_wall = t_wall / (k_al * Ac)

    d_opt_hot = L_eff / (1.0 + math.sqrt(h1 / h2))
    d_opt_cold = L_eff - d_opt_hot

    R1_opt = 1.0 / (M1 * math.tanh(m1 * d_opt_hot))
    R2_opt = 1.0 / (M2 * math.tanh(m2 * d_opt_cold))
    R_total_opt = R1_opt + R_wall + R2_opt
    q_max = (T1 - T2) / R_total_opt

    # Error propagation
    delta_T1 = err_T
    delta_T2 = err_T
    delta_v1 = (err_v_pct / 100.0) * v1
    delta_v2 = (err_v_pct / 100.0) * v2
    delta_L = err_caliper
    delta_D = err_caliper
    delta_tw = err_caliper

    param_list = [
        ('T1', T1, delta_T1, lambda val: calc_d_opt(val, T2, v1, v2, L, D, t_wall)),
        ('T2', T2, delta_T2, lambda val: calc_d_opt(T1, val, v1, v2, L, D, t_wall)),
        ('v1', v1, delta_v1, lambda val: calc_d_opt(T1, T2, val, v2, L, D, t_wall)),
        ('v2', v2, delta_v2, lambda val: calc_d_opt(T1, T2, v1, val, L, D, t_wall)),
        ('L',  L,  delta_L,  lambda val: calc_d_opt(T1, T2, v1, v2, val, D, t_wall)),
        ('D',  D,  delta_D,  lambda val: calc_d_opt(T1, T2, v1, v2, L, val, t_wall)),
        ('tw', t_wall, delta_tw, lambda val: calc_d_opt(T1, T2, v1, v2, L, D, val)),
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
            'contribution': c_i
        }

    sigma_d = math.sqrt(sum_sq)
    d_range_gauss = (d_opt_hot - sigma_d, d_opt_hot + sigma_d)
    d_range_worst = (d_opt_hot - worst_case_sum, d_opt_hot + worst_case_sum)

    # Uncertainty in q_max
    # delta(q) / q approx sqrt((delta(Delta T) / Delta T)^2 + (delta(R) / R)^2)
    delta_delta_T = math.sqrt(delta_T1**2 + delta_T2**2)
    sigma_q = q_max * math.sqrt((delta_delta_T / (T1 - T2))**2 + (0.5 * sigma_d / d_opt_hot)**2)

    return {
        'd_opt_hot': d_opt_hot,
        'd_opt_cold': d_opt_cold,
        'sigma_d': sigma_d,
        'd_range_gauss': d_range_gauss,
        'd_range_worst': d_range_worst,
        'worst_case_sum': worst_case_sum,
        'unc_breakdown': unc_breakdown,
        'q_max': q_max,
        'sigma_q': sigma_q,
        'R_total_opt': R_total_opt,
        'h1': h1,
        'h2': h2,
        'm1': m1,
        'm2': m2
    }

if __name__ == '__main__':
    res = solve_with_uncertainty(T1=45.0, T2=25.0, v1=2.0, v2=1.0)
    print("=== Two-Chamber Pin Fin Error Propagation Test ===")
    print(f"Optimum Hot Chamber Depth d: {res['d_opt_hot']*1000:.3f} mm")
    print(f"Standard Error sigma_d: +/- {res['sigma_d']*1000:.3f} mm (+/- {res['sigma_d']/res['d_opt_hot']*100:.2f}%)")
    print(f"Recommended 1-sigma Range: [{res['d_range_gauss'][0]*1000:.2f} mm, {res['d_range_gauss'][1]*1000:.2f} mm]")
    print(f"Worst-Case Extreme Bounds: [{res['d_range_worst'][0]*1000:.2f} mm, {res['d_range_worst'][1]*1000:.2f} mm]")
    print("\n--- Uncertainty Contributions to d ---")
    for k, v in res['unc_breakdown'].items():
        var_pct = (v['contribution']**2 / (res['sigma_d']**2)) * 100.0 if res['sigma_d'] > 0 else 0
        print(f"  {k:3s}: contribution = {v['contribution']*1000:.4f} mm ({var_pct:.1f}% of variance)")
