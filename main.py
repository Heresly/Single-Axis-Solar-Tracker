from time import monotonic_ns, sleep
from math import sqrt, ceil, pi
from adafruit_circuitplayground.express import cpx
import board
import pwmio
import analogio
from adafruit_motor import servo

# Servo Initilization
pwm = pwmio.PWMOut(board.A2, frequency=50, duty_cycle = 4915)
servo = servo.Servo(pwm, min_pulse=750, max_pulse=2250)

# Servo Parameters
servoAngleFloor = 55 
servoAngleCiel = 145 
servo.angle = (servoAngleFloor + servoAngleCiel)/2
servoAngleIncrement = 3
threshold = .05

# Sensors Intilization
left_sensor = analogio.AnalogIn(board.A0)
right_sensor = analogio.AnalogIn(board.A1)
voltage_read = analogio.AnalogIn(board.A6)

# Main function to recalculate servo angle
def findSun():
    # Voltage reading from the solar panel
    panel_voltage = voltage_read.value * 3.3 / 65536 * 3.0
    print(panel_voltage)
  
    lSensorRatio = round(left_sensor.value/65536, 2)
    rSensorRatio = round(right_sensor.value/65536, 2)
    
    while abs(lSensorRatio - rSensorRatio) > threshold:
        sleep(.1)
        lSensorRatio = round(left_sensor.value/65536, 2)
        rSensorRatio = round(right_sensor.value/65536, 2)
        print(f"Left Sensor: {left_sensor.value} || Right Sensor: {right_sensor.value} || Ratios: {lSensorRatio} & {rSensorRatio}")
        servoAngle = servo.angle
        if lSensorRatio > rSensorRatio and servoAngle > servoAngleFloor:
            servo.angle = servo.angle - servoAngleIncrement
        elif rSensorRatio > lSensorRatio and servoAngle < servoAngleCiel:
            servo.angle = servo.angle + servoAngleIncrement
        
while True:
    findSun()
