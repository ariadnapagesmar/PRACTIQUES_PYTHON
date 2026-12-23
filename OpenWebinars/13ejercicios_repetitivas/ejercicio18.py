# Hacer un programa que muestre un cronómetro, indicando las horas, minutos y segundos.

import os
import time

for hora in range(0, 24):
    for minut in range(0, 60):
        for segon in range(0, 60):
            os.system("clear")
            print(f"{hora}:{minut}:{segon}")
            time.sleep(1)