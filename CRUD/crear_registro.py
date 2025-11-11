from modulos.factura import Factura
from modulos.producto_antibiotico import ProductoAntibiotico
from modulos.control_fertilizantes import ControlFertilizantes
from modulos.control_plagas import  ControlPlagas
from modulos.cliente import Cliente


def crear_registro(nombre_cliente,cedula_cliente):
    cliente = Cliente(nombre_cliente,cedula_cliente)
    antibiotico = ProductoAntibiotico("","","","")
    fertilizantes = ControlFertilizantes("","","","","")
    plagas = ControlPlagas("","","","","")
    factura = Factura(cliente,antibiotico,fertilizantes,plagas)
    return factura





