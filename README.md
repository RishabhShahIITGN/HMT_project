# Two-Chamber Pin Fin Heat Transfer Solver & Error Propagation

[![GitHub Pages](https://img.shields.io/badge/Live_Demo-GitHub_Pages-blue?style=flat&logo=github)](https://rishabhshahiitgn.github.io/HMT_project/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Field](https://img.shields.io/badge/Discipline-Heat_%26_Mass_Transfer-orange.svg)]()

An interactive engineering web application, thermodynamic solver, and **experimental error propagation framework** for calculating the conjugate heat transfer rate ($q$) through an aluminum pin fin across two forced-convection wind-tunnel chambers for various insertion depths ($d$).

Developed for the **Heat & Mass Transfer (HMT)** laboratory project at the **Indian Institute of Technology Gandhinagar (IITGN)**.

---

## 🎯 Project Objective

Given:
- A cylindrical **Aluminum 6082** pin fin of total length $L = 100\text{ mm}$ and outer diameter $D = 19.52\text{ mm}$.
- An insulating separation layer of thickness $t_{\text{wall}} = 6.0\text{ mm}$ isolating the two chambers ($L_{\text{eff}} = 94.0\text{ mm}$).
- **Hot Chamber**: Steady-state air temperature $T_1$ and micromanometer dynamic pressure $\Delta P_1 \implies$ calculated cross-flow velocity $v_1 = \sqrt{2\Delta P_1/\rho_1}$.
- **Cold Chamber**: Steady-state air temperature $T_2$ and micromanometer dynamic pressure $\Delta P_2 \implies$ calculated cross-flow velocity $v_2 = \sqrt{2\Delta P_2/\rho_2}$.
- **Insertion Depth ($d$)**: User-selected rod exposure inside the hot chamber ($d_{\text{cold}} = L_{\text{eff}} - d$).
- **Experimental Uncertainties**:
  - Thermocouple temperature measurement error: $\pm 2.0^\circ\text{C}$ ($\delta T_1 = \pm 2^\circ\text{C}$, $\delta T_2 = \pm 2^\circ\text{C}$)
  - Digital micromanometer dynamic pressure error: $\pm 5.0\%$ ($\frac{\delta \Delta P}{\Delta P} = 0.05$)
  - Rod positioning/clamping error: $\pm 0.50\text{ mm}$ ($\delta d = \pm 0.50\text{ mm}$)
  - Vernier caliper least count for dimensions: $\pm 0.02\text{ mm}$ ($\delta L = \delta D = \delta t_{\text{wall}} = \pm 0.02\text{ mm}$)

**Primary Deliverable**:
Calculate the **steady-state heat transfer rate through the Aluminum rod ($q$)** for any chosen insertion depth $d$, and perform rigorous **error propagation** via Gauss's Kline-McClintock variance formula to report the **experimental uncertainty $\pm \delta q$** and $1\sigma$ feasible bounds $[q_{\min}, q_{\max}]$.

**Theoretical Benchmark**:
Compare operating performance against the theoretical calculus optimum ($d_{\text{opt}}, q_{\text{max}}$) where $\frac{d R_{\text{total}}}{dd} = 0$.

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

### 7. Experimental Error Propagation on Heat Rate $q$ (Kline-McClintock Method)

The standard uncertainty $\sigma_q$ on the rod heat transfer rate is propagated from all experimental measurements using the Gauss Kline-McClintock formula:

$$\sigma_q = \sqrt{ \sum_{i} \left( \frac{\partial q}{\partial x_i} \delta x_i \right)^2 }$$

where $x_i \in \{T_1, T_2, \Delta P_1, \Delta P_2, d, L, D, t_{\text{wall}}, k\}$.

#### Typical Baseline Uncertainty Budget ($T_1=45^\circ\text{C}, T_2=25^\circ\text{C}, \Delta P_1=2.22\text{ Pa}\,[v_1=2.0\text{ m/s}], \Delta P_2=0.59\text{ Pa}\,[v_2=1.0\text{ m/s}], d=40\text{ mm}$):
| Variable ($x_i$) | Nominal Value | Instrument Error ($\delta x_i$) | Error Contribution ($|c_i|$) | Variance Share (%) |
|---|---|---|---|---|
| **Hot Temp ($T_1$)** | $45.0^\circ\text{C}$ | $\pm 2.0^\circ\text{C}$ (Thermocouple) | $\pm 0.0796\text{ W}$ | **50.4%** |
| **Cold Temp ($T_2$)** | $25.0^\circ\text{C}$ | $\pm 2.0^\circ\text{C}$ (Thermocouple) | $\pm 0.0786\text{ W}$ | **49.2%** |
| **Cold Pressure ($\Delta P_2$)** | $0.59\text{ Pa}$ | $\pm 0.03\text{ Pa}$ ($\pm 5\%$) | $\pm 0.0050\text{ W}$ | **0.2%** |
| **Hot Pressure ($\Delta P_1$)** | $2.22\text{ Pa}$ | $\pm 0.11\text{ Pa}$ ($\pm 5\%$) | $\pm 0.0048\text{ W}$ | **0.2%** |
| **Insertion Depth ($d$)**| $40.0\text{ mm}$ | $\pm 0.50\text{ mm}$ (Positioning) | $\pm 0.0010\text{ W}$ | **< 0.1%** |
| **Rod Diameter ($D$)** | $19.52\text{ mm}$ | $\pm 0.02\text{ mm}$ (Vernier LC) | $\pm 0.0005\text{ W}$ | **< 0.01%** |
| **Rod Length ($L$)** | $100.0\text{ mm}$ | $\pm 0.02\text{ mm}$ (Vernier LC) | $\pm 0.0001\text{ W}$ | **< 0.01%** |
| **Wall Thickness ($t_w$)**| $6.0\text{ mm}$ | $\pm 0.02\text{ mm}$ (Vernier LC) | $\pm 0.0002\text{ W}$ | **< 0.01%** |

#### Key Experimental Findings:
1. **Measured Heat Transfer Rate**: At $d = 40.0\text{ mm}$, $q = 0.791 \pm 0.112\text{ W}$ ($\pm 14.2\%$).
2. **Recommended $1\sigma$ Feasible Range**: $[0.679\text{ W} — 0.903\text{ W}]$.
3. **Comparison to Theoretical Peak**: Operates at $99.6\%$ of theoretical optimum ($q_{\text{max}} = 0.794\text{ W}$ at $d_{\text{opt}} = 42.87\text{ mm}$).
4. **Dominant Uncertainty Source**: Thermocouple uncertainties ($\pm 2^\circ\text{C}$) drive **~99.6%** of the total variance in $q$ because the driving thermal potential $\Delta T = T_1 - T_2 = 20^\circ\text{C}$ carries a compounding $\pm 14\%$ uncertainty.
5. **Robustness to Insertion Positioning**: Even with $\pm 0.5\text{ mm}$ rod clamping error, the positioning contribution to $\delta q$ is minuscule ($< 0.1\%$ variance) due to the flat curvature of $q(d)$ around the optimum.

---

## 💻 Web Application Features

1. **Cold Chamber Distance ($d_{\text{cold}}$) Primary Measurement & Dual Coupled Controls**:
   - Real-time slider and numeric input for measured cold chamber distance $d_{\text{cold}}$ (measured experimentally using a Vernier caliper in the accessible upper cold duct).
   - Bi-directionally synchronized in real-time with the hot chamber exposure slider ($d_{\text{hot}} = L_{\text{eff}} - d_{\text{cold}} = 94 - d_{\text{cold}}$).
   - Quick measured distance presets ($d_c = 74, 54, 47, 29, 14\text{ mm}$) and "Snap Peak" calculus optimal button.
2. **Comprehensive Hero Callout**: Displays nominal $q_{\text{rod}}$, experimental uncertainty $\pm \delta q$, $1\sigma$ range $[q_{\min}, q_{\max}]$, and operating efficiency ratio relative to theoretical peak.
3. **Interactive Scaled 2D SVG Schematic**:
   - Accurately depicts the **Upper Cold Chamber Duct** (flow left-to-right $\rightarrow$) and **Lower Hot Chamber Duct** with heater blower (counter/antiparallel flow right-to-left $\leftarrow$), separated by the $6\text{ mm}$ ceramic insulation partition.
   - Dynamic vertical shifting and real-time thermal gradient transition that follows the physical rod movement across the ceramic partition.
   - Live tip temperatures, airflow streamline vectors, and tolerance bracket callouts.
4. **Interactive Charts (Chart.js)**:
   - $q(d)$ vs $d$ curve across the full insertion spectrum with an animated active operating marker at selected $d$ and shaded uncertainty confidence band.
   - $R_{\text{total}}(d)$ series resistance curve with component breakdown.
   - Axial temperature distribution $T(y)$ from tip to tip.
5. **Full Kline-McClintock Sensitivity Breakdown**: Parameter-by-parameter sensitivity analysis, error contributions, and variance shares.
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
