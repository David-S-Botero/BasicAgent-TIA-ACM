"""
Herramienta para simular búsqueda de información con datos estáticos.
"""
from langchain.tools import tool


@tool
def buscar_informacion(consulta: str) -> str:
    """
    Simula una búsqueda de información devolviendo datos estáticos predefinidos.
    
    Args:
        consulta: Término o frase a buscar
    
    Returns:
        str: Información relevante encontrada o mensaje de no encontrado
    """
    # Base de datos simulada de información
    base_datos = {
        "python": "Python es un lenguaje de programación de alto nivel, interpretado y de propósito general. Creado por Guido van Rossum en 1991.",
        "ia": "La Inteligencia Artificial (IA) es la simulación de procesos de inteligencia humana por parte de máquinas, especialmente sistemas informáticos.",
        "langchain": "LangChain es un framework para desarrollar aplicaciones basadas en modelos de lenguaje. Facilita la creación de cadenas y agentes de IA.",
        "ollama": "Ollama es una herramienta que permite ejecutar modelos de lenguaje grandes localmente de manera fácil y eficiente.",
        "agentes": "Los agentes de IA son sistemas que pueden percibir su entorno, tomar decisiones y actuar de forma autónoma para alcanzar objetivos específicos.",
        "machine learning": "El Machine Learning es una rama de la IA que permite a las máquinas aprender y mejorar automáticamente a partir de la experiencia.",
        "deep learning": "Deep Learning es un subconjunto del machine learning que utiliza redes neuronales artificiales con múltiples capas.",
        "programacion": "La programación es el proceso de crear instrucciones para que una computadora realice tareas específicas.",
        "algoritmos": "Un algoritmo es un conjunto finito de instrucciones bien definidas para resolver un problema o realizar una tarea.",
        "datos": "Los datos son información procesada o sin procesar que puede ser utilizada para análisis, toma de decisiones o almacenamiento."
    }
    
    consulta_lower = consulta.lower()
    
    # Buscar coincidencias exactas o parciales
    for clave, valor in base_datos.items():
        if clave in consulta_lower or consulta_lower in clave:
            return f"📚 Información sobre '{consulta}':\n{valor}"
    
    # Si no se encuentra información específica
    return f"🔍 No se encontró información específica sobre '{consulta}' en la base de datos. Esta es una simulación con datos limitados sobre: {', '.join(base_datos.keys())}"
