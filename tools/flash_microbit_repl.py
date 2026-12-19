"""Write self_project/microbit/main.py to the micro:bit through its REPL.

This bypasses the MICROBIT mass-storage copy problem. Close any serial
terminal that is using the micro:bit port first.

Usage:
    python self_project/flash_microbit_repl.py
"""

import time
from pathlib import Path

import serial
import serial.tools.list_ports


def find_microbit():
    for port in serial.tools.list_ports.comports():
        text = "{} {} {}".format(
            port.device, port.description, port.hwid or ""
        ).upper()
        if "0D28" in text or "MICRO:BIT" in text or "MICROBIT" in text:
            return port.device
    return None


def drain(ser, seconds=0.3):
    end = time.time() + seconds
    data = b""
    while time.time() < end:
        chunk = ser.read(ser.in_waiting or 1)
        if chunk:
            data += chunk
    return data


def main():
    port = find_microbit()
    if port is None:
        print("micro:bit port not found. Available ports:")
        for p in serial.tools.list_ports.comports():
            print(" ", p.device, p.description, p.hwid)
        return 1

    source = Path(__file__).resolve().parent.parent / "src" / "microbit" / "main.py"
    data = source.read_bytes()
    literal = repr(data)
    print("micro:bit port:", port)
    print("Source bytes:", len(data))

    ser = serial.Serial(port, 115200, timeout=1)
    time.sleep(0.5)

    # Stop any running program and get a normal REPL prompt.
    ser.write(b"\x03\r\n")
    time.sleep(0.5)
    drain(ser)
    ser.write(b"\x03\r\n")
    time.sleep(0.5)
    drain(ser)

    # Enter raw REPL.
    ser.write(b"\x01")
    time.sleep(0.5)
    print("raw REPL:", repr(drain(ser, 0.5)))

    nl = chr(10)
    code = (
        "import os" + nl +
        "try:" + nl +
        "    os.remove('/main.py')" + nl +
        "except OSError:" + nl +
        "    pass" + nl +
        "data = " + literal + nl +
        "with open('main.py', 'wb') as f:" + nl +
        "    f.write(data)" + nl +
        "print('WROTE', len(data))" + nl
    )
    ser.write(code.encode("ascii"))
    time.sleep(0.2)
    ser.write(b"\x04")  # execute
    time.sleep(1.0)
    result = drain(ser, 2.0)
    print("write result:", repr(result[-200:]))

    # Exit raw REPL back to normal REPL.
    ser.write(b"\x02")
    time.sleep(0.5)
    drain(ser)

    # Verify the filesystem.
    ser.write(b"import os; print('FILES', os.listdir())\r\n")
    time.sleep(0.5)
    result = drain(ser, 1.0)
    print("files:", repr(result))

    # Reset so the new main.py starts.
    ser.write(b"import machine; machine.reset()\r\n")
    time.sleep(0.5)
    ser.close()
    print("Sent reset. The micro:bit should now run main.py.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
