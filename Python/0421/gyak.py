'''Írj programot, mely beolvassa egy derékszögű háromszög két befogóját, és megadja az átfogójának
a hosszát! Az átfogót 2 tizedesjeggyel add meg!'''

import math

'''befogo1 = float(input("1.befogó:"))
befogo2 = float(input("2.befogó:"))

atfogo = math.sqrt(befogo1**2+befogo2**2)

print("Átfogó:",round(atfogo,2))'''

'''Egy X forintba kerülő terméknek Y százalékkal csökkent az ára. Mennyibe kerül most?

termek = int(input("Termék ára:"))
szazalek = int(input("Hány százalékkal csökkent?:"))

uj_ar = termek-(termek*(szazalek/100))

print("Új ár:",uj_ar)

Mekkora annak az egyenlő szárú háromszögnek a területe, melynek alapja 8 cm, szára 5 cm?'''

alap = 8

szár = 5

m = math.sqrt((alap/2)**2+5**2)

terulet = (alap*m/2)

print("Terület:",terulet)