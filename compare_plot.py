import csv
import matplotlib.pyplot as plt

leds = ['red', 'orange', 'blue']

for color in leds:
    V, I = [], []
    with open(f'{color}_led.csv') as f:
        reader = csv.reader(f)
        next(reader)                      # skip the header row
        for row in reader:
            V.append(float(row[0]))
            I.append(float(row[1]))

    # turn-on voltage = first voltage where current reaches 1 mA
    turn_on = next((v for v, i in sorted(zip(V, I)) if i >= 1.0), None)
    label = f'{color.capitalize()} (turn-on ≈ {turn_on:.2f} V)'

    plt.scatter(V, I, s=5, color=color, label=label)

plt.xlabel('LED Voltage (V)')
plt.ylabel('Current (mA)')
plt.title('LED I-V Curves: Red vs Orange vs Blue')
plt.grid(True)
plt.legend()
plt.savefig('all_leds_comparison.png', dpi=200)
plt.show()