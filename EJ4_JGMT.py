# Jonathan Gabriel Morales Torres 10
# Acceso al parque

est = float(input("Escriba su edad en metros: "))
acomp = 0

if est >= 1.30:
    print("Pase adelante, disfrute :)")
elif est >= 1.20 and est <= 1.29:
    acomp = bool(input("¿Trae un aompañante? \n 1. SÍ \n 2.NO \n R//"))
    if acomp == 1:
        print("Puede pasar con su acompañante, vaya con precaución")
    elif acomp == 2:
        print("No puede entrar sol@, regrese pronto...")
    else:
        print("Número erróneo, ingrese otro")
elif est < 1.20:
    print("No puede entrar, regrese muy pronto")
