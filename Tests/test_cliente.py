import unittest


from modulos.cliente import Cliente


class TestCliente(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente("jose",123)

    def test_getter_cliente(self):
        self.assertEqual(self.cliente.getter_nombre(),"jose")
        self.assertEqual(self.cliente.getter_cedula(),123)

    def test_setter_cliente(self):
        self.cliente.setter_nombre("maria")
        self.assertEqual(self.cliente.getter_nombre(), "maria")
        self.cliente.setter_cedula(123)
        self.assertEqual(self.cliente.getter_cedula(), 123)

    def test_sololetras_nombre(self):
        self.assertFalse(self.cliente.getter_nombre().isdigit())

    def test_solonumeros_cedula(self):
        self.assertTrue(type(self.cliente.getter_cedula()) is int)


if __name__ == '__main__':
    unittest.main()
