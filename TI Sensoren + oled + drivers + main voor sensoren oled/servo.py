from machine import Pin, PWM

servo = PWM(Pin(21))
servo.freq(50)

stand = 5000
richting = 1

def beweeg_sproeier(snelheid):
    global stand, richting

    if snelheid == 0:
        servo.duty_u16(0)
    else:
        if snelheid > 60:
            stap = 400
        elif snelheid > 30:
            stap = 250
        else:
            stap = 120

        stand = stand + (richting * stap)

        if stand >= 7500:
            stand = 7500
            richting = -1
        if stand <= 2500:
            stand = 2500
            richting = 1

        servo.duty_u16(stand)



