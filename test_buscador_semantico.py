import unittest

import numpy as np

from buscador_semantico import DOCUMENTOS, buscar, vectorizar


class TestBuscador(unittest.TestCase):
    def test_orden_y_productos_punto(self):
        resultados = buscar("Quiero aprender a programar IA")
        documentos, puntuaciones = zip(*resultados)
        self.assertEqual(documentos, tuple(DOCUMENTOS[i] for i in (0, 2, 1, 3)))
        np.testing.assert_allclose(puntuaciones, [0.77, 0.71, 0.20, 0.12])

    def test_consultas_por_tema(self):
        for consulta, indice in [("fragancias", 1), ("Python y Docker", 2), ("PROYECCIÓN", 3)]:
            with self.subTest(consulta=consulta):
                self.assertEqual(buscar(consulta)[0][0], DOCUMENTOS[indice])

    def test_promedia_cada_perfil_una_vez(self):
        np.testing.assert_allclose(vectorizar("IA, ia, programar y Docker"), [0.7, 0.05, 0.55])

    def test_sin_terminos_conocidos(self):
        for consulta in ("", "astronomía", "familia"):
            with self.subTest(consulta=consulta), self.assertRaises(ValueError):
                buscar(consulta)
