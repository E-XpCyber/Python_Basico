import random

# Lista de los meses del año
meses_del_ano = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

# Generar un índice aleatorio entre 0 y 11 (incluidos)
indice_aleatorio = random.randint(0, len(meses_del_ano) - 1)

# Obtener el mes correspondiente al índice aleatorio
mes_aleatorio = meses_del_ano[indice_aleatorio]

# Imprimir el mes aleatorio
print(f"El mes aleatorio es: {mes_aleatorio.capitalize()} 📅")