# LED I-V Curve Tracer

An Arduino + Python test setup that measures the current–voltage (I-V) characteristics of LEDs and compares the forward voltage of different colors.

![I-V curves for red, orange, and blue LEDs](all_leds_comparison.png)

## Results

| LED    | Turn-on voltage (at 1 mA) | Max current measured |
|--------|---------------------------|----------------------|
| Red    | 1.78 V                    | ~13.5 mA             |
| Orange | 1.88 V                    | ~12.9 mA             |
| Blue   | 2.52 V                    | ~9.8 mA              |

**Key finding:** The turn-on voltage rises as the light gets bluer (red < orange < blue). Blue light carries more energy per photon, so the LED's semiconductor material needs a larger voltage to emit it. The kit listed every LED as "~2 V drop," but the blue LED actually needed about 2.5 V.

The max-current results match Ohm's law. For the red LED at full sweep: (5 V − 2.03 V) ÷ 220 Ω ≈ 13.5 mA, and I measured 13.4 mA.

## How It Works

![Circuit photo](circuit.jpg)

```
5V ── potentiometer ──┬── 220 Ω resistor ──┬── LED ── GND
        (wiper)       │                    │
                      A0                   A1
```

1. A **potentiometer** acts as an adjustable voltage source (0–5 V).
2. The Arduino's 10-bit ADC measures two voltages:
   - **A0:** voltage before the resistor
   - **A1:** voltage across the LED
3. The LED current is calculated with Ohm's law:

   **I = (V_A0 − V_A1) / R**

4. The Arduino sends `voltage,current` over serial about 20 times per second.
5. A Python script reads the serial data while the knob is swept from 0 to max, saves it to CSV, and plots the I-V curve.

## Hardware

- Arduino Uno (ATmega328P microcontroller)
- 50 kΩ potentiometer
- 220 Ω resistor
- LEDs: red, orange, blue
- Breadboard and jumper wires

## Files

| File | Description |
|------|-------------|
| `led-iv-tracer.ino` | Arduino code: reads A0/A1, calculates current, sends data over serial |
| `iv_plot.py` | Python: records a 30-second sweep, saves CSV, plots one LED's I-V curve |
| `compare_plot.py` | Python: plots all LEDs on one graph and calculates each turn-on voltage |
| `*_led.csv` | Raw measurement data (voltage in V, current in mA) |
| `*_led.png` | Individual I-V curve plots |

## How to Run

1. Wire the circuit as shown above and upload `led-iv-tracer.ino` to the Arduino.
2. Install the Python libraries: `pip install pyserial matplotlib`
3. In `iv_plot.py`, set `PORT` to your Arduino's serial port and `LED_COLOR` to the LED being tested.
4. Run `iv_plot.py` and slowly turn the potentiometer from minimum to maximum.
5. After testing each LED, run `compare_plot.py` to generate the comparison graph.

## Reflection

**What went well**
- The measured curves show the expected diode behavior: almost no current below the turn-on voltage, then a sharp rise.
- Measured maximum currents matched Ohm's law calculations within about 1%.

**Problems I ran into and how I solved them**
- **Loose breadboard contact:** One orange LED run produced a straight line sloping downward instead of a curve. By checking that V_LED + I·R stayed constant at about 4.95 V, I realized the knob was already at max and an extra resistance (a loose LED leg) was distorting the reading. Reseating the LED fixed it.
- **Mislabeled data:** My comparison plot showed red and orange curves on top of each other. Comparing against my earlier red plot showed that the red data file had been overwritten by an orange run. I re-ran the red test and now check the label before every run.
- **Sparse data near turn-on:** The first runs had gaps in the steep part of the curve. Increasing the sweep time from 15 to 30 seconds and turning more slowly near the end gave a much smoother curve.

**Limitations**
- The Arduino's 10-bit ADC has a step size of about 4.9 mV, which limits current resolution to about ±0.02 mA (visible as small noise near 0 mA).
- The 50 kΩ potentiometer changes voltage unevenly, so most of the interesting data comes from the last part of the knob's rotation.

**What I would do differently**
- Automate the voltage sweep with PWM and an RC filter, so every run is identical and evenly spaced.
- Use a lower-value potentiometer (1–10 kΩ) for a smoother manual sweep.
- Test more component types, such as standard silicon diodes and Zener diodes.
