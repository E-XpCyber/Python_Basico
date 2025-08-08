# Definición de la tarifa por hora y el porcentaje de impuestos
TARIFA_POR_HORA = 14.00
PORCENTAJE_IMPUESTOS = 0.09

# Solicitar al usuario la cantidad de horas trabajadas
horas_trabajadas = int(input("Ingrese la cantidad de horas trabajadas: "))

# Calcular el sueldo bruto (horas * tarifa)
sueldo_bruto = horas_trabajadas * TARIFA_POR_HORA

# Calcular el descuento por impuestos (sueldo bruto * 9%)
descuento_impuestos = sueldo_bruto * PORCENTAJE_IMPUESTOS

# Calcular el sueldo neto (sueldo bruto - descuento)
sueldo_neto = sueldo_bruto - descuento_impuestos

# Imprimir el sueldo bruto y neto con formato de moneda
print("-" * 30)
print(f"El sueldo bruto es de: ${sueldo_bruto:.2f}")
print(f"El sueldo neto es de: ${sueldo_neto:.2f}")
print("-" * 30)