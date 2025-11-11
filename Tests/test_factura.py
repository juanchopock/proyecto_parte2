import unittest

from modulos.cliente import Cliente
from modulos.control_fertilizantes import ControlFertilizantes
from modulos.control_plagas import ControlPlagas
from modulos.factura import Factura
from modulos.producto_antibiotico import ProductoAntibiotico


class TestFactura(unittest.TestCase):
    def setUp(self):
        cliente = Cliente("Juan",123213233)
        antibiotico = ProductoAntibiotico("alcohol",50000,"cuando se sienta triste","humano")
        plagas = ControlPlagas("puchichi", 35000,"33ass","cada fin de semana", "cuando quiera")
        fertilizantes = ControlFertilizantes("popis de perro",50000,"3231A","cada luna llena","ayer")
        self.factura = Factura(cliente,antibiotico,fertilizantes,plagas)
    def test_getter_cliente(self):
        self.assertEqual(self.factura.getter_cliente("getter_nombre"),"Juan")

    def test_getter_antibiotico(self):
        self.assertEqual(self.factura.getter_producto_antibiotico("getter_animal"), "humano")

    def test_getter_fertilizantes(self):
        self.assertEqual(self.factura.getter_control_fertilizantes("getter_ultima_aplicacion"),"ayer")

    def test_getter_control_plagas(self):
        self.assertEqual(self.factura.getter_control_plagas("getter_carencia"),"cuando quiera")

    def test_setter_producto_antibiotico(self):
        self.factura.setter_producto_antibiotico("catalogo_producto1_antibiotico")
        self.assertEqual(self.factura.getter_producto_antibiotico("getter_nombre"),"chocolatico")

    def test_setter_control_fertilizantes(self):
        self.factura.setter_control_fertilizantes("catalogo_producto1_fertilizante")
        self.assertEqual(self.factura.getter_control_fertilizantes("getter_nombre"),"popis")

    def test_setter_control_plagas(self):
        self.factura.setter_control_plagas("catalogo_producto1_plagas")
        self.assertAlmostEqual(self.factura.getter_control_plagas("getter_nombre"),"chichi")









if __name__ == '__main__':
    unittest.main()
