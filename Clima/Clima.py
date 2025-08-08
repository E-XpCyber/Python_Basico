# Muestra un mensaje de bienvenida
print("BIENVENIDOS A TU SITIO METEOROLÓGICO ☀️")
print("-" * 30)

# Solicita la temperatura al usuario
temperatura = int(input("INGRESA LOS GRADOS CENTÍGRADOS: "))
print("-" * 30)

# Clasifica el clima según la temperatura
if temperatura < 0:
    print(f"❄️ ¡El clima es ártico con {temperatura} grados! Prepara el abrigo.")
elif temperatura <= 10:
    print(f"🧥 Clima muy frío con {temperatura} grados, si sales, no olvides tu abrigo.")
elif temperatura <= 20:
    print(f"🌬️ Clima frío con {temperatura} grados, abrígate bien.")
elif temperatura <= 30:
    print(f"😎 Día hermoso con {temperatura} grados, ¡disfruta del clima!")
elif temperatura <= 40:
    print(f"🥵 Clima caliente con {temperatura} grados, no tomes mucho sol.")
else:
    print(f"🔥 ¡Clima MUY caliente con {temperatura} grados! ¡Un excelente día para ir a la playa!")