from django.test import TestCase

class UnemiTest(TestCase):
    def test_evaluacion_automatica(self):
        """Una prueba simple que siempre pasa para validar el pipeline de CI"""
        valor_esperado = 10
        valor_obtenido = 5 + 5
        self.assertEqual(valor_esperado, valor_obtenido)