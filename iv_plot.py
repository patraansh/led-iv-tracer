import serial, time, csv
import matplotlib.pyplot as plt

PORT = '/dev/cu.usbmodem1101'   # your Arduino port
LED_COLOR = 'red'              # change for each LED

ser = serial.Serial(PORT, 9600)
time.sleep(2)   # let the Arduino reset

V, I = [], []
print("Turn the knob slowly from 0 to max... (30 seconds)")
start = time.time()
while time.time() - start < 30:
    line = ser.readline().decode().strip()
    try:
        v, i = map(float, line.split(','))
        V.append(v)
        I.append(i)
    except ValueError:
        pass
ser.close()

with open(f'{LED_COLOR}_led.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['voltage_V', 'current_mA'])
    writer.writerows(zip(V, I))

plt.scatter(V, I, s=5)
plt.xlabel('LED Voltage (V)')
plt.ylabel('Current (mA)')
plt.title(f'{LED_COLOR.capitalize()} LED I-V Curve')
plt.grid(True)
plt.savefig(f'{LED_COLOR}_led.png')
plt.show()