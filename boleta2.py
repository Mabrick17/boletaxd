boleta = []


def agregar_producto(nombre , precio):
    producto = {"nombre": nombre, "precio": precio}
    boleta.append(producto)
    print(f"producto '{nombre}' agregado correctamente.")

def calcular_total ():
    total = 0
    for producto in boleta:
        total = total + producto["precio"]
    return total

def mostrar_boleta():
    if len(boleta) == 0:
        print("la boleta esta vacia.")
    else:
        print("\n-----BOLETA-----")
        for producto in boleta:
            print(f"{producto['nombre']} - ${producto['precio']}")
        print(f"TOTAL: ${calcular_total()}")
        print("----------------")

def actualizar_precio(nombre, nuevo_precio):
    for producto in boleta:
        if producto["nombre"] == nombre:
            producto["precio"] = nuevo_precio
            print(f"precio de '{nombre}' actualizado a ${nuevo_precio}.")
            return
        print(f"producto '{nombre}' no encontrado.")

def eliminar_producto(nombre):
    for producto in boleta:
        if producto["nombre"] == nombre:
            boleta.remove(producto)
            print(f"producto '{nombre}' eliminado corretamente.")
            return
        print(f"producto '{nombre}' no encontrado.")

while True:

    print("\n===MENU BOLETA===")
    print("1.- agregar un producto:")
    print("2.- mostrar boleta:")
    print("3.- actualizar precio:")
    print("4.- eliminar produycto:")
    print("5.- calcular total:")
    print("6.- salir")

    opcion = input("seleccione una opcion:")

    if opcion == "1":
     nombre = input("nombre del producto: ")
     precio = int(input("precio"))
     agregar_producto(nombre, precio)
     input("precione ENTER para continuar")
    elif opcion == "2":
        mostrar_boleta()
        input("precione ENTER para continuar")
    elif opcion == "3":
        nombre = input("producto que desea actualizar: ")
        nuevo_precio = int(input("nuevo precio: "))
        actualizar_precio(nombre, nuevo_precio)
        input("precione ENTER para continuar")
    elif opcion == "4":
        nombre = input("producto que desea elimunar: ")
        eliminar_producto(nombre)
        input("precione ENTER para continuar")
    elif opcion == "5":
        print(f"total actuial: ${calcular_total()}")
        input("precione ENTER para continuar")
    elif opcion == "6":
        print("GRACIAS POR USAR NUESTRO MENU , VUELVA PRONTO.")

    else:
        print("opcion invalida")