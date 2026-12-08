"""Testes de propriedades matemáticas da reflexão."""
import unittest
import numpy as np
from imagem_espelhada import imagem_espelhada

class TesteReflexao(unittest.TestCase):
    def test_exemplo_inclinado(self):
        v = [[1], [2], [2]]
        a = [[1], [0], [1]]
        b = [[1], [1], [0]]
        np.testing.assert_allclose(imagem_espelhada(v, a, b), [[3], [0], [0]], atol=1e-12)

    def test_propriedades(self):
        rng = np.random.default_rng(42)
        for n in (2, 3, 4, 10):
            with self.subTest(n=n):
                v, a, b = (rng.normal(size=(n, 1)) for _ in range(3))
                r = imagem_espelhada(v, a, b)
                np.testing.assert_allclose(np.linalg.norm(r), np.linalg.norm(v), atol=1e-12)
                np.testing.assert_allclose(imagem_espelhada(r,a,b), v, atol=1e-12)
                np.testing.assert_allclose(np.hstack((a,b)).T @ (v-r), 0, atol=1e-12)
                q = 2*a - 3*b
                np.testing.assert_allclose(imagem_espelhada(q,a,b), q, atol=1e-12)

    def test_dependencia(self):
        with self.assertRaises(ValueError):
            imagem_espelhada([[1],[2]], [[1],[2]], [[2],[4]])

    def test_formato(self):
        with self.assertRaises(ValueError):
            imagem_espelhada([1,2], [[1],[0]], [[0],[1]])

if __name__ == '__main__':
    unittest.main()
