from modulos.producto_control import ProductoControl

class ControlFertilizantes(ProductoControl):
    def __init__(self,nombre,precio,ica,frecuencia_aplicacion, ultima_aplicacion):
        super().__init__(nombre,precio,ica,frecuencia_aplicacion)
        self.ultima_aplicacion = ultima_aplicacion

    def getter_ultima_aplicacion(self):
        return self.ultima_aplicacion

    def setter_ultima_aplicacion(self,ultima_aplicacion_nuevo):
        self.ultima_aplicacion = ultima_aplicacion_nuevo

    def setter_enblanco_fertilizantes(self):
        super().setter_enblanco_producto_control()
        self.ultima_aplicacion = " "

    def catalogo_producto1_fertilizante(self):
        self._nombre = "popis"
        self._precio = 70
        self._ica = "34324dsfsf"
        self._frecuencia_aplicacion = "si como quieras"
        self.ultima_aplicacion = "hace un minuto"

    def catalogo_producto2_fertilizante(self):
        self._nombre = "vomito de ballena"
        self._precio = 90
        self._ica = "000ass"
        self._frecuencia_aplicacion = "siempre parati"
        self.ultima_aplicacion = "cada vez que me ven"

    def catalogo_vacio_fertilizante(self):
        self._nombre = ""
        self._precio = 0
        self._ica = ""
        self._frecuencia_aplicacion = ""
        self.ultima_aplicacion = ""





