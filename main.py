from modelos.producto import Producto
from servicios.inventario import Inventario

def menu():#inicio del menu
    sistema = Inventario()#carga los datos del archivo JSON de inmediato
 #el menu utiliza un bucle
    while True:
        print("\n--- GESTIÓN DE INVENTARIO AVANZADO MI TIeNDA LPQ---")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todo el inventario")
        print("6. Salir (Guardar cambios)")
        
        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            id_p = input("ID único: ")
            nom = input("Nombre: ")
            cant = int(input("Cantidad: "))
            prec = float(input("Precio: "))
            if sistema.añadir_producto(Producto(id_p, nom, cant, prec)):
                print(">>> Producto guarado correctamente.")
            else:
                print(">>> Error: El ID ya existe.")

        elif opcion == "2":
            id_p = input("ID del producto a eliminar: ")
            if sistema.eliminar_producto(id_p):
                print(">>> Producto eliminado.")
            else:
                print(">>> Error: ID no encontrado.")

        elif opcion == "3":
            id_p = input("ID del producto a actualizar: ")
            print("(Deje vacío para no modificar)")
            c = input("Nueva cantidad: ")
            p = input("Nuevo precio: ")
    #es una actualizacion inteligente
            nueva_cant = int(c) if c != "" else None
            nuevo_prec = float(p) if p != "" else None
            
            if sistema.actualizar_producto(id_p, nueva_cant, nuevo_prec):
                print(">>> Producto actualizado.")
            else:
                print(">>> Error: ID no encontrado.")
#recibe una lista de objetos y los imprime uno por uno
        elif opcion == "4":
            nom = input("Nombre a buscar: ")
            resultados = sistema.buscar_por_nombre(nom)
            if resultados:
                for p in resultados: print(p)
            else:
                print(">>> No se encontraron coincidencias.")

        elif opcion == "5":
            lista = sistema.obtener_todos()
            if not lista:
                print(">>> El inventario esta vacio.")
            else:
                for p in lista: print(p)

        elif opcion == "6":
            sistema.guardar_en_archivo()
            print(">>> Datos guardados. Saliendo del sistema mi TIENDA LPQ ¡Vuelva pronto!...")
            break
        else:
            print(">>> Opción no válida.")
#esta linea asegura que el menu solo se ejecute si 
#abres este archivo directamente y no si lo importas desde otro lugar
if __name__ == "__main__":
    menu()
