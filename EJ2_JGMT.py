# Jonathan Gabriel Morales Torres 10
# Resultados en competencia
from queue import PriorityQueue

print(" -- BIENVENIDO A LAS CALIFICACIONES -- ")
ps = int(input("Escriba en qué lugar quedó acontinuación: "))

if ps == 1:
    print("¡Felicidades, ganaste la medalla de oro!")
elif ps == 2:
    print("¡Bien hecho! Medalla de plata.")
elif ps == 3 :
    print("¡Buen esfuerzo! Medalla de bronce.")
elif ps >= 4:
    print("Buen intento, gracias por participar...")
else:
    print("Posición no válida")