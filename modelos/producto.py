class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self._id = id_producto  # Atributo único
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # Métodos Getters y Setters
    def get_id(self): return self._id
    
    def get_nombre(self): return self._nombre
    def set_nombre(self, nombre): self._nombre = nombre
    
    def get_cantidad(self): return self._cantidad
    def set_cantidad(self, cantidad): self._cantidad = cantidad
    
    def get_precio(self): return self._precio
    def set_precio(self, precio): self._precio = precio

    def to_dict(self):
        """Prepara el objeto para ser guardado en formato JSON."""
        return {
            "id": self._id,
            "nombre": self._nombre,
            "cantidad": self._cantidad,
            "precio": self._precio
        }

    def __str__(self):
        return f"[ID: {self._id}] {self._nombre} | Stock: {self._cantidad} | Precio: ${self._precio:.2f}"
