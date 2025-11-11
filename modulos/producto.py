class Producto():
    def __init__(self,nombre,precio):
        self._nombre = nombre
        self._precio = precio

    def getter_nombre(self):
        return self._nombre

    def getter_precio(self):
        return self._precio

    def setter_nombre(self,nombre_nuevo):
        self._nombre = nombre_nuevo

    def setter_precio(self,precio_nuevo):
        self._precio = precio_nuevo

    def setter_enblanco_producto(self):
        self._nombre = " "
        self._precio = " "
