from modulos.producto import Producto

class ProductoControl(Producto):
    def __init__(self,nombre,precio,ica,frecuencia_aplicacion):
        super().__init__(nombre,precio)
        self._ica = ica
        self._frecuencia_aplicacion = frecuencia_aplicacion


    def setter_ica(self,ica_nuevo):
        self._ica = ica_nuevo


    def setter_frecuencia_aplicacion(self,frecuencia_nuevo):
        self._frecuencia_aplicacion = frecuencia_nuevo

    def getter_ica(self):
        return self._ica

    def getter_frecuencia_aplicacion(self):
        return self._frecuencia_aplicacion

    def setter_enblanco_producto_control(self,nombre):
        super().setter_enblanco_producto()
        self._ica = " "
        self._frecuencia_aplicacion = " "






