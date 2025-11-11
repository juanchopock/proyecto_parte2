import unittest

from modulos.producto import Producto



class TestProducto(unittest.TestCase):
    def setUp(self):
        self.producto = Producto("acetaminofen",10000)

    def test_getter_producto(self):
        self.assertEqual(self.producto.getter_nombre(),"acetaminofen")
        self.assertEqual(self.producto.getter_precio(),10000)

    def test_setter_producto(self):
        self.producto.setter_nombre("mariguana")
        self.assertEqual(self.producto.getter_nombre(),"mariguana")
        self.producto.setter_precio(5000)
        self.assertEqual(self.producto.getter_precio(),5000)

    def test_sololetras_nombre(self):
        self.assertFalse(self.producto.getter_nombre().isdigit())

    def test_solonumeros_precio(self):
        self.assertTrue(type(self.producto.getter_precio()) is int)



if __name__ == '__main__':
    unittest.main()
