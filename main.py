from machine import Pin
from time import sleep_ms


# =========================
# LEDs
# =========================

blue = Pin(32, Pin.OUT)
yellow = Pin(33, Pin.OUT)
green = Pin(25, Pin.OUT)
red = Pin(26, Pin.OUT)


# =========================
# Buttons
# =========================

button_in = Pin(16, Pin.IN, Pin.PULL_UP)
button_out = Pin(22, Pin.IN, Pin.PULL_UP)


# =========================
# Parking Settings
# =========================

MAX_CARS = 15
cars = 0


# =========================
# Functions
# =========================

def update_state_leds():
    # Garage has free space
    if cars < MAX_CARS:
        green.value(1)
        red.value(0)

    # Garage is full
    else:
        green.value(0)
        red.value(1)


def blink_yellow():
    yellow.value(1)
    sleep_ms(300)
    yellow.value(0)


def blink_blue():
    blue.value(1)
    sleep_ms(300)
    blue.value(0)


# =========================
# Initial State
# =========================

blue.value(0)
yellow.value(0)

update_state_leds()

print("Future Mall Parking System")
print("Cars:", cars)


# =========================
# Main Loop
# =========================

while True:

    # -------------------------
    # Entry Button
    # -------------------------

    if button_in.value() == 0:

        # Garage is not full
        if cars < MAX_CARS:

            cars += 1

            blink_yellow()
            update_state_leds()

            print("Car entered")
            print("Cars:", cars)

        # Garage is full
        else:

            print("Entry ignored - Garage is full")
            print("Cars:", cars)

        # Wait until button is released
        while button_in.value() == 0:
            sleep_ms(20)


    # -------------------------
    # Exit Button
    # -------------------------

    if button_out.value() == 0:

        # Garage is not empty
        if cars > 0:

            cars -= 1

            blink_blue()
            update_state_leds()

            print("Car exited")
            print("Cars:", cars)

        # Garage is empty
        else:

            print("Exit ignored - Garage is empty")
            print("Cars:", cars)

        # Wait until button is released
        while button_out.value() == 0:
            sleep_ms(20)


    sleep_ms(20)