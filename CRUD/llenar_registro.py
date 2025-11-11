from modulos.factura import Factura
from modulos.producto_antibiotico import ProductoAntibiotico
from modulos.control_fertilizantes import ControlFertilizantes
from modulos.control_plagas import  ControlPlagas
from modulos.cliente import Cliente


def llenar_registro(factura,modulo_antibiotico,modulo_controlfertilizante,modulo_controlplaga):
    factura.setter_producto_antibiotico(modulo_antibiotico)
    factura.setter_control_fertilizantes(modulo_controlfertilizante)
    factura.setter_control_plagas(modulo_controlplaga)



