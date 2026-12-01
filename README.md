# Depth-Wise Heat Transfer Through a Two-Chamber Aluminum Pin Fin

[![GitHub Pages](https://img.shields.io/badge/Live_Demo-GitHub_Pages-blue?style=flat&logo=github)](https://rishabhshahiitgn.github.io/HMT_project/)
[![Final Report](https://img.shields.io/badge/Final_Report-hmt__project.pdf-red?style=flat&logo=adobeacrobatreader)](hmt_project.pdf)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Course](https://img.shields.io/badge/IITGN-ME_334_Heat_%26_Mass_Transfer-orange.svg)]()

An experimental study, 1D conjugate analytical solver, ANSYS Fluent CHT validation, and **Kline–McClintock uncertainty analysis** for depth-wise heat transfer through an **Al 6082** pin fin spanning two counter-flow forced-convection chambers.

Developed for **ME 334: Heat and Mass Transfer (Group 3)** at the **Indian Institute of Technology Gandhinagar (IITGN)**.

---

## 👥 Project Team (Group 3)

| Name | Roll Number |
|---|---|
| Dhrumil Pareshbhai Bhutaiya | `24110075` |
| Dev Kaushik Panchal | `24110101` |
| Rishabh Analbhai Shah | `24110327` |
| Shubham Anilkumar Chandak | `24110335` |
| Abhishek Prashant Tagalpallewar | `24110364` |
| Siddhantkumar Vinay Thute | `24110373` |

---

## 📄 Final Report & Project Deliverables

- **Final Paper / Report**: [`hmt_project.pdf`](hmt_project.pdf)
- **Interactive Web Solver & Visualizer**: [https://rishabhshahiitgn.github.io/HMT_project/](https://rishabhshahiitgn.github.io/HMT_project/)
- **Presentation Deck**: [`HMT_Project_Presentation.pptx`](HMT_Project_Presentation.pptx) (generated via [`create_presentation.py`](create_presentation.py))
- **Python Analytical & Uncertainty Solver**: [`simulation.py`](simulation.py)
- **Micromanometer Velocity Workbook**: [`Air_Velocity_Micromanometer_Calculator.xlsx`](Air_Velocity_Micromanometer_Calculator.xlsx)

---

## 🎯 Objective & Experimental Framing

- **Apparatus**: Two stacked acrylic ducts driven by independent 12 V DC fans in **antiparallel (counter-flow)** configuration (Cold chamber **UP**, Hot chamber **DOWN** heated by an external 1200 W room heater), separated by a $6.0\text{ mm}$ ceramic blanket partition.
- **Pin Fin Specimen**: Solid **Al 6082** rod ($L = 100.0\text{ mm}$, $D = 19.52\text{ mm}$, $L_e = L - t = 94.0\text{ mm}$, $k_s = 170\text{ W/(m}\cdot\text{K)}$).
- **Reframed Objective**: Because the heater operates open-loop without closed-loop temperature control, $T_1$ and $T_2$ settle to slightly different steady-state temperatures at each depth. Accordingly, the fan velocities ($V_1, V_2$, via Pitot micromanometer dynamic pressures $\Delta p_1, \Delta p_2$) and insertion depth ($d$) are the controlled inputs, steady-state air temperatures ($T_1, T_2$) are measured with K-type thermocouples + MAX6675 + Arduino, and the **heat transfer rate ($q$)** and **overall conductance ($G = q / (T_1 - T_2)$)** are evaluated and compared against ANSYS Fluent 2026 R1.

---

## 📊 Key Results (from [`hmt_project.pdf`](hmt_project.pdf))

### 1. Tested Benchmark Point ($d = 61.0\text{ mm}$ hot, $d_{\text{cold}} = 33.0\text{ mm}$ cold)
- **Steady-State Air Temperatures**: $T_1 = 74.0^\circ\text{C}$, $T_2 = 31.0^\circ\text{C}$ ($\Delta T = 43.0\text{ K}$; steady state reached in $\sim 30\text{ min}$, rod lumped time constant $\tau \approx 554\text{ s} \approx 9.2\text{ min}$)
- **Micromanometer & Velocities**: $\Delta p_1 = 0.40\text{ Pa} \implies V_1 = 0.887\text{ m/s}$, $\Delta p_2 = 0.50\text{ Pa} \implies V_2 = 0.928\text{ m/s}$
- **1D Conjugate Fin Model**: $R_{\text{tot}} = 34.05\text{ K/W}$ ($R_1 = 12.30$, $R_w = 0.118$, $R_2 = 21.63\text{ K/W}$) $\implies$ **$q = 1.263 \pm 0.096\text{ W}$** ($\pm 7.6\%$), **$G = 0.0294\text{ W/K}$**
- **ANSYS Fluent 2026 R1 CHT**: **$q_{\text{CFD}} = 1.516\text{ W}$** (+16.7% higher due to duct blockage accelerating local velocity, resolved front-stagnation convection, and exposed hot tip)

### 2. Experimental Depth Sweep (Table 5)
| $d$ (mm) | $l_c$ (mm) | $T_1$ ($^\circ\text{C}$) | $T_2$ ($^\circ\text{C}$) | $\Delta p_1 / \Delta p_2$ (Pa) | $V_1 / V_2$ (m/s) | $q \pm \delta q$ (W) | $G$ (W/K) |
|---:|---:|---:|---:|:---:|:---:|:---:|---:|
| 25.0 | 69.0 | 74.75 | 31.25 | 0.37 / 0.46 | 0.85 / 0.89 | 1.068 ± 0.089 | 0.0245 |
| 35.0 | 59.0 | 72.00 | 30.50 | 0.36 / 0.46 | 0.84 / 0.89 | 1.211 ± 0.101 | 0.0292 |
| 45.0 | 49.0 | 75.00 | 31.25 | 0.40 / 0.50 | 0.89 / 0.93 | 1.400 ± 0.106 | 0.0320 |
| 53.0 | 41.0 | 75.50 | 30.50 | 0.40 / 0.51 | 0.89 / 0.94 | 1.426 ± 0.105 | 0.0317 |
| **61.0** | **33.0** | **74.00** | **31.00** | **0.40 / 0.50** | **0.89 / 0.93** | **1.263 ± 0.096** | **0.0294** |
| 70.0 | 24.0 | 71.00 | 32.00 | 0.33 / 0.47 | 0.80 / 0.90 | 0.939 ± 0.079 | 0.0241 |
| 80.0 | 14.0 | 71.75 | 30.25 | 0.44 / 0.48 | 0.93 / 0.91 | 0.684 ± 0.055 | 0.0165 |

### 3. Experimental Uncertainty Budget at $d = 61\text{ mm}$ (Table 8, $\delta q = 0.096\text{ W}$ / $7.6\%$)
- **Thermocouples ($\delta T_1 = \delta T_2 = \pm 2\text{ K}$)**: $74.2\%$ of total variance ($38.0\%$ from $T_1$, $36.2\%$ from $T_2$)
- **Micromanometer ($\delta \Delta p_1 = \delta \Delta p_2 = \pm 0.1\text{ Pa}$)**: $25.8\%$ of total variance ($17.5\%$ from $\Delta p_2$, $8.3\%$ from $\Delta p_1$)
- **Geometry & Conductivity ($\delta L = \delta D = \delta t = \delta d = 0.02\text{ mm}$, $\delta k_s = 2.9\text{ W/m}\cdot\text{K}$)**: $< 0.1\%$ combined

---

## 💻 Web Application Features ([`index.html`](index.html))

1. **Two-Way Coupled Exposure Sliders**: Primary measured **Cold Chamber Distance ($d_{\text{cold}}$)** and derived **Hot Chamber Exposure ($d_{\text{hot}} = 94 - d_{\text{cold}}$)** synchronized in real time.
2. **Micromanometer Pressure $\Delta P \to v$ Conversion**: Accepts Pitot differential pressures ($\Delta P_1, \Delta P_2$) and computes temperature-corrected densities and cross-flow velocities.
3. **One-Click Experimental Replay**: Includes the **Final Report Experiment ($d=61\text{ mm}$)** preset and clickable **Load** buttons for every run in Table 5, alongside ANSYS Fluent comparison cards.
4. **Interactive Scaled 2D SVG Apparatus Schematic**: Dynamically shifts the pin fin vertically, updates the wall thermal gradient boundary, and visualizes antiparallel flow directions (**Cold UP $\rightarrow$**, **Hot DOWN $\leftarrow$**).
5. **Interactive Plots & Sensitivity Table**: Chart.js curves for $q(d)$, $R_{\text{total}}(d)$, and axial $T(y)$, plus live Kline–McClintock variance shares and KaTeX governing derivations.

---

## 🚀 Running Locally

```bash
git clone https://github.com/RishabhShahIITGN/HMT_project.git
cd HMT_project
python3 -m http.server 8000
```
Open `http://localhost:8000` in your browser, or run the analytical Python validation script:
```bash
python3 simulation.py
```

---

## 📁 Repository Structure

```text
HMT_project/
├── hmt_project.pdf                           # Final IEEE-format ME 334 project report
├── index.html                                # Interactive web solver & schematic (GitHub Pages)
├── simulation.py                             # Python analytical, sweep & uncertainty solver
├── Air_Velocity_Micromanometer_Calculator.xlsx # Pitot-pressure velocity spreadsheet
├── HMT_Project_Presentation.pptx             # Project presentation slides
├── create_presentation.py                    # Script generating HMT_Project_Presentation.pptx
├── apparatus_reference.png                   # Apparatus reference diagram
├── LICENSE                                   # MIT License
└── README.md                                 # Project documentation
```

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).
