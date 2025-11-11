import unittest

from modulos.control_plagas import ControlPlagas
from modulos.producto_control import ProductoControl




class TestControlPlagas(unittest.TestCase):
    def setUp(self):
         self.control_plagas = ControlPlagas("puchichi", 35000,"33ass","cada fin de semana", "cuando quiera")

    def test_getter_control_plagas(self):
        self.assertEqual(self.control_plagas.getter_nombre(), "puchichi")
        self.assertEqual(self.control_plagas.getter_precio(), 35000)
        self.assertEqual(self.control_plagas.getter_ica(), "33ass")
        self.assertEqual(self.control_plagas.getter_frecuencia_aplicacion(), "cada fin de semana")
        self.assertEqual(self.control_plagas.getter_carencia(), "cuando quiera")

    def test_setter_control_plagas(self):
        self.control_plagas.setter_nombre("agua sucia")
        self.assertEqual(self.control_plagas.getter_nombre(), "agua sucia")
        self.control_plagas.setter_precio(1000)
        self.assertEqual(self.control_plagas.getter_precio(), 1000)
        self.control_plagas.setter_ica("1010")
        self.assertEqual(self.control_plagas.getter_ica(), "1010")
        self.control_plagas.setter_frecuencia_aplicacion("cuando estes solito")
        self.assertEqual(self.control_plagas.getter_frecuencia_aplicacion(), "cuando estes solito")
        self.control_plagas.setter_carencia("mañana")
        self.assertEqual(self.control_plagas.getter_carencia(), "mañana")


    def test_herencia_control_plagas(self):
        self.assertTrue(isinstance(self.control_plagas,ProductoControl))

    def test_precionegativo_control_plagas(self):
        self.assertFalse(self.control_plagas.getter_precio() < 0)



if __name__ == '__main__':
    unittest.main()
