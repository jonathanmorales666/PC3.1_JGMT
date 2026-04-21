# Jonathan Gabriel Morales Torres 10
# Ticket de soporte
from operator import is_not

area = input("Escriba en qué área es el problema: (/software/hardware/red): ").lower()
peso = input("¿Gravedad del asunto? (baja/media/alta): ").lower()

if area == "software" and peso == "alta":
    print("Ticket: Prioridad crítica. Escalar a desarrolladores senior.")
elif area == "software" and peso == "media":
    print("Ticket: Prioridad alta. Resolver en menos de 24 horas.")
elif area == "hardware" and peso == "alta":
    print("Ticket: Prioridad critica. Enviar equipo de reparación. ")
elif area == "hardware" and peso == "media":
    print("Ticket: Prioridad alta. Evaluación remota.")
elif area == "red" and peso == "alta":
    print("Ticket: Prioridad crítica. Escalar a administradores de red.")
elif area == "red" and peso == "media":
    print("Ticket: Prioridad alta. Diagnóstico inmediato.")
else:
    print("Ticket: Prioridad normal. Programar revision en 48 horas.")