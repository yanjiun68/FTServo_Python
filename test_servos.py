from scservo_sdk import PortHandler, sms_sts, COMM_SUCCESS
import time

PORT = "/dev/ttyACM0"
BAUDRATE = 1000000
SERVO_IDS = [1, 2]

port = PortHandler(PORT)
servo = sms_sts(port)

if not port.openPort():
    raise RuntimeError("Failed to open serial port")

try:
    if not port.setBaudRate(BAUDRATE):
        raise RuntimeError("Failed to set baud rate")

    print("Serial port opened successfully")
    print("Reading both STS3215 servos")

    while True:
        for motor_id in SERVO_IDS:

            position, result, error = servo.ReadPos(motor_id)

            if result == COMM_SUCCESS and error == 0:
                print(
                    f"Servo {motor_id}: "
                    f"Position = {position}"
                )
            else:
                print(
                    f"Servo {motor_id}: "
                    f"Communication failure "
                    f"(result={result}, error={error})"
                )

        print("--------------------------")
        time.sleep(0.5)

except KeyboardInterrupt:
    print("\nStopping communication")

finally:
    port.closePort()
