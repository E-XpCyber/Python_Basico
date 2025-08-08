import math

horas_trabajadas = float(input("Ingrese las horas trabajadas: "))
pago_por_hora = float(input("Ingrese el pago por hora: "))

horas_extras = horas_trabajadas - 40
pago_horas_extras = 0

if horas_extras <= 8:
    pago_horas_extras = pago_por_hora * 2
else:
    pago_horas_extras = pago_por_hora * 2 + (horas_extras - 8) * pago_por_hora * 3

pago_total = pago_por_hora * 40 + pago_horas_extras

print("El pago total es de: $", pago_total)
