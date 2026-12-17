from scservo_sdk import PortHandler, sms_sts, COMM_SUCCESS
import time

PORT = "/dev/ttyACM0"

BAUDRATES = [
    1000000,
    500000,
    250000,
    128000,
    115200,
    76800,
    57600,
    38400
]

port = PortHandler(PORT)
servo = sms_sts(port)

if not port.openPort():
    raise RuntimeError("Cannot open serial port")

try:
    for baud in BAUDRATES:

        if not port.setBaudRate(baud):
            continue

        print(f"\nScanning baud rate: {baud}")

        for motor_id in range(254):

            model, result, error = servo.ping(motor_id)

            if result == COMM_SUCCESS:
                print(
                    f"FOUND: ID={motor_id}, "
                    f"Baud={baud}, "
                    f"Model={model}, "
                    f"Error={error}"
                )

            time.sleep(0.005)

finally:
    port.closePort()

print("\nScan completed")
