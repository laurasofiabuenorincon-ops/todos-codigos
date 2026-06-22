import unittest
from operaciones import sumar
from operaciones import es_par
from operaciones import factorial
from operaciones import ordenar_lista
from operaciones import es_palindromo
from operaciones import fibonacci
from operaciones import potencia
from operaciones import es_primo
from operaciones import buscar_elemento

class TestOperaciones(unittest.TestCase):

    def test_sumar(self):
        resultado_1 = sumar(2, 3)
        resultado_2 = sumar(-1, 5)
        resultado_3 = sumar(0, 0)

        self.assertEqual(resultado_1, 5)
        self.assertEqual(resultado_2, 4)    
        self.assertEqual(resultado_3, 0)
    
    def test_es_par(self):
        resultado_1 = es_par(4)
        resultado_2 = es_par(7)
        resultado_3 = es_par(0)

        self.assertTrue(resultado_1)
        self.assertFalse(resultado_2)    
        self.assertTrue(resultado_3)
    
    def test_factorial(self):
        resultado_1 = factorial(5)
        resultado_2 = factorial(0)
        resultado_3 = factorial(1)

        self.assertEqual(resultado_1, 120)
        self.assertEqual(resultado_2, 1)    
        self.assertEqual(resultado_3, 1)

        with self.assertRaises(ValueError):
            factorial(-5)
    
    def test_ordenar_lista(self):   
        lista = [3, 1, 4, 2]
        resultado = ordenar_lista(lista)
        self.assertEqual(resultado, [1, 2, 3, 4])

        lista_vacia = []
        resultado_vacio = ordenar_lista(lista_vacia)
        self.assertEqual(resultado_vacio, [])

        lista_ordenada = [1, 2, 3]
        resultado_ordenada = ordenar_lista(lista_ordenada)
        self.assertEqual(resultado_ordenada, [1, 2, 3])

    def test_es_palindromo(self):
        resultado_1 = es_palindromo("oso")
        resultado_2 = es_palindromo("Hola")
        resultado_3 = es_palindromo("A")
        resultado_4 = es_palindromo("anilina")

        self.assertTrue(resultado_1)
        self.assertFalse(resultado_2)   
        self.assertTrue(resultado_3)
        self.assertTrue(resultado_4)
    
    def test_fibonacci(self):
        resultado_1 = fibonacci(5)
        resultado_2 = fibonacci(0)
        resultado_3 = fibonacci(1)
        resultado_4 = fibonacci(2)

        self.assertEqual(resultado_1, [0, 1, 1, 2, 3])
        self.assertEqual(resultado_2, [])
        self.assertEqual(resultado_3, [0])
        self.assertEqual(resultado_4, [0, 1])

        # Test para un número negativo
        resultado_negativo = fibonacci(-5)
        self.assertEqual(resultado_negativo, [])

    def test_potencia(self):
        resultado_1 = potencia(2, 3)
        resultado_2 = potencia(5, 0)
        resultado_3 = potencia(0, 5)

        self.assertEqual(resultado_1, 8)
        self.assertEqual(resultado_2, 1)    
        self.assertEqual(resultado_3, 0)

        with self.assertRaises(ValueError):
            potencia(2, -3)
    
    def test_es_primo(self):    
        resultado_1 = es_primo(7)
        resultado_2 = es_primo(4)
        resultado_3 = es_primo(1)
        resultado_4 = es_primo(-5)

        self.assertTrue(resultado_1)
        self.assertFalse(resultado_2)    
        self.assertFalse(resultado_3)
        self.assertFalse(resultado_4)
    
    def test_buscar_elemento(self):
        lista = [1, 2, 3, 4, 5]
        elemento = 3
        resultado = buscar_elemento(lista, elemento)
        self.assertEqual(resultado, 2)  # 3 está en la posición 2

        elemento_no_encontrado = 6
        resultado_no_encontrado = buscar_elemento(lista, elemento_no_encontrado)
        self.assertEqual(resultado_no_encontrado, -1)

        lista_vacia = []
        resultado_vacia = buscar_elemento(lista_vacia, elemento)
        self.assertEqual(resultado_vacia, -1)

if __name__ == '__main__':
    unittest.main()