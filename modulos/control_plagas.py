from modulos.producto_control import ProductoControl

class ControlPlagas(ProductoControl):
    def __init__(self,nombre,precio,ica,frecuencia_aplicacion,carencia):
        super().__init__(nombre,precio,ica,frecuencia_aplicacion)
        self.carencia = carencia

    def getter_carencia(self):
        return self.carencia

    def setter_carencia(self,carencia_nuevo):
        self.carencia = carencia_nuevo

    def setter_enblanco_plagas(self):
        super().setter_enblanco_producto_control()
        self.carencia = " "

    def catalogo_producto1_plagas(self):
        self._nombre = "chichi"
        self._precio = 333
        self._ica = "123sd"
        self._frecuencia_aplicacion = "casi siempre"
        self.carencia = "de ganas"

    def catalogo_producto2_plagas(self):
        self._nombre = "anan"
        self._precio = 3424
        self._ica = "fet32t"
        self._frecuencia_aplicacion = "por los laditos"
        self.carencia = "de todo"

    def catalogo_vacio_plagas(self):
        self._nombre = " "
        self._precio = 0
        self._ica = " "
        self._frecuencia_aplicacion = " "
        self.carencia = " "









