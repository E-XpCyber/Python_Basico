def calcular_pago(horas_trabajadas, paga_por_hora):
    """Calcula el pago total de un trabajador, considerando horas extras
    con tarifa doble y triple.
    """
    pago_normal = 0
    pago_extra = 0

    if horas_trabajadas > 48:
        # Pago normal por las primeras 40 horas
        pago_normal = 40 * paga_por_hora
        # Pago extra doble por las siguientes 8 horas (de 40 a 48)
        pago_extra_doble = 8 * paga_por_hora * 2
        # Pago extra triple por las horas restantes (más de 48)
        pago_extra_triple = (horas_trabajadas - 48) * paga_por_hora * 3
        pago_extra = pago_extra_doble + pago_extra_triple
    elif horas_trabajadas > 40:
        # Pago normal por las primeras 40 horas
        pago_normal = 40 * paga_por_hora
        # Pago extra doble por las horas restantes (de 40 a 48)
        pago_extra = (horas_trabajadas - 40) * paga_por_hora * 2
    else:
        # Pago normal si no hay horas extras
        pago_normal = horas_trabajadas * paga_por_hora
    
    return pago_normal + pago_extra

# Solicitar los datos del trabajador
horas_trabajadas = float(input("Ingrese las horas trabajadas en una semana: "))
paga_por_hora = float(input("Ingrese la paga por hora: "))

# Calcular y mostrar el pago total
pago_total = calcular_pago(horas_trabajadas, paga_por_hora)
print(f"El total a pagar al trabajador es: ${pago_total:.2f}")