# Jonathan Gabriel Morales Torres
# Sistema de clasificación de temperatura

temp = int(input("Escribe la temperatura en C: "))

if temp >= 35:
    print("Alerta: calor extremo")
elif temp >= 26 and temp <= 35:
    print("Hace calor")
elif temp >= 6 and temp <= 15:
    print("Hace frío")
else:
    print("Alerta: frío extremo")