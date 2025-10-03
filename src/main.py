"""
🤖 Showcase de Agentes con Ollama y LangChain

Este archivo demuestra cómo crear y usar agentes de IA con herramientas personalizadas.

CONFIGURACIÓN DE OLLAMA:
- Por defecto se conecta a http://localhost:11434 (puerto estándar de Ollama)
- Asegúrate de tener Ollama ejecutándose: ollama serve
- Modelo requerido: llama3.2:3b (instalar con: ollama pull llama3.2:3b)
- Si Ollama corre en otra URL/puerto, modifica la función configurar_modelo()
"""
import sys
import os
from typing import List

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from langchain_ollama import ChatOllama
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import BaseTool

# Importar nuestras herramientas personalizadas
from tools import (
    calculadora,
    obtener_fecha_hora,
    convertir_temperatura,
    buscar_informacion
)


def configurar_modelo(base_url: str = "http://localhost:11434") -> ChatOllama:
    """
    Configura el modelo de Ollama para usar con el agente.
    
    Args:
        base_url: URL base donde está corriendo Ollama (por defecto: http://localhost:11434)
    
    Returns:
        ChatOllama: Instancia del modelo configurado
    """
    print("🔧 Configurando modelo Ollama...")
    
    try:
        llm = ChatOllama(
            model="llama3.2:3b",
            temperature=0,
            base_url=base_url,
        )
        print("✅ Modelo llama3.2:3b configurado correctamente")
        print(f"🌐 Conectando a Ollama en: {base_url}")
        return llm
    except Exception as e:
        print(f"❌ Error al configurar el modelo: {e}")
        print("💡 Asegúrate de que:")
        print("   1. Ollama esté ejecutándose: ollama serve")
        print("   2. El modelo esté instalado: ollama pull llama3.2:3b")
        print(f"   3. Ollama esté corriendo en {base_url}")
        print("   4. Si Ollama corre en otra URL, pásala como parámetro a configurar_modelo()")
        sys.exit(1)


def crear_prompt() -> ChatPromptTemplate:
    """
    Crea el prompt template para el agente.
    
    Returns:
        ChatPromptTemplate: Template configurado para el agente
    """
    return ChatPromptTemplate.from_messages([
        ("system", """Eres un asistente amigable que responde preguntas basicas con tu contexto, además eres muy útil con acceso a varias herramientas. 
        
Tienes las siguientes herramientas disponibles:
- Calculadora: para operaciones matemáticas
- Obtener fecha/hora: para información temporal
- Convertir temperatura: para conversiones entre escalas
- Buscar información: para consultas de conocimiento general

Usa las herramientas cuando sea necesario para responder las preguntas del usuario.
Siempre explica qué herramienta vas a usar y por qué.
Responde en español de manera clara y amigable."""),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])


def configurar_herramientas() -> List[BaseTool]:
    """
    Configura la lista de herramientas disponibles para el agente.
    
    Returns:
        List[BaseTool]: Lista de herramientas configuradas
    """
    tools = [
        calculadora,
        obtener_fecha_hora,
        convertir_temperatura,
        buscar_informacion,
    ]
    
    #print("🛠️  Herramientas configuradas:")
    #for i, tool in enumerate(tools, 1):
    #    print(f"   {i}. {tool.name}: {tool.description}")
    
    return tools


def crear_agente(llm: ChatOllama, tools: List[BaseTool], prompt: ChatPromptTemplate) -> AgentExecutor:
    """
    Crea el agente con las herramientas y configuración especificadas.
    
    Args:
        llm: Modelo de lenguaje configurado
        tools: Lista de herramientas disponibles
        prompt: Template de prompt para el agente
    
    Returns:
        AgentExecutor: Agente configurado y listo para usar
    """
    print("🤖 Creando agente...")
    
    # Crear el agente
    agent = create_tool_calling_agent(llm, tools, prompt)
    
    # Crear el executor del agente
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,  # Muestra el "pensamiento" del agente
        handle_parsing_errors=True,
        max_iterations=10,
        return_intermediate_steps=True
    )
    
    print("✅ Agente creado exitosamente")
    return agent_executor


def mostrar_bienvenida():
    """Muestra el mensaje de bienvenida del showcase."""
    print("=" * 60)
    print("🤖 SHOWCASE DE AGENTES CON OLLAMA Y LANGCHAIN")
    print("=" * 60)
    print()
    print("¡Bienvenido al showcase de agentes de IA!")
    print("Este agente tiene acceso a 4 herramientas:")
    print("  📊 Calculadora")
    print("  ⏰ Fecha y Hora") 
    print("  🌡️  Convertidor de Temperatura")
    print("  🔍 Búsqueda de Información")
    print()
    print("Ejemplos de consultas que puedes hacer:")
    print("  • ¿Cuánto es 25 * 4 + 10?")
    print("  • ¿Qué hora es?")
    print("  • Convierte 25°C a Fahrenheit")
    print("  • ¿Qué es Python?")
    print("  • ¿Cuál es la fecha de hoy y cuánto es 100 dividido por 4?")
    print()
    print("Escribe 'salir', 'exit', 'quit' para terminar.")
    print("=" * 60)
    print()


def ejecutar_showcase():
    """
    Función principal que ejecuta el showcase interactivo.
    """
    try:
        # Mostrar bienvenida
        mostrar_bienvenida()
        
        # Configurar componentes
        llm = configurar_modelo()
        tools = configurar_herramientas()
        prompt = crear_prompt()
        agent_executor = crear_agente(llm, tools, prompt)
        
        print("🚀 ¡Showcase listo! Puedes empezar a hacer preguntas.\n")
        
        # Loop interactivo
        while True:
            try:
                # Obtener input del usuario
                user_input = input("👤 Tú: ").strip()
                
                # Verificar si el usuario quiere salir
                if user_input.lower() in ['salir', 'exit', 'quit']:
                    print("\n👋 ¡Gracias por probar el showcase! Hasta luego.")
                    break
                
                # Verificar que el input no esté vacío
                if not user_input:
                    print("Por favor, escribe una pregunta o 'salir' para terminar.")
                    continue
                
                print(f"\n🤖 Agente procesando: '{user_input}'")
                print("-" * 50)
                
                # Ejecutar el agente
                response = agent_executor.invoke({"input": user_input})
                
                print("-" * 50)
                print(f"🤖 Respuesta final: {response['output']}")
                print("\n" + "=" * 60 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Showcase interrumpido. ¡Hasta luego!")
                break
            except Exception as e:
                print(f"\n❌ Error durante la ejecución: {e}")
                print("Intenta con otra pregunta o escribe 'salir' para terminar.\n")
                
    except Exception as e:
        print(f"❌ Error fatal: {e}")
        print("Verifica que Ollama esté ejecutándose y que tengas el modelo llama3.2:3b instalado.")
        sys.exit(1)

if __name__ == "__main__":
    ejecutar_showcase()
