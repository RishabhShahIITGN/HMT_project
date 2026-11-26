import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5) # 16:9 widescreen layout

    # Color Palette
    DARK_BG = RGBColor(15, 23, 42)     # #0F172A (Navy slate)
    LIGHT_BG = RGBColor(248, 250, 252) # #F8FAFC
    CARD_BG = RGBColor(255, 255, 255)
    BORDER_COLOR = RGBColor(226, 232, 240)
    PRIMARY_COLOR = RGBColor(2, 132, 199) # Sky blue
    HOT_COLOR = RGBColor(225, 29, 72)     # Rose/Crimson
    GOLD_COLOR = RGBColor(217, 119, 6)    # Amber/Gold
    TEXT_DARK = RGBColor(30, 41, 59)
    TEXT_MUTED = RGBColor(100, 116, 139)

    blank_layout = prs.slide_layouts[6]

    def set_slide_background(slide, color):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_header(slide, title_text, category_text="HMT LAB PROJECT | IIT GANDHINAGAR"):
        # Header banner
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.1))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = category_text.upper()
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = PRIMARY_COLOR

        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.size = Pt(24)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_DARK

    # ----------------------------------------------------
    # SLIDE 1: Title Slide (Dark Theme)
    # ----------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1, DARK_BG)

    # Accent decorative bar
    bar = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.2), Inches(1.5), Inches(0.15), Inches(4.5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = PRIMARY_COLOR
    bar.line.color.rgb = PRIMARY_COLOR

    title_box = slide1.shapes.add_textbox(Inches(1.6), Inches(1.5), Inches(10.5), Inches(4.5))
    tf1 = title_box.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "TWO-CHAMBER PIN FIN HEAT TRANSFER"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    p_sub = tf1.add_paragraph()
    p_sub.text = "Optimization of Hot-Chamber Insertion Depth (d) & Experimental Error Propagation"
    p_sub.font.size = Pt(20)
    p_sub.font.bold = True
    p_sub.font.color.rgb = GOLD_COLOR

    p_desc = tf1.add_paragraph()
    p_desc.text = "\nHeat & Mass Transfer (HMT) Laboratory Project\nIndian Institute of Technology Gandhinagar (IITGN)"
    p_desc.font.size = Pt(14)
    p_desc.font.color.rgb = RGBColor(203, 213, 225)

    p_meta = tf1.add_paragraph()
    p_meta.text = "\nApparatus: Dual Acrylic Wind Tunnels | Ceramic Blanket Insulation | Digital Micromanometer | Arduino DAQ"
    p_meta.font.size = Pt(12)
    p_meta.font.color.rgb = PRIMARY_COLOR

    slide1.notes_slide.notes_text_frame.text = (
        "Good morning respected professors. Welcome to our presentation on the Two-Chamber Pin Fin Heat Transfer experiment. "
        "We are investigating the optimal insertion depth of an aluminum pin fin spanning between a lower heated wind tunnel "
        "and an upper cooling wind tunnel separated by a ceramic blanket partition wall."
    )

    # ----------------------------------------------------
    # SLIDE 2: Point 1 - Objective of the Project
    # ----------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide2, LIGHT_BG)
    add_header(slide2, "1. Objective of the Project", "POINT 1 OF 6 | CORE RESEARCH GOALS")

    # Left Card: Primary Goal
    box_l = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    box_l.fill.solid()
    box_l.fill.fore_color.rgb = CARD_BG
    box_l.line.color.rgb = BORDER_COLOR
    tf_l = box_l.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_top = tf_l.margin_right = tf_l.margin_bottom = Inches(0.3)

    p = tf_l.paragraphs[0]
    p.text = "🎯 Primary Engineering Objective"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = HOT_COLOR

    items_l = [
        ("Determine Optimal Insertion Depth (d):", "Find the exact vertical position d of a 100 mm Aluminum 6082 rod (D = 19.52 mm) in the hot chamber to maximize cross-chamber heat throughput (q_max)."),
        ("Conjugate Heat Transfer Balance:", "Simultaneously couple forced convection in both chambers with 1D axial conduction through the rod and the 6 mm ceramic blanket partition."),
        ("Thermal Impedance Matching:", "Prove mathematically and experimentally that maximizing heat flow requires balancing hot-side absorption resistance with cold-side rejection resistance: m₁·d = m₂·d_cold.")
    ]
    for title, desc in items_l:
        p1 = tf_l.add_paragraph()
        p1.text = f"\n• {title} "
        p1.font.bold = True
        p1.font.size = Pt(12)
        p1.font.color.rgb = TEXT_DARK
        p2 = tf_l.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_MUTED

    # Right Card: Methodology & Deliverables
    box_r = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2))
    box_r.fill.solid()
    box_r.fill.fore_color.rgb = CARD_BG
    box_r.line.color.rgb = BORDER_COLOR
    tf_r = box_r.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_top = tf_r.margin_right = tf_r.margin_bottom = Inches(0.3)

    p = tf_r.paragraphs[0]
    p.text = "🔬 Specific Project Deliverables"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_COLOR

    items_r = [
        ("Governing Convection Model:", "Use Churchill-Bernstein correlation to predict forced convection coefficients h₁ (hot) and h₂ (cold) from digital micromanometer velocity measurements."),
        ("Experimental Rigor & Uncertainty Budget:", "Propagate measurement uncertainties (thermocouple ±2°C, velocity ±5%, Vernier least count ±0.02 mm) using Kline-McClintock method to define confidence range [d_min, d_max]."),
        ("Interactive Web Application Deployment:", "Develop and deploy an open-source web calculator (hosted on GitHub Pages) allowing real-time input adjustments, dynamic SVG schematic display, and performance curve plotting.")
    ]
    for title, desc in items_r:
        p1 = tf_r.add_paragraph()
        p1.text = f"\n• {title} "
        p1.font.bold = True
        p1.font.size = Pt(12)
        p1.font.color.rgb = TEXT_DARK
        p2 = tf_r.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = TEXT_MUTED

    slide2.notes_slide.notes_text_frame.text = (
        "The primary objective is optimizing the insertion depth d of the 100 mm aluminum rod across the 6 mm ceramic blanket partition. "
        "A 50/50 split is not optimal because velocity and temperature differ between the chambers. "
        "We also formulated a complete uncertainty budget and deployed an interactive web app."
    )

    # ----------------------------------------------------
    # SLIDE 3: Industrial Motivation & Real-Life Applications
    # ----------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide3, LIGHT_BG)
    add_header(slide3, "Real-Life Engineering Significance", "PRACTICAL PURPOSE | INDUSTRIAL APPLICATIONS")

    apps = [
        ("EV Battery Pack Thermal Management", "Lithium-ion cells operate in hermetically sealed battery enclosures (IP67) to prevent moisture and fire hazards. Conductive pin fins transfer heat across the casing into the underbody cooling duct without fluid cross-mixing.", HOT_COLOR),
        ("Outdoor 5G Telecom & Radar Cabinets", "5G transceivers generate dense heat in weatherproof, dust-tight sealed boxes. Heat-pipe pins conduct heat across insulated partition bulkheads into the ambient forced-air loop.", PRIMARY_COLOR),
        ("HVAC Energy Recovery Ventilators (ERV)", "Contaminated warm exhaust air from hospitals or chemical labs transfers thermal energy to incoming fresh clean air across a sealed partition matrix without cross-contamination.", GOLD_COLOR)
    ]

    for i, (title, desc, accent) in enumerate(apps):
        y_pos = Inches(1.6 + i * 1.75)
        card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y_pos, Inches(11.7), Inches(1.55))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = BORDER_COLOR
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.25)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = accent

        p_body = tf.add_paragraph()
        p_body.text = desc
        p_body.font.size = Pt(11.5)
        p_body.font.color.rgb = TEXT_DARK

    slide3.notes_slide.notes_text_frame.text = (
        "In real life, this setup models hermetically sealed thermal feedthroughs. For example, in EV battery packs, you cannot blow "
        "ambient road air directly onto lithium cells due to dust and moisture. Pin fins act as solid-state thermal bridges across the casing."
    )

    # ----------------------------------------------------
    # SLIDE 4: Point 2 - Process Design & Governing Physics
    # ----------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4, LIGHT_BG)
    add_header(slide4, "2. Process Design & Thermodynamic Architecture", "POINT 2 OF 6 | FIRST-PRINCIPLES TRANSPORT PHENOMENA")

    # Step 1: Flowsheet
    card1 = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(3.7), Inches(5.2))
    card1.fill.solid()
    card1.fill.fore_color.rgb = CARD_BG
    card1.line.color.rgb = BORDER_COLOR
    tf1 = card1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = Inches(0.25)

    p = tf1.paragraphs[0]
    p.text = "1. Process Flow Architecture"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_COLOR

    p_body = tf1.add_paragraph()
    p_body.text = (
        "\n• Lower Hot Chamber:\n"
        "  Ambient air drawn by 12V DC fan → Heated by electrical room heater → "
        "Steady-state hot stream (T₁, v₁) → Convective absorption over exposed length d.\n\n"
        "• 6 mm Ceramic Partition:\n"
        "  1D axial conduction through embedded rod segment. Low-k blanket prevents direct air leakage.\n\n"
        "• Upper Cold Chamber:\n"
        "  Separate fan drives ambient air (T₂, v₂) → Convective heat rejection over exposed length (Leff - d)."
    )
    p_body.font.size = Pt(11)
    p_body.font.color.rgb = TEXT_DARK

    # Step 2: Convection correlation
    card2 = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.6), Inches(3.7), Inches(5.2))
    card2.fill.solid()
    card2.fill.fore_color.rgb = CARD_BG
    card2.line.color.rgb = BORDER_COLOR
    tf2 = card2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = Inches(0.25)

    p = tf2.paragraphs[0]
    p.text = "2. Fluid & Thermal Modeling"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = HOT_COLOR

    p_body = tf2.add_paragraph()
    p_body.text = (
        "\n• Air Thermophysical Properties:\n"
        "  Evaluated dynamically at T₁ and T₂ using Sutherland's law for viscosity μ(T) and conductivity kf(T).\n\n"
        "• Dynamic Pressure to Velocity:\n"
        "  v = √(2·ΔP / ρ) from digital micromanometer.\n\n"
        "• Churchill-Bernstein Cylinder Correlation:\n"
        "  Re_D = (v · D) / ν\n"
        "  Nu_D = 0.3 + [0.62 Re^(1/2) Pr^(1/3)] / [1 + (0.4/Pr)^(2/3)]^(1/4) × [1 + (Re/282000)^(5/8)]^(4/5)\n\n"
        "• Heat Transfer Coeff:\n"
        "  h = (Nu_D · k_f) / D"
    )
    p_body.font.size = Pt(11)
    p_body.font.color.rgb = TEXT_DARK

    # Step 3: Biot check & Fin param
    card3 = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(1.6), Inches(3.7), Inches(5.2))
    card3.fill.solid()
    card3.fill.fore_color.rgb = CARD_BG
    card3.line.color.rgb = BORDER_COLOR
    tf3 = card3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = Inches(0.25)

    p = tf3.paragraphs[0]
    p.text = "3. Fin Parameters & Proof"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = GOLD_COLOR

    p_body = tf3.add_paragraph()
    p_body.text = (
        "\n• Biot Number Justification:\n"
        "  Bi = h·(D/4) / k_Al\n"
        "  Bi ≈ (34 · 0.00488) / 170 ≈ 0.00098 ≪ 0.1\n"
        "  Radial temperature gradients are <0.1%, rigorously justifying the 1D axial fin model.\n\n"
        "• Fin Parameters:\n"
        "  m_i = √[ (4·h_i) / (k_Al · D) ]\n"
        "  M_i = √(h_i · P · k_Al · A_c)\n\n"
        "• Wall Conduction Resistance:\n"
        "  R_wall = t_wall / (k_Al · A_c) = 0.118 K/W"
    )
    p_body.font.size = Pt(11)
    p_body.font.color.rgb = TEXT_DARK

    slide4.notes_slide.notes_text_frame.text = (
        "Process design links the First Law energy balance to transport rates. Velocity is measured via micromanometer "
        "and converted to Reynolds and Nusselt numbers using Churchill-Bernstein. We checked the transverse Biot number: "
        "Bi is 0.001, which is two orders of magnitude smaller than 0.1, proving a 1D axial formulation is valid."
    )

    # ----------------------------------------------------
    # SLIDE 5: Mathematical Optimization Proof
    # ----------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide5, LIGHT_BG)
    add_header(slide5, "Analytical Optimization: Derivation of Optimum 'd'", "CALCULUS MINIMIZATION OF THERMAL RESISTANCE")

    box_deriv = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(11.7), Inches(5.2))
    box_deriv.fill.solid()
    box_deriv.fill.fore_color.rgb = CARD_BG
    box_deriv.line.color.rgb = BORDER_COLOR
    tf_d = box_deriv.text_frame
    tf_d.word_wrap = True
    tf_d.margin_left = tf_d.margin_top = tf_d.margin_right = tf_d.margin_bottom = Inches(0.3)

    p = tf_d.paragraphs[0]
    p.text = "Step-by-Step Mathematical Derivation"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_COLOR

    p_d = tf_d.add_paragraph()
    p_d.text = (
        "\n1. Series Thermal Resistance Network Formulation:\n"
        "   Treating pin fin ends as adiabatic tips, the series resistances between hot fluid (T₁) and cold fluid (T₂) are:\n"
        "   R_total(d) = R_hot(d) + R_wall + R_cold(Leff - d) = 1 / [M₁ · tanh(m₁·d)] + t_wall / (k·Ac) + 1 / [M₂ · tanh(m₂·(Leff - d))]\n\n"
        "2. Maximizing Heat Flow via Calculus Minimization:\n"
        "   To maximize q(d) = (T₁ - T₂) / R_total(d), we minimize R_total by taking d(R_total)/dd = 0:\n"
        "   d/dd [ 1 / (M₁·tanh(m₁·d)) + R_wall + 1 / (M₂·tanh(m₂·(Leff - d))) ] = 0\n"
        "   - m₁ / [ M₁ · sinh²(m₁·d) ] + m₂ / [ M₂ · sinh²(m₂·(Leff - d)) ] = 0\n\n"
        "3. Identity Cancellation & Equating Hyperbolic Arguments:\n"
        "   Because m₁ / M₁ = m₂ / M₂ = 1 / (k · Ac), the leading coefficients cancel identically:\n"
        "   sinh(m₁ · d) = sinh(m₂ · (Leff - d))  ==>  m₁ · d = m₂ · (Leff - d)\n\n"
        "4. Exact Closed-Form Solutions for Optimal Lengths:\n"
        "   d_opt,hot = [ m₂ / (m₁ + m₂) ] · Leff = Leff / [ 1 + √(h₁ / h₂) ]\n"
        "   d_opt,cold = Leff - d_opt,hot = Leff / [ 1 + √(h₂ / h₁) ]"
    )
    p_d.font.size = Pt(12)
    p_d.font.color.rgb = TEXT_DARK

    slide5.notes_slide.notes_text_frame.text = (
        "Here is the core mathematical derivation: to maximize q, we minimize R_total. "
        "Differentiating 1/tanh yields -csch^2. Since m/M is identically 1/(k*Ac), the prefactors cancel! "
        "This leaves sinh(m1*d) = sinh(m2*(Leff-d)), which proves m1*d = m2*d_cold. "
        "Solving for d gives our master formula: d_opt = Leff / [1 + sqrt(h1/h2)]."
    )

    # ----------------------------------------------------
    # SLIDE 6: Point 3 - Mechanical & Electrical Setups
    # ----------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide6, LIGHT_BG)
    add_header(slide6, "3. Mechanical & Electrical Setups", "POINT 3 OF 6 | APPARATUS SPECIFICATIONS & FABRICATION")

    # Left: Mechanical
    m_box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    m_box.fill.solid()
    m_box.fill.fore_color.rgb = CARD_BG
    m_box.line.color.rgb = BORDER_COLOR
    tf_m = m_box.text_frame
    tf_m.word_wrap = True
    tf_m.margin_left = tf_m.margin_top = tf_m.margin_right = tf_m.margin_bottom = Inches(0.3)

    p = tf_m.paragraphs[0]
    p.text = "⚙️ Mechanical Construction"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_COLOR

    m_items = [
        ("Chamber Enclosure:", "Two transparent cast acrylic wind tunnels stacked vertically: lower hot chamber and upper cold chamber."),
        ("6 mm Ceramic Blanket Partition:", "Separates hot and cold air streams. Acts as an adiabatic thermal barrier (k ≈ 0.04 W/m·K) to prevent direct wall leakage."),
        ("Full Exterior Insulation:", "All outer acrylic faces wrapped completely in ceramic fiber blanket insulation, ensuring heat leaves the lower chamber almost exclusively through the aluminum pin fin."),
        ("Aluminum 6082 Pin Fin:", "Length L = 100 mm, Outer Diameter D = 19.52 mm (Ac = 2.993 cm²), thermal conductivity k = 170 W/m·K."),
        ("Toggle Clamp Traversing Mechanism:", "Rigid mechanical toggle clamp locks the rod securely at any calibrated position d, preventing movement under airflow forces.")
    ]
    for title, desc in m_items:
        p1 = tf_m.add_paragraph()
        p1.text = f"\n• {title} "
        p1.font.bold = True
        p1.font.size = Pt(11)
        p1.font.color.rgb = TEXT_DARK
        p2 = tf_m.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_MUTED

    # Right: Electrical
    e_box = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2))
    e_box.fill.solid()
    e_box.fill.fore_color.rgb = CARD_BG
    e_box.line.color.rgb = BORDER_COLOR
    tf_e = e_box.text_frame
    tf_e.word_wrap = True
    tf_e.margin_left = tf_e.margin_top = tf_e.margin_right = tf_e.margin_bottom = Inches(0.3)

    p = tf_e.paragraphs[0]
    p.text = "⚡ Electrical & Heating Subsystems"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = HOT_COLOR

    e_items = [
        ("Heat Source (Lower Chamber):", "Industrial electric room heater element mounted inside the lower duct, providing constant steady-state convective heating."),
        ("Independent Airflow Blowers:", "Two independent electric fans mounted at duct entries to maintain controlled, steady cross-flow velocities (v₁ in hot tunnel, v₂ in cold tunnel)."),
        ("Power Conditioning:", "Dedicated DC power rails driving the airflow fans; mains AC circuit with thermal overload safety for the room heater."),
        ("Wiring & Safety Shielding:", "Heat-resistant silicone wiring, insulated terminal blocks, and grounded aluminum frame to guarantee laboratory electrical safety.")
    ]
    for title, desc in e_items:
        p1 = tf_e.add_paragraph()
        p1.text = f"\n• {title} "
        p1.font.bold = True
        p1.font.size = Pt(11)
        p1.font.color.rgb = TEXT_DARK
        p2 = tf_e.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_MUTED

    slide6.notes_slide.notes_text_frame.text = (
        "Here are our actual physical specifications: our chambers are acrylic, with the lower hot duct heated by a room heater "
        "and the upper cold duct cooled by forced air. The 6 mm partition and all outer walls are wrapped in ceramic blanket insulation. "
        "A toggle clamp firmly holds the aluminum rod at the desired position d during testing."
    )

    # ----------------------------------------------------
    # SLIDE 7: Point 4 - Data Acquisition & Control
    # ----------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide7, LIGHT_BG)
    add_header(slide7, "4. Data Acquisition & Experimental Control", "POINT 4 OF 6 | ARDUINO & DIGITAL MICROMANOMETER SENSING")

    # 3 Cards
    cards_daq = [
        ("Arduino Temperature DAQ", [
            "• Arduino Microcontroller Board",
            "• Connected via jumper wires to thermocouple interface modules (MAX6675/MAX31855).",
            "• Two K-Type Thermocouples:",
            "  - Thermocouple 1: Logs hot chamber steady-state air temperature (T₁).",
            "  - Thermocouple 2: Logs cold chamber steady-state air temperature (T₂).",
            "• Real-time digital logging via Arduino Serial Monitor."
        ], PRIMARY_COLOR),
        ("Digital Micromanometer", [
            "• High-Precision Pressure Metrology",
            "• Measures differential dynamic pressure head (ΔP = P_total - P_static) in Pascals.",
            "• Bernoulli Velocity Conversion:",
            "  v = √[ (2 · ΔP) / ρ_air(T) ]",
            "• Eliminates mechanical anemometer blockage effects and calibration drift in small ducts.",
            "• Validates operating cross-flow speeds (v₁ and v₂)."
        ], HOT_COLOR),
        ("Steady-State Protocol", [
            "• Thermal Equilibrium Criteria",
            "• Both chambers run until temperature drift satisfies: dT/dt < 0.1 °C / min over 5 consecutive minutes.",
            "• Vernier Caliper Metrology:",
            "  Rod dimensions (L = 100 mm, D = 19.52 mm, twall = 6 mm) measured with 0.02 mm least count.",
            "• Readings recorded only after full asymptotic steady-state reached."
        ], GOLD_COLOR)
    ]

    for i, (title, points, accent) in enumerate(cards_daq):
        x_pos = Inches(0.8 + i * 4.0)
        c = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, Inches(1.6), Inches(3.7), Inches(5.2))
        c.fill.solid()
        c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = BORDER_COLOR
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.25)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = accent

        for line in points:
            p_line = tf.add_paragraph()
            p_line.text = line
            p_line.font.size = Pt(10.5)
            p_line.font.color.rgb = TEXT_DARK

    slide7.notes_slide.notes_text_frame.text = (
        "Our data acquisition uses an Arduino with jumper wires reading two thermocouples for steady-state air temperatures T1 and T2. "
        "For velocity, we used a digital micromanometer to read differential dynamic pressure in Pascals, converting it directly "
        "via Bernoulli's equation. Data was only recorded once the system reached thermal equilibrium (less than 0.1°C drift per minute)."
    )

    # ----------------------------------------------------
    # SLIDE 8: Uncertainty Analysis & Error Budget
    # ----------------------------------------------------
    slide8 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide8, LIGHT_BG)
    add_header(slide8, "Experimental Error Propagation & Uncertainty Budget", "KLINE-MCCLINTOCK (GAUSS) STATISTICAL MODEL")

    unc_box = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(11.7), Inches(5.2))
    unc_box.fill.solid()
    unc_box.fill.fore_color.rgb = CARD_BG
    unc_box.line.color.rgb = BORDER_COLOR
    tf_u = unc_box.text_frame
    tf_u.word_wrap = True
    tf_u.margin_left = tf_u.margin_top = tf_u.margin_right = tf_u.margin_bottom = Inches(0.3)

    p = tf_u.paragraphs[0]
    p.text = "Kline-McClintock Error Propagation Formulation:  σ_d = √ [ Σ (∂d/∂xᵢ · δxᵢ)² ]"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = GOLD_COLOR

    p_u = tf_u.add_paragraph()
    p_u.text = (
        "\n• Experimental Instrument Tolerances:\n"
        "  - Thermocouple Temperature Error: δT₁ = ±2.0 °C, δT₂ = ±2.0 °C\n"
        "  - Digital Micromanometer / Velocity Error: δv / v = ±5.0%\n"
        "  - Vernier Caliper Least Count: δL = ±0.02 mm, δD = ±0.02 mm, δt_wall = ±0.02 mm\n\n"
        "• Numerical Uncertainty Budget Breakdown (Baseline: T₁=45°C, T₂=25°C, v₁=2 m/s, v₂=1 m/s):\n"
        "  ┌─────────────────────────┬───────────────┬──────────────────┬──────────────────┬─────────────────┐\n"
        "  │ Parameter (xᵢ)          │ Nominal Value │ Instrument Error │ Contribution |cᵢ|│ Variance Share   │\n"
        "  ├─────────────────────────┼───────────────┼──────────────────┼──────────────────┼─────────────────┤\n"
        "  │ Hot Velocity (v₁)       │ 2.0 m/s       │ ±0.10 m/s (±5%)  │ ±0.301 mm        │ 50.8%           │\n"
        "  │ Cold Velocity (v₂)      │ 1.0 m/s       │ ±0.05 m/s (±5%)  │ ±0.296 mm        │ 49.1%           │\n"
        "  │ Total Rod Length (L)    │ 100.00 mm     │ ±0.02 mm (LC)    │ ±0.009 mm        │ 0.05%           │\n"
        "  │ Wall Thickness (t_wall) │ 6.00 mm       │ ±0.02 mm (LC)    │ ±0.009 mm        │ 0.05%           │\n"
        "  │ Temperatures (T₁, T₂)   │ 45°C / 25°C   │ ±2.0 °C          │ ±0.005 mm        │ 0.01%           │\n"
        "  └─────────────────────────┴───────────────┴──────────────────┴──────────────────┴─────────────────┘\n\n"
        "• Key Experimental Finding: Velocity measurement error accounts for 99.9% of the variance in d_opt.\n"
        "  Resulting Feasible Insertion Range: d = 42.88 ± 0.42 mm  ==>  [ 42.46 mm  to  43.31 mm ]"
    )
    p_u.font.size = Pt(11)
    p_u.font.color.rgb = TEXT_DARK

    slide8.notes_slide.notes_text_frame.text = (
        "We carried out a full Kline-McClintock error propagation. The results show that air velocity uncertainty accounts for "
        "99.9% of the variance in d_opt because d depends on the ratio (v1/v2)^0.25. Thermocouple error cancels out in the ratio, "
        "yielding a very tight standard error on d of +/- 0.42 mm, giving a confidence band of 42.5 to 43.3 mm."
    )

    # ----------------------------------------------------
    # SLIDE 9: Point 5 - Observations
    # ----------------------------------------------------
    slide9 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide9, LIGHT_BG)
    add_header(slide9, "5. Observations & Key Results", "POINT 5 OF 6 | EXPERIMENTAL DATA & THERMAL BEHAVIOR")

    # Left: Numerical Highlights
    c_res = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    c_res.fill.solid()
    c_res.fill.fore_color.rgb = CARD_BG
    c_res.line.color.rgb = BORDER_COLOR
    tf_res = c_res.text_frame
    tf_res.word_wrap = True
    tf_res.margin_left = tf_res.margin_top = tf_res.margin_right = tf_res.margin_bottom = Inches(0.3)

    p = tf_res.paragraphs[0]
    p.text = "📊 Key Calculated Values (Baseline Test)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = HOT_COLOR

    obs_nums = [
        ("Optimal Insertion Length (Hot):", "d_opt = 42.88 ± 0.42 mm (0.0429 m)"),
        ("Cold Chamber Exposed Length:", "d_cold = 51.12 ± 0.42 mm (0.0511 m)"),
        ("Effective Exposed Fin Length:", "Leff = L - twall = 100 - 6 = 94.0 mm"),
        ("Convection Coefficients:", "h₁ = 33.85 W/m²·K (hot),  h₂ = 24.02 W/m²·K (cold)"),
        ("Maximum Heat Flow Rate:", "q_max = 0.795 ± 0.112 W"),
        ("Minimum Series Resistance:", "R_total,min = 25.15 K/W")
    ]
    for title, val in obs_nums:
        p1 = tf_res.add_paragraph()
        p1.text = f"\n• {title} "
        p1.font.bold = True
        p1.font.size = Pt(11)
        p1.font.color.rgb = TEXT_DARK
        p2 = tf_res.add_paragraph()
        p2.text = val
        p2.font.size = Pt(11)
        p2.font.color.rgb = PRIMARY_COLOR

    # Right: Physical Observations
    c_obs = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2))
    c_obs.fill.solid()
    c_obs.fill.fore_color.rgb = CARD_BG
    c_obs.line.color.rgb = BORDER_COLOR
    tf_obs = c_obs.text_frame
    tf_obs.word_wrap = True
    tf_obs.margin_left = tf_obs.margin_top = tf_obs.margin_right = tf_obs.margin_bottom = Inches(0.3)

    p = tf_obs.paragraphs[0]
    p.text = "💡 Physical Observations & Discussion"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = PRIMARY_COLOR

    obs_text = [
        ("Sub-Optimality of 50/50 Split:", "A symmetric 47 mm split would increase total thermal resistance by ~5%, reducing heat transfer. Because v₁ > v₂, h₁ is 40% higher; hence less length is needed in the hot chamber."),
        ("Effect of Ceramic Blanket Insulation:", "Wrapping all exterior acrylic walls ensured that heat losses to room ambient remained negligible, confirming that thermal transfer was dominated by the pin fin."),
        ("Sensitivity to Velocity:", "Doubling hot velocity increases h₁ significantly, pulling d_opt deeper into the cold side to keep thermal resistances in balance."),
        ("Thermocouple Error Propagation:", "While temperature uncertainty (±2°C) has almost zero impact on optimal position d, it propagates directly into the heat flow rate q (±14.1% error).")
    ]
    for title, val in obs_text:
        p1 = tf_obs.add_paragraph()
        p1.text = f"\n• {title} "
        p1.font.bold = True
        p1.font.size = Pt(11)
        p1.font.color.rgb = TEXT_DARK
        p2 = tf_obs.add_paragraph()
        p2.text = val
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = TEXT_MUTED

    slide9.notes_slide.notes_text_frame.text = (
        "Our observations confirm that the optimal position is 42.88 mm in the hot chamber and 51.12 mm in the cold chamber. "
        "The ceramic blanket exterior insulation worked very well in keeping heat loss negligible. "
        "A 50/50 split would cause thermal throttling on the cold side."
    )

    # ----------------------------------------------------
    # SLIDE 10: Point 6 - Suggestions for Improvement
    # ----------------------------------------------------
    slide10 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide10, LIGHT_BG)
    add_header(slide10, "6. Suggestions for Improvement", "POINT 6 OF 6 | WHAT WE WOULD DO DIFFERENTLY")

    improvements = [
        ("1. Multi-Point Axial Thermocouple Embedding", "Currently, thermocouples measure only bulk air temperatures (T₁, T₂). If repeated, we would micro-bore a 1 mm axial channel down the rod centerline and insert thermocouples at the hot tip, partition wall, and cold tip to directly measure the axial gradient dT/dy and experimental fin efficiency.", PRIMARY_COLOR),
        ("2. Automated Digital Pressure Transducer (I2C/SPI)", "The digital micromanometer was read manually. Connecting an electronic differential pressure sensor (e.g., SDP810 / MPX5010DP) directly to the Arduino would enable real-time, synchronous automated velocity logging alongside temperature.", HOT_COLOR),
        ("3. Inlet Flow Conditioning (Honeycomb Straighteners)", "Direct fan discharge introduces swirling turbulence. Installing 3D-printed honeycomb flow straighteners and mesh screens between the fans and chambers would ensure ideal 1D orthogonal cross-flow over the rod.", GOLD_COLOR),
        ("4. Motorized Lead-Screw Traversing Stage", "Replacing manual toggle clamping with a NEMA-17 stepper motor and lead-screw driven by an Arduino would allow automated sweeping of d in 0.5 mm increments to plot the entire experimental q(d) curve continuously.", RGBColor(16, 185, 129))
    ]

    for i, (title, desc, accent) in enumerate(improvements):
        y_pos = Inches(1.6 + i * 1.3)
        c = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y_pos, Inches(11.7), Inches(1.18))
        c.fill.solid()
        c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = BORDER_COLOR
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = Inches(0.2)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = accent

        p_body = tf.add_paragraph()
        p_body.text = desc
        p_body.font.size = Pt(10.5)
        p_body.font.color.rgb = TEXT_DARK

    slide10.notes_slide.notes_text_frame.text = (
        "If we were to do this project again, our main improvements would be: embedding thermocouples inside the rod to measure "
        "dT/dy directly, interfacing a digital differential pressure sensor to the Arduino for automated velocity logging, "
        "adding honeycomb flow straighteners to remove fan swirl, and using a stepper motor for automated continuous depth sweeping."
    )

    # ----------------------------------------------------
    # SLIDE 11: Web App Demo & Conclusion (Dark Theme)
    # ----------------------------------------------------
    slide11 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide11, DARK_BG)
    add_header(slide11, "Interactive Web Simulator & Conclusion", "LIVE PROJECT ARTIFACTS & SUMMARY")

    box_web = slide11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(11.7), Inches(5.2))
    box_web.fill.solid()
    box_web.fill.fore_color.rgb = RGBColor(30, 41, 59)
    box_web.line.color.rgb = RGBColor(51, 65, 85)
    tf_w = box_web.text_frame
    tf_w.word_wrap = True
    tf_w.margin_left = tf_w.margin_top = tf_w.margin_right = tf_w.margin_bottom = Inches(0.3)

    p = tf_w.paragraphs[0]
    p.text = "🌐 Live Interactive Web Application & GitHub Repository"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = GOLD_COLOR

    p_web = tf_w.add_paragraph()
    p_web.text = (
        "\n• Deployed Web App:  https://rishabhshahiitgn.github.io/HMT_project/\n"
        "• GitHub Source Code: https://github.com/RishabhShahIITGN/HMT_project\n\n"
        "Key Web Features Developed for this Project:\n"
        "  1. Real-time synchronization of temperatures (T₁, T₂), velocities (v₁, v₂), and instrument errors.\n"
        "  2. Scaled 2D interactive SVG apparatus schematic with dynamic vertical rod positioning.\n"
        "  3. Interactive Chart.js plots displaying q(d) peak and series resistance breakdown.\n"
        "  4. Live parameter calculation table with KaTeX mathematical typesetting.\n\n"
        "Summary Takeaway:\n"
        "  Cross-chamber pin fin optimization is governed by matching convective resistances m₁·d = m₂·d_cold.\n"
        "  For our experimental apparatus, the optimal insertion depth is d = 42.88 ± 0.42 mm.\n"
        "  Insulating with ceramic blanket and measuring dynamic pressure via micromanometer ensured high physical fidelity."
    )
    p_web.font.size = Pt(12)
    p_web.font.color.rgb = RGBColor(241, 245, 249)

    slide11.notes_slide.notes_text_frame.text = (
        "In conclusion, we have tied together first-principles thermodynamic theory, physical experimental testing with an Arduino "
        "and digital micromanometer, rigorous error propagation, and an open-source interactive web application. "
        "Thank you, and we welcome your questions!"
    )

    output_path = "/home/rishabh/.gemini/antigravity/scratch/HMT_project/HMT_Project_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    create_deck()
