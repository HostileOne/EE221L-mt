# RC and RL Circuit Calculator

A comprehensive Python GUI application for analyzing RC and RL circuits with DC and AC sources, including transient and frequency response simulations.

## Features

- **Circuit Types**: RC (Resistor-Capacitor) and RL (Resistor-Inductor) circuits
- **Source Types**: DC and AC sources (voltage or current)
- **Analysis Modes**:
  - Steady-state DC analysis
  - AC phasor analysis with impedance calculations
  - Transient response simulation
  - Frequency response (Bode plots)
- **Visualizations**:
  - Circuit diagrams
  - Transient waveforms
  - Frequency response plots
- **Calculations Include**:
  - Component voltages and currents
  - Power dissipation
  - Time constants
  - Stored energy
  - RMS values, power factor, apparent/reactive power (AC)
  - Cutoff frequencies

## Requirements

- Python 3.7+
- numpy
- matplotlib
- tkinter (included with Python)

## Installation

1. Clone or download the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python main.py
```

### How to Use

1. Select circuit type (RC or RL)
2. Choose source type (DC or AC) and kind (Voltage or Current)
3. Enter component values (R, C for RC; R, L for RL)
4. For AC: enter frequency, magnitude, and phase angle
5. For transients: set initial conditions and simulation time
6. Click "Calculate" to perform analysis
7. View results in the output section and plots

## Circuit Analysis

- **DC Analysis**: Calculates steady-state voltages, currents, and powers
- **AC Analysis**: Performs phasor analysis with complex impedances
- **Transient Analysis**: Simulates step response with initial conditions
- **Frequency Analysis**: Generates Bode plots for filter characteristics

## License

This project is open source. Feel free to use and modify.