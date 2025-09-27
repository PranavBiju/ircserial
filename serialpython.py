import serial
import time

ser = serial.Serial('/dev/ttyUSB0', 115200)

while True:
    v = 0.3    
    w = 0.1    
    cmd = f"{v},{w}\n"
    ser.write(cmd.encode())
    time.sleep(0.1)