class Cliente():
    def __init__(self, nombre,cedula):
        self._nombre = nombre
        self._cedula = cedula

    def getter_cedula(self):
        return self._cedula

    def getter_nombre(self):
        return self._nombre

    def setter_nombre(self,nombre):
        self._nombre = nombre

    def setter_cedula(self,cedula):
        self._cedula = cedula

    def setter_enblanco_cliente(self):
        self._cedula = " "
        self._nombre = " "





