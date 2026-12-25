"""Interactive VibeKey C5 R1 checks for MicroPython ESP32_GENERIC_C5."""

ADDRESS = 0x20
PORT_NAMES = (
    "ACCEPT", "REJECT", "RETRY", "YOLO", "ESC", "VOICE", "ENC1_SW", "ENC2_SW", "ENC3_SW",
)
ENCODER_PINS = ((0, 1), (4, 5), (11, 12))
QUADRATURE = (0, 1, -1, 0, -1, 0, 0, 1, 1, 0, 0, -1, 0, -1, 1, 0)


def pressed_keys(raw):
    word = raw[0] | (raw[1] << 8)
    return tuple(name for bit, name in enumerate(PORT_NAMES) if not (word & (1 << bit)))


def input_test(seconds=15):
    """Read the expander and rotate each encoder during the test."""
    from machine import Pin, SoftI2C
    from time import sleep_ms, ticks_add, ticks_diff, ticks_ms

    bus = SoftI2C(sda=Pin(2), scl=Pin(3), freq=100_000)
    addresses = bus.scan()
    print("I2C scan:", [hex(address) for address in addresses])
    has_expander = ADDRESS in addresses
    if has_expander:
        bus.writeto_mem(ADDRESS, 0x04, b"\x00\x00")
        bus.writeto_mem(ADDRESS, 0x06, b"\xff\xff")
    else:
        print("0x20 absent. Check U1 orientation, 3V3 and I2C pull-ups.")

    channels = tuple((Pin(a, Pin.IN), Pin(b, Pin.IN)) for a, b in ENCODER_PINS)
    previous = [2 * a.value() + b.value() for a, b in channels]
    counts = [0, 0, 0]
    last_report = [0, 0, 0]
    previous_keys = None
    deadline = ticks_add(ticks_ms(), seconds * 1000)
    next_poll = ticks_ms()
    while ticks_diff(deadline, ticks_ms()) > 0:
        for i, (a, b) in enumerate(channels):
            state = 2 * a.value() + b.value()
            counts[i] += QUADRATURE[(previous[i] << 2) | state]
            previous[i] = state
        now = ticks_ms()
        if ticks_diff(now, next_poll) >= 0:
            if has_expander:
                value = pressed_keys(bus.readfrom_mem(ADDRESS, 0x00, 2))
                if value != previous_keys:
                    print("Pressed:", value if value else "none")
                    previous_keys = value
            if counts != last_report:
                print("Encoder edge counts:", counts)
                last_report = counts[:]
            next_poll = ticks_add(now, 25)
        sleep_ms(1)
    print("Final encoder edge counts:", counts)


def rgb_test():
    """Cycle the carrier indicator at low brightness and then turn it off."""
    from machine import Pin
    from neopixel import NeoPixel
    from time import sleep_ms

    pixel = NeoPixel(Pin(27, Pin.OUT), 1)
    try:
        for color in ((20, 0, 0), (0, 20, 0), (0, 0, 20)):
            pixel[0] = color
            pixel.write()
            sleep_ms(450)
    finally:
        pixel[0] = (0, 0, 0)
        pixel.write()
