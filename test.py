from tarea1 import *

#python -m pytest test.py
#python -m pydoc -w (nombre archivo)

class Test:
    """
    Esta clase utiliza funciones para realizar pruebas unitarias de otros programas.
    La clase contiene las funciones test_1_1, test_1_2, test_2_1, test_2_2,test_3_1, test_3_2, test_4_1 y test_4_2.
    """
    def test_1_1(self):
        """
        Realiza la prueba unitaria del programa calcular_division.
        Args:
            result (Int): Resultado de la ejecución del programa.
            assertEqual (Boolean): comprueba el resultado del programa.
        """
        result = calcular_division(4,2)
        self.assertEqual(result,2)
    
    def test_1_2(self):
        """
        Realiza la prueba unitaria del programa calcular_division.
        Args:
            result (Int): Resultado de la ejecución del programa.
            assertEqual (Boolean): comprueba el resultado del programa.
        """
        result = calcular_division(4,0)
        self.assertEqual(result,Exception)
    
    def test_2_1(self):
        """
        Realiza la prueba unitaria del programa factorial.
        Args:
            result (Int): Resultado de la ejecución del programa.
            assertEqual (Boolean): comprueba el resultado del programa.
        """
        result = factorial(3)
        self.assertEqual(result,6)
    
    def test_2_2(self):
        """
        Realiza la prueba unitaria del programa factorial.
        Args:
            result (Int): Resultado de la ejecución del programa.
            assertEqual (Boolean): comprueba el resultado del programa.
        """
        result = factorial(-2)
        self.assertEqual(result,Exception)
    
    def test_3_1(self):
        """
        Realiza la prueba unitaria del programa busca.
        Args:
            result (Boolean): Resultado de la ejecución del programa.
            assertEqual (Boolean): comprueba el resultado del programa.
        """
        result = busca("a", ("a","b","c"))
        self.assertEqual(result,True)
    
    def test_3_2(self):
        """
        Realiza la prueba unitaria del programa busca.
        Args:
            result (Boolean): Resultado de la ejecución del programa.
            assertEqual (Boolean): comprueba el resultado del programa.
        """
        result = busca("j", ("a","b","c"))
        self.assertEqual(result,False)

    def test_4_1(self):
        """
        Realiza la prueba unitaria del programa obtener_acronimo.
        Args:
            result (Str): Resultado de la ejecución del programa.
            assertEqual (Boolean): comprueba el resultado del programa.
        """
        result = obtener_acronimo("Hola")
        self.assertEqual(result,"H.")
    
    def test_4_2(self):
        """
        Realiza la prueba unitaria del programa obtener_acronimo.
        Args:
            result (Str): Resultado de la ejecución del programa.
            assertEqual (Boolean): comprueba el resultado del programa.
        """
        result = obtener_acronimo("hola a")
        self.assertEqual(result,"h.a.")