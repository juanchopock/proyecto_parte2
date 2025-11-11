import unittest

from modulos.producto_control import ProductoControl
from modulos.producto import Producto


class TestProductoControl(unittest.TestCase):
    def setUp(self):
        self.producto_control = ProductoControl("bilirubina", 3000, "20AAA","todos los dias")

    def test_getter_producto_control(self):
        self.assertEqual(self.producto_control.getter_nombre(),"bilirubina")
        self.assertEqual(self.producto_control.getter_precio(),3000)
        self.assertEqual(self.producto_control.getter_ica(),"20AAA")
        self.assertEqual(self.producto_control.getter_frecuencia_aplicacion(),"todos los dias")

    def test_setter_producto_control(self):
        self.producto_control.setter_nombre("amor")
        self.assertEqual(self.producto_control.getter_nombre(),"amor")
        self.producto_control.setter_precio(10000)
        self.assertEqual(self.producto_control.getter_precio(),10000)
        self.producto_control.setter_ica("13va")
        self.assertEqual(self.producto_control.getter_ica(),"13va")
        self.producto_control.setter_frecuencia_aplicacion("cada horita")
        self.assertEqual(self.producto_control.getter_frecuencia_aplicacion(),"cada horita")

    def test_herencia_producto_control(self):
        self.assertTrue(isinstance(self.producto_control,Producto))

    def test_valoresnegativos_producto_control(self):
        self.assertFalse(self.producto_control.getter_precio() < 0)





if __name__ == '__main__':
    unittest.main()
