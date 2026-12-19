# Project Robot2 - micro:bit V2 receiver and car controller
#
# Runs on the micro:bit V2 with the Yahboom Tinybit MicroPython firmware.
# The K210 sends frames such as:
#   $08Y01#  face 1 recognised
#   $08Y02#  face 2 recognised
#   $08Y03#  face 3 recognised
#   $08N-1#  unknown face
#   $08N-2#  no face
#
# The K210 UART must be wired to micro:bit P1/P2:
#   K210 TX -> micro:bit P2
#   K210 RX -> micro:bit P1
#   GND common

from microbit import button_a, button_b, display, Image, pin1, pin2, sleep, uart

try:
    import tinybit
    HAS_CAR = True
except ImportError:
    HAS_CAR = False

uart.init(
    baudrate=115200,
    bits=8,
    parity=None,
    stop=1,
    tx=pin1,
    rx=pin2,
)

display.scroll("READY", delay=60, wait=False)

buffer = b""

while True:
    data = uart.read()
    if data:
        buffer += data
        if len(buffer) > 64:
            buffer = buffer[-64:]

        while b"#" in buffer:
            end = buffer.find(b"#")
            start = buffer.rfind(b"$", 0, end)
            if start < 0:
                buffer = buffer[end + 1:]
                continue

            raw = buffer[start + 1:end]
            buffer = buffer[end + 1:]

            try:
                text = raw.decode()
            except Exception:
                continue

            if text.startswith("08Y") and len(text) >= 5:
                try:
                    face_id = int(text[3:5])
                except Exception:
                    continue
                if 1 <= face_id <= 3:
                    display.show(face_id)

            elif text == "08N-1":
                display.show(Image.NO)

            elif text == "08N-2":
                display.clear()

    if button_a.was_pressed() and HAS_CAR:
        tinybit.car_run(120)
        sleep(800)
        tinybit.car_stop()

    if button_b.was_pressed() and HAS_CAR:
        tinybit.car_stop()

    sleep(20)
