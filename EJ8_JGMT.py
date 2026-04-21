# Jonathan Gabriel Morales Torres 10
# Contraseñas

pas = input(" Introduce la ccontraseña a evaluar: ")

lenght = len(pas)

num = any(char.isdigit() for char in pas)

mayus = any(char.isupper() for char in pas)

if lenght >= 12 and num and mayus:
    print("Contraseña fuerte")
elif lenght >= 8 and (num or mayus):
    print("Contraseña moderada, se puede mejorar mucho")
else:
    print("Contraseña débil, se recomienda cambiarla")

print("Longitud de la contraseña: ", lenght)
print("¿Tiene númerps?: ", num)
print("¿Contiene mayúsculas?: ", mayus)