# Muestra un mensaje de bienvenida
print("BIENVENIDOS A ITSE STORE 🛍️")
print("-" * 30)

# Solicitar el precio del producto
precio_producto = int(input("INGRESE EL PRECIO DEL PRODUCTO ESCOGIDO: "))

# Inicializar el descuento y calcular si aplica
descuento = 0.0
if precio_producto > 50:
    descuento = precio_producto * 0.10
    print("¡Se aplicó un descuento del 10%!")
else:
    print("El producto no aplica para descuento. 🤷")
    
# Calcular el total a pagar
total_pagar = precio_producto - descuento

# Imprimir el resumen de la compra
print("-" * 30)
print(f"PRECIO ORIGINAL: ${precio_producto:.2f}")
print(f"DESCUENTO APLICADO: ${descuento:.2f}")
print(f"TOTAL A PAGAR: ${total_pagar:.2f}")
print("-" * 30)