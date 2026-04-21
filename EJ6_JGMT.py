# Jonathan Gabriel Morales Torres 10
# Diagnóstico de computadora

comp = int(input("¿La computadora enciende? \n 1. Sí \n 2. No \n R//"))
enc = 0
img = 0
tg = 0
if comp == 1:
    enc = int(input("¿Enciende CON pitidos al encender? \n 1. Sí \n 2. No \n R//"))
    if enc == 1:
        img = int(input("¿Logra ver la imagen en pantalla? \n 1. Sí \n 2. No \n R//"))
        if img == 1:
            print("Diagnóstico exitoso, siga dando seguimiento para quitar el pitido próximamente")
        elif img == 2:
            print("Fallo en sistema, puede ser la tarjeta de video Ó los cables de video")
        else: print("Opción no válida")
    elif enc == 2:
            print("Diagnóstico exitoso, no falla nada")
    else:
        print("Opción no válida")
elif comp == 2:
    elc = int(input("¿Logró identificar el problema de luz? \n 1. Sí \n 2. No \n R//"))
    if elc == 1:
        tg = int(input("¿Sirve la GPU o componente del Hardware? \n 1. Sí \n 2. No \n R//"))
        if tg == 1:
            print("Intente encenderla de nuevo con los componentes YA limpios")
    if elc == 2:
        print("DIagnóstico fallido, llevar con otro experto")

else:
    print("Opción no válida")