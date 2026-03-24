from tkinter import *
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class CircuitCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("RC and RL Circuit Calculator")
        self.root.configure(bg="SystemButtonFace")

        # Input variables
        self.circuit_type = StringVar(value="RC")  # RC or RL
        self.source_type = StringVar(value="DC")   # DC or AC
        self.source_kind = StringVar(value="V")    # V (voltage) or A (current)
        self.resistance = StringVar()              # R in ohms
        self.capacitance = StringVar()             # C in farads (for RC)
        self.inductance = StringVar()              # L in henries (for RL)
        self.dc_source_value = StringVar(value="5")  # DC source value
        self.ac_magnitude = StringVar(value="10")    # AC magnitude
        self.ac_angle = StringVar(value="0")         # AC angle in degrees
        self.frequency = StringVar(value="1000")     # Frequency in Hz for AC
        self.initial_capacitor_voltage = StringVar(value="0")  # Initial Vc for RC transient
        self.initial_inductor_current = StringVar(value="0")   # Initial Il for RL transient
        self.max_time = StringVar(value="10")        # Max time for transient simulation

        # Output variables
        self.resistor_current = StringVar()
        self.resistor_voltage = StringVar()
        self.resistor_power = StringVar()
        self.reactance_current = StringVar()  # Current through C or L
        self.reactance_voltage = StringVar()  # Voltage across C or L
        self.reactance_power = StringVar()
        self.source_current = StringVar()
        self.source_voltage = StringVar()
        self.source_power = StringVar()
        self.total_power = StringVar()
        self.time_constant = StringVar()
        self.stored_energy = StringVar()
        self.impedance_magnitude = StringVar()
        self.impedance_angle = StringVar()
        self.voltage_rms = StringVar()
        self.current_rms = StringVar()
        self.apparent_power = StringVar()
        self.reactive_power = StringVar()
        self.power_factor = StringVar()
        self.cutoff_frequency = StringVar()

        # Canvas variables for plots
        self.frequency_canvas = None
        self.transient_canvas = None
        self.circuit_canvas = None

        # Widget storage for visibility control
        self.dc_widgets = []
        self.ac_widgets = []
        self.rc_widgets = []
        self.rl_widgets = []
        self.voltage_widgets = []
        self.current_widgets = []

        self.setup_gui()
        self.draw_circuit()

    def setup_gui(self):
        # Frames for organization
        source_frame = Frame(self.root)
        source_frame.grid(row=0, column=0, columnspan=4, pady=5, sticky="ew")

        component_frame = Frame(self.root)
        component_frame.grid(row=1, column=0, columnspan=4, pady=5, sticky="ew")

        output_frame = Frame(self.root)
        output_frame.grid(row=2, column=0, columnspan=4, pady=5, sticky="ew")

        transient_frame = Frame(self.root)
        transient_frame.grid(row=3, column=0, columnspan=4, pady=5, sticky="ew")

        # Source section
        Label(source_frame, text="Source Type:").grid(row=0, column=0, sticky="w")
        OptionMenu(source_frame, self.source_type, "DC", "AC").grid(row=0, column=1)

        Label(source_frame, text="Source Kind:").grid(row=0, column=2, sticky="w")
        OptionMenu(source_frame, self.source_kind, "V", "A").grid(row=0, column=3)

        # DC widgets
        dc_label = Label(source_frame, text="DC Value:")
        dc_entry = Entry(source_frame, textvariable=self.dc_source_value, width=12)
        dc_label.grid(row=1, column=0, sticky="w")
        dc_entry.grid(row=1, column=1)
        self.dc_widgets.extend([dc_label, dc_entry])

        # AC widgets
        ac_mag_label = Label(source_frame, text="AC Magnitude:")
        ac_mag_entry = Entry(source_frame, textvariable=self.ac_magnitude, width=12)
        ac_mag_label.grid(row=1, column=2, sticky="w")
        ac_mag_entry.grid(row=1, column=3)
        self.ac_widgets.extend([ac_mag_label, ac_mag_entry])

        ac_ang_label = Label(source_frame, text="AC Angle (deg):")
        ac_ang_entry = Entry(source_frame, textvariable=self.ac_angle, width=12)
        ac_ang_label.grid(row=2, column=0, sticky="w")
        ac_ang_entry.grid(row=2, column=1)
        self.ac_widgets.extend([ac_ang_label, ac_ang_entry])

        ac_freq_label = Label(source_frame, text="Frequency (Hz):")
        ac_freq_entry = Entry(source_frame, textvariable=self.frequency, width=12)
        ac_freq_label.grid(row=2, column=2, sticky="w")
        ac_freq_entry.grid(row=2, column=3)
        self.ac_widgets.extend([ac_freq_label, ac_freq_entry])

        # Component section
        Label(component_frame, text="Circuit Type:").grid(row=0, column=0, sticky="w")
        OptionMenu(component_frame, self.circuit_type, "RC", "RL").grid(row=0, column=1)

        Label(component_frame, text="Resistance (Ω):").grid(row=1, column=0, sticky="w")
        Entry(component_frame, textvariable=self.resistance, width=12).grid(row=1, column=1)

        # RC widgets
        rc_c_label = Label(component_frame, text="Capacitance (F):")
        rc_c_entry = Entry(component_frame, textvariable=self.capacitance, width=12)
        rc_c_label.grid(row=1, column=2, sticky="w")
        rc_c_entry.grid(row=1, column=3)
        self.rc_widgets.extend([rc_c_label, rc_c_entry])

        # RL widgets
        rl_l_label = Label(component_frame, text="Inductance (H):")
        rl_l_entry = Entry(component_frame, textvariable=self.inductance, width=12)
        rl_l_label.grid(row=2, column=0, sticky="w")
        rl_l_entry.grid(row=2, column=1)
        self.rl_widgets.extend([rl_l_label, rl_l_entry])

        # Output section
        Label(output_frame, text="Resistor Current (A):").grid(row=0, column=0, sticky="w")
        Entry(output_frame, textvariable=self.resistor_current, state='readonly', width=12).grid(row=0, column=1)

        Label(output_frame, text="Resistor Voltage (V):").grid(row=0, column=2, sticky="w")
        Entry(output_frame, textvariable=self.resistor_voltage, state='readonly', width=12).grid(row=0, column=3)

        Label(output_frame, text="Resistor Power (W):").grid(row=1, column=0, sticky="w")
        Entry(output_frame, textvariable=self.resistor_power, state='readonly', width=12).grid(row=1, column=1)

        Label(output_frame, text="Reactance Current (A):").grid(row=1, column=2, sticky="w")
        Entry(output_frame, textvariable=self.reactance_current, state='readonly', width=12).grid(row=1, column=3)

        Label(output_frame, text="Reactance Voltage (V):").grid(row=2, column=0, sticky="w")
        Entry(output_frame, textvariable=self.reactance_voltage, state='readonly', width=12).grid(row=2, column=1)

        Label(output_frame, text="Reactance Power (W):").grid(row=2, column=2, sticky="w")
        Entry(output_frame, textvariable=self.reactance_power, state='readonly', width=12).grid(row=2, column=3)

        Label(output_frame, text="Source Current (A):").grid(row=3, column=0, sticky="w")
        Entry(output_frame, textvariable=self.source_current, state='readonly', width=12).grid(row=3, column=1)

        Label(output_frame, text="Source Voltage (V):").grid(row=3, column=2, sticky="w")
        Entry(output_frame, textvariable=self.source_voltage, state='readonly', width=12).grid(row=3, column=3)

        Label(output_frame, text="Source Power (W):").grid(row=4, column=0, sticky="w")
        Entry(output_frame, textvariable=self.source_power, state='readonly', width=12).grid(row=4, column=1)

        Label(output_frame, text="Total Power (W):").grid(row=4, column=2, sticky="w")
        Entry(output_frame, textvariable=self.total_power, state='readonly', width=12).grid(row=4, column=3)

        Label(output_frame, text="Time Constant (s):").grid(row=5, column=0, sticky="w")
        Entry(output_frame, textvariable=self.time_constant, state='readonly', width=12).grid(row=5, column=1)

        Label(output_frame, text="Stored Energy (J):").grid(row=5, column=2, sticky="w")
        Entry(output_frame, textvariable=self.stored_energy, state='readonly', width=12).grid(row=5, column=3)

        # AC-only output widgets
        ac_z_mag_label = Label(output_frame, text="Impedance Magnitude (Ω):")
        ac_z_mag_entry = Entry(output_frame, textvariable=self.impedance_magnitude, state='readonly', width=12)
        ac_z_mag_label.grid(row=6, column=0, sticky="w")
        ac_z_mag_entry.grid(row=6, column=1)
        self.ac_widgets.extend([ac_z_mag_label, ac_z_mag_entry])

        ac_z_ang_label = Label(output_frame, text="Impedance Angle (°):")
        ac_z_ang_entry = Entry(output_frame, textvariable=self.impedance_angle, state='readonly', width=12)
        ac_z_ang_label.grid(row=6, column=2, sticky="w")
        ac_z_ang_entry.grid(row=6, column=3)
        self.ac_widgets.extend([ac_z_ang_label, ac_z_ang_entry])

        ac_vrms_label = Label(output_frame, text="Voltage RMS (V):")
        ac_vrms_entry = Entry(output_frame, textvariable=self.voltage_rms, state='readonly', width=12)
        ac_vrms_label.grid(row=7, column=0, sticky="w")
        ac_vrms_entry.grid(row=7, column=1)
        self.ac_widgets.extend([ac_vrms_label, ac_vrms_entry])

        ac_irms_label = Label(output_frame, text="Current RMS (A):")
        ac_irms_entry = Entry(output_frame, textvariable=self.current_rms, state='readonly', width=12)
        ac_irms_label.grid(row=7, column=2, sticky="w")
        ac_irms_entry.grid(row=7, column=3)
        self.ac_widgets.extend([ac_irms_label, ac_irms_entry])

        ac_s_label = Label(output_frame, text="Apparent Power (VA):")
        ac_s_entry = Entry(output_frame, textvariable=self.apparent_power, state='readonly', width=12)
        ac_s_label.grid(row=8, column=0, sticky="w")
        ac_s_entry.grid(row=8, column=1)
        self.ac_widgets.extend([ac_s_label, ac_s_entry])

        ac_q_label = Label(output_frame, text="Reactive Power (VAR):")
        ac_q_entry = Entry(output_frame, textvariable=self.reactive_power, state='readonly', width=12)
        ac_q_label.grid(row=8, column=2, sticky="w")
        ac_q_entry.grid(row=8, column=3)
        self.ac_widgets.extend([ac_q_label, ac_q_entry])

        ac_pf_label = Label(output_frame, text="Power Factor:")
        ac_pf_entry = Entry(output_frame, textvariable=self.power_factor, state='readonly', width=12)
        ac_pf_label.grid(row=9, column=0, sticky="w")
        ac_pf_entry.grid(row=9, column=1)
        self.ac_widgets.extend([ac_pf_label, ac_pf_entry])

        Label(output_frame, text="Cutoff Frequency (Hz):").grid(row=9, column=2, sticky="w")
        Entry(output_frame, textvariable=self.cutoff_frequency, state='readonly', width=12).grid(row=9, column=3)

        # Transient section - RC widgets
        rc_vc_label = Label(transient_frame, text="Initial Capacitor Voltage (V):")
        rc_vc_entry = Entry(transient_frame, textvariable=self.initial_capacitor_voltage, width=12)
        rc_vc_label.grid(row=0, column=0, sticky="w")
        rc_vc_entry.grid(row=0, column=1)
        self.rc_widgets.extend([rc_vc_label, rc_vc_entry])

        # Transient section - RL widgets
        rl_il_label = Label(transient_frame, text="Initial Inductor Current (A):")
        rl_il_entry = Entry(transient_frame, textvariable=self.initial_inductor_current, width=12)
        rl_il_label.grid(row=0, column=2, sticky="w")
        rl_il_entry.grid(row=0, column=3)
        self.rl_widgets.extend([rl_il_label, rl_il_entry])

        Label(transient_frame, text="Max Time (s):").grid(row=1, column=0, sticky="w")
        Entry(transient_frame, textvariable=self.max_time, width=12).grid(row=1, column=1)

        # Buttons
        Button(self.root, text="Calculate", command=self.calculate).grid(row=4, column=0, columnspan=2, pady=10)
        Button(self.root, text="Frequency Response", command=self.simulate_frequency).grid(row=4, column=2, pady=10)
        Button(self.root, text="Transient Analysis", command=self.simulate_transient).grid(row=4, column=3, pady=10)

        # Status and additional labels
        self.status_label = Label(self.root, text="Status: Ready")
        self.status_label.grid(row=5, column=0, columnspan=2)

        self.steady_state_label = Label(self.root, text="Steady-State: ")
        self.steady_state_label.grid(row=5, column=2, columnspan=2)

        self.final_energy_label = Label(self.root, text="Final Energy: ")
        self.final_energy_label.grid(row=6, column=0, columnspan=2)

        # Bind visibility updates
        self.source_type.trace('w', self.update_visibility)
        self.circuit_type.trace('w', self.update_visibility)
        self.source_kind.trace('w', self.update_visibility)
        self.circuit_type.trace('w', self.update_circuit)

        # Initial visibility update
        self.update_visibility()

    def format_value(self, val):
        """Format value with 6 significant figures, shows small numbers properly"""
        if val == 0:
            return "0"
        # Use general format with 6 significant figures
        formatted = f"{val:.6g}"
        return formatted

    def update_visibility(self, *args):
        """Show/hide widgets based on current selections"""
        src_type = self.source_type.get()
        cir_type = self.circuit_type.get()

        # Show/hide DC vs AC widgets
        for widget in self.dc_widgets:
            if src_type == "DC":
                widget.grid()
            else:
                widget.grid_remove()

        for widget in self.ac_widgets:
            if src_type == "AC":
                widget.grid()
            else:
                widget.grid_remove()

        # Show/hide RC vs RL widgets
        for widget in self.rc_widgets:
            if cir_type == "RC":
                widget.grid()
            else:
                widget.grid_remove()

        for widget in self.rl_widgets:
            if cir_type == "RL":
                widget.grid()
            else:
                widget.grid_remove()

    def parse_phasor(self, value_str):
        s = str(value_str).strip().replace('∠', ' angle ').replace('°', '')
        s = s.replace('@', ' angle ').replace('θ', ' angle ')
        if 'angle' in s.lower():
            parts = s.lower().split()
            try:
                idx = parts.index('angle')
                mag = float(parts[idx-1])
                ang = float(parts[idx+1])
                rad = np.deg2rad(ang)
                return mag * (np.cos(rad) + 1j * np.sin(rad))
            except Exception:
                raise ValueError('Invalid phasor format')
        try:
            return complex(float(s), 0)
        except Exception:
            return complex(s)

    def calculate_dc_rc_voltage_source(self, r, c, v_src):
        # Steady-state: capacitor open-circuit
        i_total = 0.0
        v_r = 0.0
        v_c = v_src
        i_c = 0.0
        v_source = v_src
        i_source = i_total
        p_r = 0.0
        p_c = 0.0
        p_source = 0.0
        return i_total, v_r, v_c, i_c, v_source, i_source, p_r, p_c, p_source

    def calculate_dc_rc_current_source(self, r, c, i_src):
        # Current source: special handling
        i_total = i_src
        v_r = i_total * r
        v_c = float('nan')
        i_c = 0.0
        v_source = float('nan')
        i_source = i_total
        p_r = v_r * i_total
        p_c = 0.0
        p_source = float('nan')
        return i_total, v_r, v_c, i_c, v_source, i_source, p_r, p_c, p_source

    def calculate_ac_rc(self, r, c, src_phasor, src_kind, omega):
        z_r = r
        z_c = 1 / (1j * omega * c)
        if src_kind == "V":
            z_total = z_r + z_c
            i_total = src_phasor / z_total
            v_r = i_total * z_r
            v_c = i_total * z_c
            i_c = i_total
            v_source = src_phasor
            i_source = i_total
        else:
            i_total = src_phasor
            v_r = i_total * z_r
            v_c = i_total * z_c
            i_c = i_total
            v_source = v_r + v_c
            i_source = i_total
        p_r = np.real(v_r * np.conj(i_total))
        p_c = np.real(v_c * np.conj(i_c))
        p_source = np.real(v_source * np.conj(i_source))
        return i_total, v_r, v_c, i_c, v_source, i_source, p_r, p_c, p_source, z_r + z_c

    def calculate_dc_rl_voltage_source(self, r, l, v_src):
        # Steady-state: inductor short-circuit
        i_total = v_src / r
        v_r = i_total * r
        v_l = 0.0
        i_l = i_total
        v_source = v_src
        i_source = i_total
        p_r = v_r * i_total
        p_l = 0.0
        p_source = v_source * i_source
        return i_total, v_r, v_l, i_l, v_source, i_source, p_r, p_l, p_source

    def calculate_dc_rl_current_source(self, r, l, i_src):
        i_total = i_src
        v_r = i_total * r
        v_l = 0.0
        i_l = i_total
        v_source = v_r + v_l
        i_source = i_total
        p_r = v_r * i_total
        p_l = 0.0
        p_source = v_source * i_source
        return i_total, v_r, v_l, i_l, v_source, i_source, p_r, p_l, p_source

    def calculate_ac_rl(self, r, l, src_phasor, src_kind, omega):
        z_r = r
        z_l = 1j * omega * l
        if src_kind == "V":
            z_total = z_r + z_l
            i_total = src_phasor / z_total
            v_r = i_total * z_r
            v_l = i_total * z_l
            i_l = i_total
            v_source = src_phasor
            i_source = i_total
        else:
            i_total = src_phasor
            v_r = i_total * z_r
            v_l = i_total * z_l
            i_l = i_total
            v_source = v_r + v_l
            i_source = i_total
        p_r = np.real(v_r * np.conj(i_total))
        p_l = np.real(v_l * np.conj(i_l))
        p_source = np.real(v_source * np.conj(i_source))
        return i_total, v_r, v_l, i_l, v_source, i_source, p_r, p_l, p_source, z_r + z_l

    def calculate(self):
        try:
            r = float(self.resistance.get())
            circuit_type = self.circuit_type.get()
            src_type = self.source_type.get()
            src_kind = self.source_kind.get()

            if src_type == "AC":
                mag = float(self.ac_magnitude.get())
                ang = float(self.ac_angle.get())
                src_phasor = mag * (np.cos(np.deg2rad(ang)) + 1j * np.sin(np.deg2rad(ang)))
                f = float(self.frequency.get())
                omega = 2 * np.pi * f
            else:
                src_val = float(self.dc_source_value.get())
                omega = 0

            # Time constant
            if circuit_type == "RC":
                cl_val = float(self.capacitance.get())
                tau = r * cl_val
            else:
                cl_val = float(self.inductance.get())
                tau = cl_val / r
            self.time_constant.set(self.format_value(tau))

            # Calculate based on type
            if circuit_type == "RC":
                if src_type == "DC":
                    if src_kind == "V":
                        i_total, v_r, v_cl, i_cl, v_src, i_src, p_r, p_cl, p_src = self.calculate_dc_rc_voltage_source(r, cl_val, src_val)
                    else:
                        i_total, v_r, v_cl, i_cl, v_src, i_src, p_r, p_cl, p_src = self.calculate_dc_rc_current_source(r, cl_val, src_val)
                    z_total = None
                else:
                    i_total, v_r, v_cl, i_cl, v_src, i_src, p_r, p_cl, p_src, z_total = self.calculate_ac_rc(r, cl_val, src_phasor, src_kind, omega)
            else:  # RL
                if src_type == "DC":
                    if src_kind == "V":
                        i_total, v_r, v_cl, i_cl, v_src, i_src, p_r, p_cl, p_src = self.calculate_dc_rl_voltage_source(r, cl_val, src_val)
                    else:
                        i_total, v_r, v_cl, i_cl, v_src, i_src, p_r, p_cl, p_src = self.calculate_dc_rl_current_source(r, cl_val, src_val)
                    z_total = None
                else:
                    i_total, v_r, v_cl, i_cl, v_src, i_src, p_r, p_cl, p_src, z_total = self.calculate_ac_rl(r, cl_val, src_phasor, src_kind, omega)

            p_total = p_src

            # Impedance and AC parameters
            if src_type == "AC" and z_total is not None:
                Z_mag = abs(z_total)
                Z_angle_deg = np.degrees(np.angle(z_total))
                self.impedance_magnitude.set(self.format_value(Z_mag))
                self.impedance_angle.set(self.format_value(Z_angle_deg))

                Vrms = abs(v_src) / np.sqrt(2)
                Irms = abs(i_src) / np.sqrt(2)
                S = Vrms * Irms
                # Real power: convert peak power to RMS by dividing by 2
                P = np.real(v_src * np.conj(i_src)) / 2
                # Reactive power
                Q = abs(np.imag(v_src * np.conj(i_src))) / 2
                # Power factor = cos(phase angle) = P / S
                PF = abs(P / S) if S != 0 else 0
                self.voltage_rms.set(self.format_value(Vrms))
                self.current_rms.set(self.format_value(Irms))
                self.apparent_power.set(self.format_value(S))
                self.reactive_power.set(self.format_value(Q))
                self.power_factor.set(self.format_value(PF))
            else:
                self.impedance_magnitude.set("N/A")
                self.impedance_angle.set("N/A")
                self.voltage_rms.set("N/A")
                self.current_rms.set("N/A")
                self.apparent_power.set("N/A")
                self.reactive_power.set("N/A")
                self.power_factor.set("N/A")

            # Energy stored
            if circuit_type == "RC":
                energy = 0.5 * cl_val * abs(v_cl)**2
            else:
                energy = 0.5 * cl_val * abs(i_cl)**2
            self.stored_energy.set(self.format_value(energy))

            # Cutoff frequency
            if circuit_type == "RC":
                fc = 1 / (2 * np.pi * r * cl_val) if r > 0 and cl_val > 0 else 0
            else:
                fc = r / (2 * np.pi * cl_val) if r > 0 and cl_val > 0 else 0
            self.cutoff_frequency.set(self.format_value(fc))

            # Set outputs
            if src_type == "DC":
                self.resistor_current.set(self.format_value(i_total))
                self.resistor_voltage.set(self.format_value(v_r))
                self.resistor_power.set(self.format_value(p_r))
                self.reactance_current.set(self.format_value(i_cl))
                self.reactance_voltage.set(self.format_value(v_cl))
                self.reactance_power.set(self.format_value(p_cl))
                self.source_current.set(self.format_value(i_src))
                self.source_voltage.set(self.format_value(v_src))
                self.source_power.set(self.format_value(p_src))
                self.total_power.set(self.format_value(p_total))
            else:
                self.resistor_current.set(self.format_value(np.abs(i_total)))
                self.resistor_voltage.set(self.format_value(np.abs(v_r)))
                self.resistor_power.set(self.format_value(p_r))
                self.reactance_current.set(self.format_value(np.abs(i_cl)))
                self.reactance_voltage.set(self.format_value(np.abs(v_cl)))
                self.reactance_power.set(self.format_value(p_cl))
                self.source_current.set(self.format_value(np.abs(i_src)))
                self.source_voltage.set(self.format_value(np.abs(v_src)))
                self.source_power.set(self.format_value(p_src))
                self.total_power.set(self.format_value(p_total))

            self.status_label.config(text="Status: Calculation complete")
        except Exception as e:
            self.status_label.config(text="Status: Invalid inputs")
            print('Calculation error:', e)

    def calculate_transient(self):
        try:
            if self.source_type.get() != "DC" or self.source_kind.get() != "V":
                self.status_label.config(text='Status: Transient only for DC voltage source')
                return
            r = float(self.resistance.get())
            v_src = float(self.dc_source_value.get())
            t_max_val = float(self.max_time.get())
            t = np.linspace(0, t_max_val, 1000)
            
            if self.circuit_type.get() == "RC":
                c = float(self.capacitance.get())
                tau = r * c
                vc0 = float(self.initial_capacitor_voltage.get())
                vc = v_src + (vc0 - v_src) * np.exp(-t / tau)
                i = (v_src - vc) / r
                steady_state_vc = v_src
                energy = 0.5 * c * vc**2
                return t, vc, i, steady_state_vc, energy[-1] if len(energy) > 0 else 0
            else:
                l = float(self.inductance.get())
                tau = l / r
                il0 = float(self.initial_inductor_current.get())
                il = v_src / r + (il0 - v_src / r) * np.exp(-t / tau)
                vl = l * np.gradient(il, t)
                steady_state_il = v_src / r
                energy = 0.5 * l * il**2
                return t, il, vl, steady_state_il, energy[-1] if len(energy) > 0 else 0
        except:
            return None, None, None, None, None

    def simulate_frequency(self):
        if self.source_type.get() != "AC" or self.source_kind.get() != "V":
            self.status_label.config(text='Status: Frequency response only for AC voltage source')
            return
        self.calculate()
        self.status_label.config(text='Status: Simulating...')

        fig = Figure(figsize=(5,4))
        ax = fig.add_subplot(111)
        ax.spines['bottom'].set_color('black')
        ax.spines['top'].set_color('black')
        ax.spines['left'].set_color('black')
        ax.spines['right'].set_color('black')
        ax.tick_params(colors='black', which='both')
        ax.xaxis.label.set_color('black')
        ax.yaxis.label.set_color('black')
        ax.title.set_color('black')
        ax.grid(True, color='gray')
        f = np.logspace(1, 6, 1000)
        omega = 2 * np.pi * f

        try:
            r = float(self.resistance.get())
            src_val = float(self.dc_source_value.get())

            if self.circuit_type.get() == "RC":
                c = float(self.capacitance.get())
                z_r = r
                z_c = 1 / (1j * omega * c)
                z_total = z_r + z_c
                H = z_c / z_total
            else:
                l = float(self.inductance.get())
                z_r = r
                z_l = 1j * omega * l
                z_total = z_r + z_l
                H = z_r / z_total

            ax.semilogx(f, 20 * np.log10(np.abs(H)))
            ax.set_xlabel('Frequency (Hz)')
            ax.set_ylabel('Magnitude (dB)')
            ax.set_title('Frequency Response')
            ax.grid(True)

            if self.frequency_canvas:
                self.frequency_canvas.get_tk_widget().destroy()

            self.frequency_canvas = FigureCanvasTkAgg(fig, master=self.root)
            self.frequency_canvas.get_tk_widget().grid(row=7, column=0, columnspan=4)
            self.frequency_canvas.draw()

            self.status_label.config(text='Status: Simulation complete')

        except Exception as e:
            self.status_label.config(text='Status: Invalid input')
            self.cutoff_frequency.set('invalid')
            print('Simulation error:', e)

    def simulate_transient(self):
        self.status_label.config(text='Status: Simulating transient...')

        t, var1, var2, steady, energy = self.calculate_transient()
        if t is None:
            self.status_label.config(text='Status: Invalid inputs for transient')
            return

        fig = Figure(figsize=(5,4))
        ax = fig.add_subplot(111)
        ax.spines['bottom'].set_color('black')
        ax.spines['top'].set_color('black')
        ax.spines['left'].set_color('black')
        ax.spines['right'].set_color('black')
        ax.tick_params(colors='black', which='both')
        ax.xaxis.label.set_color('black')
        ax.yaxis.label.set_color('black')
        ax.title.set_color('black')
        ax.grid(True, color='gray')
        if self.circuit_type.get() == "RC":
            ax.plot(t, var1, label='Vc(t)')
            ax.plot(t, var2, label='i(t)')
            ax.set_ylabel('Voltage (V) / Current (A)')
            ax.set_title('RC Circuit Transient Response')
        else:
            ax.plot(t, var1, label='iL(t)')
            ax.plot(t, var2, label='vL(t)')
            ax.set_ylabel('Current (A) / Voltage (V)')
            ax.set_title('RL Circuit Transient Response')
        ax.set_xlabel('Time (s)')
        ax.legend()
        ax.grid(True)

        self.steady_state_label.config(text=f"Steady-State: {steady:.2f}")
        self.final_energy_label.config(text=f"Final Energy: {energy:.6f} J")

        if self.transient_canvas:
            self.transient_canvas.get_tk_widget().destroy()

        self.transient_canvas = FigureCanvasTkAgg(fig, master=self.root)
        self.transient_canvas.get_tk_widget().grid(row=8, column=0, columnspan=4)
        self.transient_canvas.draw()

        self.status_label.config(text='Status: Transient simulation complete')


    def draw_circuit(self):
        fig = Figure(figsize=(6,3))
        ax = fig.add_subplot(111)
        ax.axis('off')

        # Coordinates
        top_y = 0.5
        bot_y = -0.5
        mid_y = 0

        # Top and bottom rails
        ax.plot([0,1],[top_y,top_y],color='black',linewidth=2)
        ax.plot([2,5],[top_y,top_y],color='black',linewidth=2)
        ax.plot([0,5],[bot_y,bot_y],color='black',linewidth=2)

        # Resistor (clean zigzag, centered)
        x_res = np.linspace(1,2,9)
        y_res = np.array([top_y, top_y+0.15, top_y-0.15, top_y+0.15,
                          top_y-0.15, top_y+0.15, top_y-0.15, top_y+0.15, top_y])
        ax.plot(x_res, y_res, color='black', linewidth=2)

        # Node
        node_x = 3.5

        if self.circuit_type.get() == "RC":
            ax.set_title('RC Filter')

            # Capacitor (centered)
            ax.plot([node_x-0.2,node_x+0.2],[mid_y+0.1,mid_y+0.1],color='black',linewidth=2)
            ax.plot([node_x-0.2,node_x+0.2],[mid_y-0.1,mid_y-0.1],color='black',linewidth=2)
            # Vertical branch
            ax.plot([node_x,node_x],[top_y,mid_y+0.1],color='black',linewidth=2)
            # Wire to bottom rail
            ax.plot([node_x,node_x],[mid_y-0.1,bot_y],color='black',linewidth=2)
            ax.text(node_x+0.3, mid_y, 'C', fontsize=12, va='center')

        else:
            ax.set_title('RL Filter')

            # Inductor (nice vertical coils centered)
            y_start = mid_y + 0.15
            for i in range(4):
                theta = np.linspace(0, np.pi, 40)
                x = node_x + 0.15*np.sin(theta)
                y = y_start - i*0.1 - 0.05*np.cos(theta)
                ax.plot(x, y, color='black', linewidth=2)
            # Vertical branch
            ax.plot([node_x,node_x],[top_y,mid_y+0.2],color='black',linewidth=2)
            # Wire to bottom rail
            ax.plot([node_x,node_x],[mid_y-0.2,bot_y],color='black',linewidth=2)
            # Wire to bottom rail
            ax.text(node_x+0.3, mid_y, 'L', fontsize=12, va='center')

        # Labels (CENTERED between rails)
        ax.text(0, mid_y, 'Vin', fontsize=12, va='center', color='black')
        ax.text(4.6, mid_y, 'Vout', fontsize=12, va='center', color='black')
        ax.text(1.5, top_y+0.25, 'R', fontsize=12, ha='center', color='black')

        # Limits for clean spacing
        ax.set_xlim(-0.2,5.2)
        ax.set_ylim(-1,1)

        if self.circuit_canvas:
            self.circuit_canvas.get_tk_widget().destroy()

        self.circuit_canvas = FigureCanvasTkAgg(fig, master=self.root)
        self.circuit_canvas.get_tk_widget().grid(row=9, column=0, columnspan=4, pady=10)
        self.circuit_canvas.draw()

    def update_circuit(self, *args):
        self.draw_circuit()


if __name__ == "__main__":
    root = Tk()
    app = CircuitCalculator(root)
    root.mainloop()