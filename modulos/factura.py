from modulos.producto_antibiotico import ProductoAntibiotico
from modulos.control_fertilizantes import ControlFertilizantes
from modulos.control_plagas import  ControlPlagas
from modulos.cliente import Cliente

class Factura():
    def __init__(self,cliente,productoantibiotico,controlfertilizantes,controlplagas):
        self.cliente = cliente
        self.producto_antibiotico = productoantibiotico
        self.control_fertilizantes = controlfertilizantes
        self.control_plagas = controlplagas

    def setter_enblanco_factura(self):
        self.cliente.setter.enblanco_cliente()
        self.producto_antibiotico.setter.enblanco_antibiotico()
        self.control_fertilizantes.setter.enblanco_control_fertilizantes()
        self.control_plagas.setter.enblanco_control_plagas()

    def setter_cliente(self,nueva_cedula,nuevo_nombre):
        self.cliente.setter_cedula(nueva_cedula)
        self.cliente.setter_nombre(nuevo_nombre)

    def setter_producto_antibiotico(self,metodo_producto_antibiotico):
        metodo_producto_antibiotico = getattr(self.producto_antibiotico,metodo_producto_antibiotico,None)
        if callable(metodo_producto_antibiotico):
            metodo_producto_antibiotico()
        else:
            print("no existe el producto")

    def setter_control_fertilizantes(self,metodo_control_fertilizantes):
        metodo_control_fertilizantes = getattr(self.control_fertilizantes,metodo_control_fertilizantes,None)
        if callable(metodo_control_fertilizantes):
            metodo_control_fertilizantes()
        else:
            print("no existe el producto")

    def setter_control_plagas(self,metodo_control_plagas):
        metodo_control_plagas = getattr(self.control_plagas,metodo_control_plagas,None)
        if callable(metodo_control_plagas):
            metodo_control_plagas()
        else:
            print("no existe el producto")

    def getter_cliente(self,getter_cliente):
        getter_cliente = getattr(self.cliente,getter_cliente,None)
        if callable(getter_cliente):
            return getter_cliente()
        else:
            print("error")

    def getter_producto_antibiotico(self,getter_producto_antibiotico):
        getter_producto_antibiotico = getattr(self.producto_antibiotico,getter_producto_antibiotico,None)
        if callable(getter_producto_antibiotico):
            return getter_producto_antibiotico()
        else:
            print("error")

    def getter_control_fertilizantes(self,getter_control_fertilizantes):
        getter_control_fertilizantes = getattr(self.control_fertilizantes,getter_control_fertilizantes,None)
        if callable(getter_control_fertilizantes):
            return getter_control_fertilizantes()
        else:
            print("error")

    def getter_control_plagas(self,getter_control_plagas):
        getter_control_plagas = getattr(self.control_plagas,getter_control_plagas,None)
        if callable(getter_control_plagas):
            return getter_control_plagas()
        else:
            print("error")










