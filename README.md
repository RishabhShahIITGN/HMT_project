# Two-Chamber Pin Fin Heat Transfer Optimization

[![GitHub Pages](https://img.shields.io/badge/Live_Demo-GitHub_Pages-blue?style=flat&logo=github)](https://rishabhshahiitgn.github.io/HMT_project/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Field](https://img.shields.io/badge/Discipline-Heat_%26_Mass_Transfer-orange.svg)]()

An interactive engineering web application and thermodynamic solver for optimizing the insertion depth ($d$) of an aluminum pin fin spanning between two forced-convection wind-tunnel chambers separated by an insulating partition wall.

Developed for the **Heat & Mass Transfer (HMT)** laboratory project at the **Indian Institute of Technology Gandhinagar (IITGN)**.

---

## 🎯 Project Objective

Given:
- A cylindrical **Aluminum 6082** pin fin of total length $L = 100\text{ mm}$ and outer diameter $D = 19.52\text{ mm}$.
- An insulating separation layer of thickness $t_{wall} = 6.0\text{ mm}$ isolating the two chambers.
- **Hot Chamber**: Steady-state air temperature $T_1$ and cross-flow velocity $v_1$.
- **Cold Chamber**: Steady-state air temperature $T_2$ and cross-flow velocity $v_2$.

**Goal**: Determine the **optimum exposed length $d$ in the hot chamber** ($d_{opt,hot}$) that maximizes the steady-state heat transfer rate ($q_{max}$) from the hot chamber into the cold chamber.

---

## ⚙️ Mathematical Modeling & Derivation

### 1. Geometric Parameters
- Total Rod Length: $L = 100\text{ mm} = 0.100\text{ m}$
- Rod Outer Diameter: $D = 19.52\text{ mm} = 0.01952\text{ m}$
- Partition Thickness: $t_{wall} = 6.0\text{ mm} = 0.006\text{ m}$
- Effective Exposed Convective Length:
  $$L_{eff} = L - t_{wall} = 100 - 6 = 94.0\text{ mm} = 0.094\text{ m}$$
- Cross-Sectional Area:
  $$A_c = \frac{\pi D^2}{4} = 2.993 \times 10^{-4}\text{ m}^2$$
- Perimeter:
  $$P = \pi D = 0.06132\text{ m}$$

---

### 2. Forced Convection: Churchill-Bernstein Correlation
For cross-flow across a circular cylinder, the convection coefficient $h$ is calculated using the Churchill-Bernstein correlation:

$$Re_D = \frac{v D}{\nu}$$

$$Nu_D = 0.3 + \frac{0.62 \cdot Re_D^{1/2} \cdot Pr^{1/3}}{\left[1 + \left(\frac{0.4}{Pr}\right)^{2/3}\right]^{1/4}} \cdot \left[1 + \left(\frac{Re_D}{282000}\right)^{5/8}\right]^{4/5}$$

$$h = \frac{Nu_D \cdot k_f}{D}$$

Fluid properties ($\rho, \mu, \nu, k_f, Pr$) for dry air are evaluated dynamically at each chamber's steady-state temperature using Sutherland's law and temperature-dependent polynomial fits.

---

### 3. Pin Fin Parameters
For each chamber $i \in \{1, 2\}$:
- Fin decay parameter:
  $$m_i = \sqrt{\frac{h_i P}{k A_c}} = \sqrt{\frac{4 h_i}{k D}}$$
- Characteristic fin factor:
  $$M_i = \sqrt{h_i P k A_c}$$

---

### 4. Thermal Resistance Network
The heat flow travels through three thermal resistances in series:
1. **Hot-Side Fin Resistance**:
   $$R_1(d) = \frac{1}{M_1 \tanh(m_1 d)}$$
2. **Separation Wall Axial Conduction Resistance**:
   $$R_{wall} = \frac{t_{wall}}{k A_c}$$
3. **Cold-Side Fin Resistance**:
   $$R_2(L_{eff} - d) = \frac{1}{M_2 \tanh(m_2 (L_{eff} - d))}$$

Total Series Resistance:
$$R_{total}(d) = R_1(d) + R_{wall} + R_2(L_{eff} - d)$$

Heat Transfer Rate:
$$q(d) = \frac{T_1 - T_2}{R_{total}(d)}$$

---

### 5. Calculus Optimization for $d_{opt,hot}$
To maximize $q(d)$, we minimize $R_{total}(d)$ by differentiating with respect to $d$:

$$\frac{d R_{total}}{dd} = -\frac{m_1}{M_1 \sinh^2(m_1 d)} + \frac{m_2}{M_2 \sinh^2(m_2 (L_{eff} - d))} = 0$$

Because $\frac{m_1}{M_1} = \frac{m_2}{M_2} = \frac{1}{k A_c}$, the factors cancel:

$$\sinh(m_1 d) = \sinh(m_2 (L_{eff} - d)) \implies m_1 \cdot d = m_2 \cdot (L_{eff} - d)$$

Solving for $d$ ($d_{opt,hot}$):

$$d_{opt,hot} = \frac{m_2}{m_1 + m_2} L_{eff} = \frac{\sqrt{h_2}}{\sqrt{h_1} + \sqrt{h_2}} L_{eff} = \frac{L_{eff}}{1 + \sqrt{\frac{h_1}{h_2}}}$$

And the complementary length in the cold chamber:

$$d_{opt,cold} = L_{eff} - d_{opt,hot} = \frac{L_{eff}}{1 + \sqrt{\frac{h_2}{h_1}}}$$

---

## 💻 Web Application Features

1. **Live Synchronized Inputs**:
   - $T_1, T_2$: Hot and cold steady-state temperatures (°C).
   - $v_1, v_2$: Hot and cold air velocities (m/s).
   - Sliders and number inputs with instant recalculation.
2. **Hero Result Display**:
   - Prominently showcases the exact optimum $d$ in the hot chamber (in mm and meters).
   - Shows $d_{cold}$, $q_{max}$ (Watts), and minimum thermal resistance ($K/W$).
3. **Interactive 2D Scaled Apparatus Schematic**:
   - Vector SVG cross-section of the two chambers and 6 mm partition wall.
   - Dynamic rod vertical positioning based on $d_{opt,hot}$ and $d_{opt,cold}$.
   - Realistic thermal color gradient along the pin fin.
   - Airflow arrows and dimension callout lines.
4. **Interactive Plots (Chart.js)**:
   - $q(d)$ vs $d$: Parabolic heat transfer curve displaying the optimum peak.
   - $R_{total}(d)$ vs $d$: Series resistance breakdown showing the resistance minimum.
   - $T(y)$ Profile: Axial temperature distribution along the rod from hot tip to cold tip.
5. **Full Thermodynamic Summary Table**:
   - Live parameter listing matching laboratory report standards (Re, Nu, h, m, M, R, etc.).
6. **Zero-Build Architecture**:
   - Built with pure HTML5, Tailwind CSS, Vanilla JS, KaTeX, and Chart.js.
   - Hosted effortlessly on GitHub Pages without bundler dependencies.

---

## 🚀 Running Locally

Clone the repository and open `index.html` in any modern web browser:

```bash
git clone https://github.com/RishabhShahIITGN/HMT_project.git
cd HMT_project
python3 -m http.server 8000
```
Open `http://localhost:8000` in your browser.

Alternatively, run the standalone Python solver for verification:
```bash
python3 simulation.py
```

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
