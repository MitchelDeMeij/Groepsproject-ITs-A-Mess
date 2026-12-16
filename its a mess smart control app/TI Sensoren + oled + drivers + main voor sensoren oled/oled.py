from machine import Pin, I2C
from ssd1306 import SSD1306_I2C

i2c = I2C(0, scl=Pin(17), sda=Pin(16))
scherm = SSD1306_I2C(128, 64, i2c)


def toon_start():
    scherm.fill(0)
    scherm.text("SMART FARM", 0, 2)
    scherm.hline(0, 14, 128, 1)
    scherm.text("Opstarten...", 0, 25)
    scherm.show()


def toon_data(vochtigheid, persoon, snelheid):
    scherm.fill(0)
    scherm.text("SMART FARM", 0, 2)
    scherm.hline(0, 14, 128, 1)
    scherm.text("Vocht: " + str(vochtigheid) + "%", 0, 22)

    if persoon == True:
        scherm.text("IR: PERSOON!", 0, 36)
    else:
        scherm.text("IR: Niemand", 0, 36)

    if snelheid > 0:
        scherm.text("Sproei: " + str(snelheid) + "%", 0, 50)
    else:
        scherm.text("Sproei: UIT", 0, 50)

    scherm.show()
