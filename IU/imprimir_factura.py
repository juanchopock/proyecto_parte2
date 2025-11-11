from modulos.factura import Factura
from modulos.producto_antibiotico import ProductoAntibiotico
from modulos.control_fertilizantes import ControlFertilizantes
from modulos.control_plagas import  ControlPlagas
from modulos.cliente import Cliente


def imprimir_factura(factura):
    print("nombre del cliente: ",factura.getter_cliente("getter_nombre"))
    print("cedula del cliente: ", factura.getter_cliente("getter_cedula"))
    print("producto antibiotico: ",factura.getter_producto_antibiotico("getter_nombre"))
    print("precio antibiotico: ", factura.getter_producto_antibiotico("getter_precio"))
    print("dosis antibiotico: ", factura.getter_producto_antibiotico("getter_dosis"))
    print("animal: ", factura.getter_producto_antibiotico("getter_animal"))
    print("control fertilizante: ",factura.getter_control_fertilizantes("getter_nombre"))
    print("precio fertilizante:", factura.getter_control_fertilizantes("getter_precio"))
    print("ica: ",factura.getter_control_fertilizantes("getter_ica"))
    print("frecuencia de aplicacion: ",factura.getter_control_fertilizantes("getter_frecuencia_aplicacion"))
    print("ultima aplicacion: ", factura.getter_control_fertilizantes("getter_ultima_aplicacion"))
    print("control plagas:", factura.getter_control_plagas("getter_nombre"))
    print("precio plagas:", factura.getter_control_plagas("getter_precio"))
    print("ica: ",factura.getter_control_plagas("getter_ica"))
    print("frecuencia aplicacion: ", factura.getter_control_plagas("getter_frecuencia_aplicacion"))
    print("carencia: ", factura.getter_control_plagas("getter_carencia"))

