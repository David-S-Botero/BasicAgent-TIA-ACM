"""
Herramienta de calculadora para operaciones matemáticas básicas.
"""
from langchain.tools import tool
import operator


@tool
def calculadora(operacion: str) -> str:
    """
    Realiza operaciones matemáticas básicas como suma, resta, multiplicación y división.
    
    Args:
        operacion: Expresión matemática como string (ej: "2+2", "10*5", "15/3")
    
    Returns:
        str: El resultado de la operación matemática
    """
    try:
        # Diccionario de operadores seguros
        ops = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '**': operator.pow
        }
        
        # Evaluar la expresión de forma segura
        # Solo permitir números, operadores básicos y paréntesis
        allowed_chars = set('0123456789+-*/.() ')
        if not all(c in allowed_chars for c in operacion):
            return "Error: Solo se permiten números y operadores básicos (+, -, *, /, **)"
        
        resultado = eval(operacion)
        return f"El resultado de {operacion} es: {resultado}"
    
    except ZeroDivisionError:
        return "Error: No se puede dividir por cero"
    except Exception as e:
        return f"Error en la operación: {str(e)}"
