from modulos.producto import Producto

class ProductoAntibiotico(Producto):
    def __init__(self,nombre,precio,dosis,animal):
        super().__init__(nombre,precio)
        self.dosis = dosis
        self.animal = animal



    def getter_dosis(self):
        return self.dosis

    def getter_animal(self):
        return self.animal

    def setter_dosis(self,dosis_nuevo):
        self.dosis = dosis_nuevo

    def setter_animal(self,animal_nuevo):
        self.animal = animal_nuevo

    def setter_enblanco_antibiotico(self):
        super().setter_enblanco_producto()
        self.dosis = ""
        self.animal = ""

    def catalogo_producto1_antibiotico(self):
        self._nombre = "chocolatico"
        self._precio = 20
        self.dosis = "mucho"
        self.animal = "orca"

    def catalogo_producto2_antibiotico(self):
        self._nombre = "polvos magicos"
        self._precio = 50
        self.dosis = "lo que alcance"
        self.animal = "delfin"

    def catalogo_producto3_antibiotico(self):
        self._nombre = "ega de zapatos"
        self._precio = 70
        self.dosis = "toda la botella"
        self.animal = "oso"

    def catalogo_vacio_antibiotico(self):
        self._nombre = ""
        self._precio = 0
        self.dosis = ""
        self.animal = ""





