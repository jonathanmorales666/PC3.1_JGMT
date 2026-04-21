# Jonathan Gabriel Morales Torres 10
# Calculadora del super

monto = float(input("Escriba el total de su monto: "))

if monto >= 500:
    print("Tuvo un descuento del 20%, total a pagar: Q.", monto*0.80)
elif monto >= 300 and monto <= 500:
    print("Tuvo un descuento del 16%, total a pagar: Q.", monto*0.85)
elif monto >= 100 and monto <=299:
    print("Tuvo un descuento del 10%, total a pagar: Q.", monto*0.90)
else:
    print("Total a pagar: Q.", monto)