"""
Herramienta para obtener información de fecha y hora actual.
"""
from langchain.tools import tool
from datetime import datetime
import locale


@tool
def obtener_fecha_hora(formato: str = "completo") -> str:
    """
    Obtiene la fecha y hora actual en diferentes formatos.
    
    Args:
        formato: Tipo de formato deseado. Opciones:
                - "completo": Fecha y hora completas
                - "fecha": Solo la fecha
                - "hora": Solo la hora
                - "timestamp": Timestamp Unix
    
    Returns:
        str: La fecha/hora en el formato solicitado
    """
    try:
        ahora = datetime.now()
        
        if formato.lower() == "fecha":
            return f"Fecha actual: {ahora.strftime('%d/%m/%Y')}"
        elif formato.lower() == "hora":
            return f"Hora actual: {ahora.strftime('%H:%M:%S')}"
        elif formato.lower() == "timestamp":
            return f"Timestamp: {int(ahora.timestamp())}"
        else:  # formato completo por defecto
            return f"Fecha y hora actual: {ahora.strftime('%d/%m/%Y %H:%M:%S')}"
    
    except Exception as e:
        return f"Error al obtener fecha/hora: {str(e)}"
