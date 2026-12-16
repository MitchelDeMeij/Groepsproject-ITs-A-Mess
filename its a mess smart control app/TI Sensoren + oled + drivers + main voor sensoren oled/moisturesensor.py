from machine import ADC
import time

sensor = ADC(26)

droog = 44000
nat = 20000


def lees_vochtigheid():
    totaal = 0
    for i in range(5):
        totaal = totaal + sensor.read_u16()
        time.sleep(0.01)
    gemiddelde = totaal / 5

    procent = (droog - gemiddelde) * 100 / (droog - nat)
    if procent < 0:
        procent = 0
    if procent > 100:
        procent = 100
    return int(procent)


def bereken_sproeier(vochtigheid, persoon):
    if persoon == True:
        return 0
    if vochtigheid >= 60:
        return 0
    snelheid = (60 - vochtigheid) * 100 / 60
    snelheid = int(snelheid)
    if snelheid < 10:
        snelheid = 10
    if snelheid > 100:
        snelheid = 100
    return snelheid
