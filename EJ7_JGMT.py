# Jonathan Gabriel Morales Torres 10
# Asignación de proyectos

senior = False
exp = int(input("Introduce tus años de experiencia en programacion: "))
tec = input("¿Prefieres trabajar en (backend/frontend/fullstack)? ").lower()

if exp >= 5:
    senior = True
else:
    senior = False

if tec == "backend" and senior:
    print("Proyecto asignado: Microservicios para banca digital. ")
elif tec == "frontend" and senior:
    print("Proyecto asignado: Plataforma de ventas en tiempo real.")
elif tec == "fullstack" and senior:
    print("Proyecto asignado: Sistema ERP completo.")
elif tec == "backend" and not senior:
    print("Proyecto asignado: APIs básicas para e-commerce.")
elif tec == "frontend" and not senior:
    print ("Proyecto asignado: Diseño de landing pages.")
elif tec == "fullstack" and not senior:
    print("Proyecto asignado: Módulo de autenticación de usuarios.")
else:
    print("Tecnología no reconocida")