from scservo_sdk import PortHandler, sms_sts, COMM_SUCCESS

PORT = "/dev/ttyACM0"
BAUDRATE = 1000000

OLD_ID = 1
NEW_ID = 2
ID_REGISTER = 5

port = PortHandler(PORT)
servo = sms_sts(port)

if not port.openPort():
    raise RuntimeError("Cannot open serial port")

def check(result, error):
    if result != COMM_SUCCESS or error != 0:
        raise RuntimeError(
            f"Communication failed: {result}, error: {error}"
        )

try:
    if not port.setBaudRate(BAUDRATE):
        raise RuntimeError("Cannot set baud rate")

    # Verify existing servo ID
    position, result, error = servo.ReadPos(OLD_ID)
    check(result, error)

    print(f"Found servo ID {OLD_ID}")

    # Unlock EEPROM
    result, error = servo.unLockEprom(OLD_ID)
    check(result, error)

    # Change servo ID
    result, error = servo.write1ByteTxRx(
        OLD_ID, ID_REGISTER, NEW_ID
    )

    print(f"ID write result: {result}, error: {error}")

    # Verify new ID
    position, result, error = servo.ReadPos(NEW_ID)
    check(result, error)

    # Lock EEPROM using new ID
    result, error = servo.LockEprom(NEW_ID)
    check(result, error)

    print(f"Servo ID changed to {NEW_ID}")

finally:
    port.closePort()
