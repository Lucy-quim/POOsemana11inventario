import json
import os
from modelos.producto import Producto

class Inventario:
    def __init__(self, nombre_archivo="inventario.json"):
        self.archivo = nombre_archivo
        # Diccionario: clave=ID, valor=Objeto Producto (Búsqueda O(1))
        self.productos = {}
        self.cargar_desde_archivo()

    def añadir_producto(self, producto):
        if producto.get_id() in self.productos:
            return False
        self.productos[producto.get_id()] = producto
        return True

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            return True
        return False

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            p = self.productos[id_producto]
            if cantidad is not None: p.set_cantidad(cantidad)
            if precio is not None: p.set_precio(precio)
            return True
        return False

    def buscar_por_nombre(self, nombre):
        # Retorna una lista con las coincidencias
        return [p for p in self.productos.values() if nombre.lower() in p.get_nombre().lower()]

    def obtener_todos(self):
        return list(self.productos.values())

    # --- Gestión de Archivos ---
    def guardar_en_archivo(self):
        try:
            # Serialización: Objetos -> Diccionarios -> JSON
            datos = {id_p: p.to_dict() for id_p, p in self.productos.items()}
            with open(self.archivo, 'w', encoding='utf-8') as f:
                json.dump(datos, f, indent=4)
        except Exception as e:
            print(f"Error al guardar datos: {e}")

    def cargar_desde_archivo(self):
        if os.path.exists(self.archivo):
            try:
                with open(self.archivo, 'r', encoding='utf-8') as f:
                    datos = json.load(f)
                    for d in datos.values():
                        # Deserialización: Diccionario -> Objeto Producto
                        p = Producto(d['id'], d['nombre'], d['cantidad'], d['precio'])
                        self.productos[p.get_id()] = p
            except Exception as e:
                print(f"Error al cargar datos: {e}")
