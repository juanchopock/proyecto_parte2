import unittest

from modulos.producto_antibiotico import ProductoAntibiotico
from modulos.producto import Producto





class TestProductoAntibiotico(unittest.TestCase):
    def setUp(self):
        self.producto_antibiotico = ProductoAntibiotico("alcohol",50000,"cuando se sienta triste","humano")

    def test_getter_producto_antibiotico(self):
        self.assertEqual(self.producto_antibiotico.getter_nombre(), "alcohol")
        self.assertEqual(self.producto_antibiotico.getter_precio(), 50000)
        self.assertEqual(self.producto_antibiotico.getter_dosis(), "cuando se sienta triste")
        self.assertEqual(self.producto_antibiotico.getter_animal(), "humano")

    def test_setter_producto_antibiotico(self):
        self.producto_antibiotico.setter_nombre("amor")
        self.assertEqual(self.producto_antibiotico.getter_nombre(), "amor")
        self.producto_antibiotico.setter_precio(10000)
        self.assertEqual(self.producto_antibiotico.getter_precio(), 10000)
        self.producto_antibiotico.setter_dosis("13va")
        self.assertEqual(self.producto_antibiotico.getter_dosis(), "13va")
        self.producto_antibiotico.setter_animal("cada horita")
        self.assertEqual(self.producto_antibiotico.getter_animal(), "cada horita")

    def test_herencia_producto_antibiotico(self):
        self.assertTrue(isinstance(self.producto_antibiotico,Producto))





if __name__ == '__main__':
    unittest.main()
