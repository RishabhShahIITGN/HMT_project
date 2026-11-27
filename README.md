# Two-Chamber Pin Fin Heat Transfer Optimization & Error Propagation

[![GitHub Pages](https://img.shields.io/badge/Live_Demo-GitHub_Pages-blue?style=flat&logo=github)](https://rishabhshahiitgn.github.io/HMT_project/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Field](https://img.shields.io/badge/Discipline-Heat_%26_Mass_Transfer-orange.svg)]()

An interactive engineering web application, thermodynamic solver, and **experimental error propagation framework** for optimizing the insertion depth ($d$) of an aluminum pin fin spanning between two forced-convection wind-tunnel chambers separated by an insulating partition wall.

Developed for the **Heat & Mass Transfer (HMT)** laboratory project at the **Indian Institute of Technology Gandhinagar (IITGN)**.

---

## 🎯 Project Objective

Given:
- A cylindrical **Aluminum 6082** pin fin of total length $L = 100\text{ mm}$ and outer diameter $D = 19.52\text{ mm}$.
- An insulating separation layer of thickness $t_{\text{wall}} = 6.0\text{ mm}$ isolating the two chambers.
- **Hot Chamber**: Steady-state air temperature $T_1$ and cross-flow velocity $v_1$.
- **Cold Chamber**: Steady-state air temperature $T_2$ and cross-flow velocity $v_2$.
- **Experimental Uncertainties**:
  - Thermocouple temperature measurement error: $\pm 2.0^\circ\text{C}$ ($\delta T_1 = \pm 2^\circ\text{C}$, $\delta T_2 = \pm 2^\circ\text{C}$)
  - Anemometer air velocity measurement error: $\pm 5.0\%$ ($\frac{\delta v}{v} = 0.05$)
  - Vernier caliper least count for dimensions: $\pm 0.02\text{ mm}$ ($\delta L = \delta D = \delta t_{\text{wall}} = \pm 0.02\text{ mm}$)

**Goals**:
1. Determine the **optimum exposed length $d$ in the hot chamber** ($d_{\text{opt,hot}}$) that maximizes the steady-state heat transfer rate ($q_{\text{max}}$).
2. Perform rigorous **error propagation** via Gauss's Kline-McClintock variance formula to report the **experimental uncertainty $\pm \delta d$** and the resulting **feasible tolerance range $[d_{\min}, d_{\max}]$**.

---

## ⚙️ Mathematical Modeling & Derivations

### 1. Geometric Parameters
- Total Rod Length: $L = 100\text{ mm} = 0.100\text{ m}$
- Rod Outer Diameter: $D = 19.52\text{ mm} = 0.01952\text{ m}$
- Partition Thickness: $t_{\text{wall}} = 6.0\text{ mm} = 0.006\text{ m}$
- Effective Exposed Convective Length:
  $$L_{\text{eff}} = L - t_{\text{wall}} = 100 - 6 = 94.0\text{ mm} = 0.094\text{ m}$$
- Cross-Sectional Area:
  $$A_c = \frac{\pi D^2}{4} = 2.993 \times 10^{-4}\text{ m}^2$$
- Perimeter:
  $$P = \pi D = 0.06132\text{ m}$$

---

### 2. Flow Aerodynamics & Dynamic Pressure Measurement
Chamber air velocities are measured experimentally using a **digital micromanometer** connected to a pitot probe:
- Ideal Gas Air Density at bulk chamber temperature $T_i$ and atmospheric pressure $P_{\text{atm}} = 101.325\text{ kPa}$:
  $$\rho_i = \frac{P_{\text{atm}}}{R_{\text{spec}} \cdot (T_i + 273.15)}, \quad R_{\text{spec}} = 287.05\text{ J/(kg}\cdot\text{K)}$$
- Bernoulli Dynamic Pressure to Velocity:
  $$v_i = \sqrt{\frac{2 \, \Delta P_i}{\rho_i}}$$

---

### 3. Forced Convection: Churchill-Bernstein Correlation
For external cross-flow over a circular cylinder, the convection coefficient $h$ is calculated from the Churchill-Bernstein correlation:

$$Re_D = \frac{v D}{\nu}$$

$$Nu_D = 0.3 + \frac{0.62 \cdot Re_D^{1/2} \cdot Pr^{1/3}}{\left[1 + \left(\frac{0.4}{Pr}\right)^{2/3}\right]^{1/4}} \cdot \left[1 + \left(\frac{Re_D}{282000}\right)^{5/8}\right]^{4/5}$$

$$h = \frac{Nu_D \cdot k_f}{D}$$

Fluid thermophysical properties ($\rho, \mu, \nu, k_f, Pr$) for dry air are evaluated dynamically at each chamber's steady-state temperature using Sutherland's law and temperature polynomial fits.

---

### 4. Pin Fin Parameters & Series Thermal Resistance
For each chamber $i \in \{1, 2\}$:
- Fin decay parameter:
  $$m_i = \sqrt{\frac{h_i P}{k A_c}} = \sqrt{\frac{4 h_i}{k D}}$$
- Characteristic fin factor:
  $$M_i = \sqrt{h_i P k A_c}$$

Heat travels through three thermal resistances in series:
$$R_{\text{total}}(d) = R_1(d) + R_{\text{wall}} + R_2(L_{\text{eff}} - d) = \frac{1}{M_1 \tanh(m_1 d)} + \frac{t_{\text{wall}}}{k A_c} + \frac{1}{M_2 \tanh(m_2 (L_{\text{eff}} - d))}$$

---

### 5. Calculus Optimization for $d_{\text{opt,hot}}$
Setting $\frac{d R_{\text{total}}}{dd} = 0$:

$$\sinh(m_1 d) = \sinh(m_2 (L_{\text{eff}} - d)) \implies m_1 \cdot d = m_2 \cdot (L_{\text{eff}} - d)$$

Solving directly for $d_{\text{opt,hot}}$:

$$d_{\text{opt,hot}} = \frac{m_2}{m_1 + m_2} L_{\text{eff}} = \frac{\sqrt{h_2}}{\sqrt{h_1} + \sqrt{h_2}} L_{\text{eff}} = \frac{L_{\text{eff}}}{1 + \sqrt{\frac{h_1}{h_2}}}$$

Complementary cold-chamber length:
$$d_{\text{opt,cold}} = L_{\text{eff}} - d_{\text{opt,hot}} = \frac{L_{\text{eff}}}{1 + \sqrt{\frac{h_2}{h_1}}}$$

---

### 6. Heat Transfer Rates: Rod Transfer vs. Heater Duty
- **Maximum Pin-Fin Heat Transfer Rate ($q_{\text{rod}}$)**:
  $$q_{\text{rod,max}} = \frac{T_1 - T_2}{R_{\text{total}}(d_{\text{opt}})} \approx 0.795\text{ W}$$
  This is the physical objective being maximized through insertion length tuning.
- **Air Sensible Heating Duty ($\dot{Q}_{\text{air}}$)**:
  $$\dot{Q}_{\text{air}} = \dot{m} C_p (T_1 - T_{\text{ambient}}) = \rho_1 A_{\text{duct}} v_1 C_p (T_1 - T_{\text{ambient}}) \approx 500\text{--}650\text{ W}$$
  This represents the gross electric power supplied by the room heater to maintain elevated airflow temperature.

---

### 7. Experimental Error Propagation (Kline-McClintock Method)

The standard uncertainty $\sigma_d$ is propagated from all experimental variables using the Gauss error formula:

$$\sigma_d = \sqrt{ \sum_{i} \left( \frac{\partial d}{\partial x_i} \delta x_i \right)^2 }$$

where $x_i \in \{T_1, T_2, v_1, v_2, L, D, t_{\text{wall}}\}$.

#### Typical Baseline Uncertainty Budget ($T_1=45^\circ\text{C}, T_2=25^\circ\text{C}, v_1=2\text{ m/s}, v_2=1\text{ m/s}$):
| Variable ($x_i$) | Nominal Value | Instrument Error ($\delta x_i$) | Error Contribution ($|c_i|$) | Variance Share (%) |
|---|---|---|---|---|
| **Hot Velocity ($v_1$)** | $2.0\text{ m/s}$ | $\pm 0.10\text{ m/s}$ ($\pm 5\%$) | $\pm 0.301\text{ mm}$ | **50.8%** |
| **Cold Velocity ($v_2$)** | $1.0\text{ m/s}$ | $\pm 0.05\text{ m/s}$ ($\pm 5\%$) | $\pm 0.296\text{ mm}$ | **49.1%** |
| **Rod Length ($L$)** | $100.0\text{ mm}$ | $\pm 0.02\text{ mm}$ (Vernier LC) | $\pm 0.009\text{ mm}$ | **0.05%** |
| **Wall Thickness ($t_{\text{wall}}$)** | $6.0\text{ mm}$ | $\pm 0.02\text{ mm}$ (Vernier LC) | $\pm 0.009\text{ mm}$ | **0.05%** |
| **Hot Temp ($T_1$)** | $45.0^\circ\text{C}$ | $\pm 2.0^\circ\text{C}$ (Thermocouple) | $\pm 0.005\text{ mm}$ | **0.01%** |
| **Cold Temp ($T_2$)** | $25.0^\circ\text{C}$ | $\pm 2.0^\circ\text{C}$ (Thermocouple) | $\pm 0.004\text{ mm}$ | **0.01%** |
| **Diameter ($D$)** | $19.52\text{ mm}$ | $\pm 0.02\text{ mm}$ (Vernier LC) | $\pm 0.0001\text{ mm}$ | **< 0.01%** |

#### Key Experimental Findings:
1. **Optimum Insertion Length**: $d = 42.88 \pm 0.42\text{ mm}$ ($\pm 0.99\%$).
2. **Recommended $1\sigma$ Range**: $[42.46\text{ mm} — 43.31\text{ mm}]$.
3. **Worst-Case Conservative Bounds**: $[42.26\text{ mm} — 43.51\text{ mm}]$.
4. **Dominant Source of Uncertainty**: Air velocity measurements contribute **~99.9%** of the total variance in $d$, because $d$ is governed by $\sqrt{h_1 / h_2} \propto (v_1 / v_2)^{0.25}$.
5. **Temperature Influence**: Thermocouple errors cancel out in the ratio $\sqrt{h_1 / h_2}$, but propagate directly into the overall driving potential $\Delta T = T_1 - T_2$, giving an uncertainty of $\pm 14.1\%$ in the maximum heat transfer rate ($q_{\text{max}} = 0.795 \pm 0.112\text{ W}$).

---

## 💻 Web Application Features

1. **Live Synchronized Controls**: Real-time sliders and number boxes for temperatures, air velocities, and instrument error tolerances.
2. **Comprehensive Hero Callout**: Displays nominal $d$, $\pm \delta d$, standard range $[d_{\min}, d_{\max}]$, and worst-case bounds.
3. **Interactive Scaled 2D SVG Schematic**: Displays the hot duct, 6 mm separation wall, and cold duct, with dynamic vertical shifting of the pin fin and visual tolerance band indicators.
4. **Interactive Charts (Chart.js)**:
   - $q(d)$ vs $d$ with shaded uncertainty confidence band.
   - $R_{\text{total}}(d)$ series resistance curve.
   - Axial temperature distribution $T(y)$ from tip to tip.
5. **Full Uncertainty Budget & Parameter Table**: Parameter-by-parameter sensitivity analysis and variance breakdown.
6. **Print / Lab Report Generator**: One-click print styling for reports.

---

## 🚀 Running Locally

```bash
git clone https://github.com/RishabhShahIITGN/HMT_project.git
cd HMT_project
python3 -m http.server 8000
```
Open `http://localhost:8000` in your web browser.

Or run the offline Python validation solver:
```bash
python3 simulation.py
```

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
