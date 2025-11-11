import unittest
from modulos.control_fertilizantes import ControlFertilizantes
from modulos.producto_control import ProductoControl


class TestControlFertilizantes(unittest.TestCase):
    def setUp(self):
        self.control_fertilizantes = ControlFertilizantes("popis de perro",50000,"3231A","cada luna llena","ayer")


    def test_getter_control_fertilizante(self):
        self.assertEqual(self.control_fertilizantes.getter_nombre(),"popis de perro")
        self.assertEqual(self.control_fertilizantes.getter_precio(),50000)
        self.assertEqual(self.control_fertilizantes.getter_ica(),"3231A")
        self.assertEqual(self.control_fertilizantes.getter_frecuencia_aplicacion(),"cada luna llena")
        self.assertEqual(self.control_fertilizantes.getter_ultima_aplicacion(),"ayer")

    def test_setter_control_fertilizante(self):
        self.control_fertilizantes.setter_nombre("agua sucia")
        self.assertEqual(self.control_fertilizantes.getter_nombre(),"agua sucia")
        self.control_fertilizantes.setter_precio(1000)
        self.assertEqual(self.control_fertilizantes.getter_precio(),1000)
        self.control_fertilizantes.setter_ica("1010")
        self.assertEqual(self.control_fertilizantes.getter_ica(),"1010")
        self.control_fertilizantes.setter_frecuencia_aplicacion("cuando estes solito")
        self.assertEqual(self.control_fertilizantes.getter_frecuencia_aplicacion(),"cuando estes solito")
        self.control_fertilizantes.setter_ultima_aplicacion("mañana")
        self.assertEqual(self.control_fertilizantes.getter_ultima_aplicacion(),"mañana")


    def test_herencia_control_fertilizantes(self):
        self.assertTrue(isinstance(self.control_fertilizantes,ProductoControl))


    def test_valoresnegativos_producto_control(self):
        self.assertFalse(self.control_fertilizantes.getter_precio() < 0)













if __name__ == '__main__':
    unittest.main()
