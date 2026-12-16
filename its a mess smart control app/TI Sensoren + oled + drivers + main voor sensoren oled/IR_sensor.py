from machine import Pin
import time

beweging_sensor = Pin(15, Pin.IN, Pin.PULL_DOWN)
laatst_gezien = 0


def check_persoon():
    global laatst_gezien
    nu = time.ticks_ms()
    if beweging_sensor.value() == 1:
        laatst_gezien = nu
        return True
    if laatst_gezien != 0 and nu - laatst_gezien < 1500:
        return True
    return False
