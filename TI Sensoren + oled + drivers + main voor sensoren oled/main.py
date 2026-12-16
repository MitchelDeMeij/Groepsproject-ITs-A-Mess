from machine import Pin
import time
import moisturesensor
import IR_sensor
import oled
import servo

lampje = Pin("LED", Pin.OUT)

oled.toon_start()
time.sleep(2)

while True:
    vochtigheid = moisturesensor.lees_vochtigheid()
    persoon = IR_sensor.check_persoon()
    snelheid = moisturesensor.bereken_sproeier(vochtigheid, persoon)

    if persoon == True:
        lampje.on()
    else:
        lampje.off()

    servo.beweeg_sproeier(snelheid)
    oled.toon_data(vochtigheid, persoon, snelheid)
    print("Vochtigheid:", vochtigheid, "Persoon:", persoon, "Sproeier:", snelheid)
    time.sleep(0.3)
