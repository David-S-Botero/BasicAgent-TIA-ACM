"""
Herramienta para convertir temperaturas entre diferentes escalas.
"""
from langchain.tools import tool


@tool
def convertir_temperatura(temperatura: float, desde: str, hacia: str) -> str:
    """
    Convierte temperatura entre Celsius, Fahrenheit y Kelvin.
    
    Args:
        temperatura: Valor numérico de la temperatura a convertir
        desde: Escala de origen ("celsius", "fahrenheit", "kelvin")
        hacia: Escala de destino ("celsius", "fahrenheit", "kelvin")
    
    Returns:
        str: La temperatura convertida con explicación
    """
    try:
        desde = desde.lower()
        hacia = hacia.lower()
        
        # Convertir todo a Celsius primero
        if desde == "celsius":
            celsius = temperatura
        elif desde == "fahrenheit":
            celsius = (temperatura - 32) * 5/9
        elif desde == "kelvin":
            celsius = temperatura - 273.15
        else:
            return f"Error: Escala '{desde}' no reconocida. Use: celsius, fahrenheit, kelvin"
        
        # Convertir de Celsius a la escala destino
        if hacia == "celsius":
            resultado = celsius
            unidad = "°C"
        elif hacia == "fahrenheit":
            resultado = (celsius * 9/5) + 32
            unidad = "°F"
        elif hacia == "kelvin":
            resultado = celsius + 273.15
            unidad = "K"
        else:
            return f"Error: Escala '{hacia}' no reconocida. Use: celsius, fahrenheit, kelvin"
        
        return f"{temperatura}° {desde.title()} = {resultado:.2f}{unidad}"
    
    except Exception as e:
        return f"Error en conversión de temperatura: {str(e)}"
