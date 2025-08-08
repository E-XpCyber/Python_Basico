import sys

# La clase Producto define los atributos de un producto.
class Producto:
    def __init__(self, id_producto, nombre, precio):
        self.id = id_producto
        self.nombre = nombre
        self.precio = precio

# La clase Caja_Registradora gestiona los productos y el historial de ventas.
class Caja_Registradora:
    def __init__(self):
        self.productos = []
        self.historial = []

    def agregar_producto(self, id_producto, nombre, precio):
        self.productos.append(Producto(id_producto, nombre, precio))

    def realizar_compra(self, compras):
        total = 0
        for compra_id in compras:
            producto = next((prod for prod in self.productos if prod.id == compra_id), None)

            if producto:
                total += producto.precio
                print(f"Producto: {producto.nombre} - Precio: ${producto.precio}")
            else:
                print(f"\nError: Producto {compra_id} no encontrado")

        nombre_cliente = input("Ingrese su nombre: ")
        self.historial.append({"nombre": nombre_cliente, "productos": compras, "total": total})
        print(f"\nTotal: ${total}")

    def terminar_compra(self):
        print("\n¡GRACIAS POR SU COMPRA! 👋")

    def menu_historial(self):
        while True:
            print("\n" + "="*50)
            print("         📖 HISTORIAL 📖")
            print("="*50)
            print("1. VER HISTORIAL 🔎")
            print("2. SALIR AL MENU PRINCIPAL 🔙")

            opcion = input("\n💠 INGRESE UNA OPCION: ")

            if opcion == '1':
                self.ver_historial()
            elif opcion == '2':
                break
            else:
                print("\n❌ OPCION NO VALIDA, INTENTE DE NUEVO ❌")

    def ver_historial(self):
        if not self.historial:
            print("\nEl historial de compras está vacío.")
        else:
            print("\nHistorial de Compras:")
            for i, venta in enumerate(self.historial):
                productos_ids = ', '.join(str(prod) for prod in venta['productos'])
                print(f"{i + 1}. Nombre: {venta['nombre']} - Productos: {productos_ids} - Total: ${venta['total']:.2f}")

    def menu_total_cobrado(self):
        total = sum(venta["total"] for venta in self.historial)
        print("\nTOTAL COBRADO EN LA CAJA")
        print(f"TOTAL: ${total:.2f}")

    def menu_compras_altas_y_bajas(self):
        compras_altas = sum([1 for compra in self.historial if compra['total'] > 10.00])
        compras_bajas = sum([1 for compra in self.historial if compra['total'] <= 10.00])

        print("\nCOMPRAS ALTAS Y BAJAS")
        print(f"Compras altas (> $10.00): {compras_altas}")
        print(f"Compras bajas (<= $10.00): {compras_bajas}")

def menu_principal():
    caja_registradora = Caja_Registradora()
    
    while True:
        print("\n" + "="*50)
        print("🛒 SUPERMERCADO EL DESCUENTAZZZO 📉")
        print("         MENU PRINCIPAL")
        print("="*50)
        print("1. 💠 AGREGAR PRODUCTO")
        print("2. 💠 REALIZAR COMPRA")
        print("3. 💠 TERMINAR COMPRA")
        print("4. 💠 VER HISTORIAL")
        print("5. 💠 VER TOTAL COBRADO")
        print("6. 💠 COMPRAS REALIZADAS")
        print("7. 💠 SALIR")

        opcion = input("\nIngrese una opción: ")

        if opcion == '1':
            id_producto = input("Ingrese el ID del producto: ")
            nombre = input("Ingrese el nombre del producto: ")
            precio = float(input("Ingrese el precio del producto: "))
            caja_registradora.agregar_producto(int(id_producto), nombre, precio)
        elif opcion == '2':
            compras_str = input("Ingrese los IDs de los productos separados por espacios: ")
            compras = [int(id_str) for id_str in compras_str.split()]
            caja_registradora.realizar_compra(compras)
        elif opcion == '3':
            caja_registradora.terminar_compra()
        elif opcion == '4':
            caja_registradora.menu_historial()
        elif opcion == '5':
            caja_registradora.menu_total_cobrado()
        elif opcion == '6':
            caja_registradora.menu_compras_altas_y_bajas()
        elif opcion == '7':
            print("Saliendo del programa. ¡Hasta luego! 👋")
            sys.exit()
        else:
            print("\n❌ OPCION NO VALIDA")

menu_principal()