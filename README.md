# 🤖 Showcase de Agentes con Ollama y LangChain

Este proyecto es una demostración educativa de cómo funcionan los agentes de IA usando Ollama (local) con LangChain y herramientas básicas.

## 📋 Requisitos Previos

1. **Python 3.8 o superior**
2. **Ollama instalado** en tu sistema

## 🚀 Instalación

### Paso 1: Instalar Ollama

Si aún no tienes Ollama instalado:

**En Windows/Mac/Linux:**
```bash
# Descarga desde: https://ollama.ai/download
# O usando curl:
curl -fsSL https://ollama.com/install.sh | sh
```

### Paso 2: Descargar el modelo llama3.2:3b

```bash
ollama pull llama3.2:3b
```

### Paso 3: Instalar dependencias de Python

```bash
pip install -r requirements.txt
```

## ▶️ Ejecución

```bash
python src/main.py
```

## 🔧 Herramientas Incluidas

El showcase incluye 4 herramientas básicas para demostración:

1. **Calculadora** - Realiza operaciones matemáticas básicas
2. **Obtener Fecha/Hora** - Obtiene la fecha y hora actual
3. **Convertir Temperatura** - Convierte entre Celsius, Fahrenheit y Kelvin
4. **Buscar Información** - Simula búsqueda de información (datos estáticos)

## 📚 Conceptos Demostrados

- ✅ Definición de herramientas personalizadas con `@tool`
- ✅ Configuración de modelos Ollama locales
- ✅ Creación de agentes con `create_tool_calling_agent`
- ✅ Ejecución de agentes con `AgentExecutor`
- ✅ El agente decide autónomamente qué herramienta usar
- ✅ Manejo de múltiples llamadas a herramientas en una sola consulta

## 🔄 Modificar el Showcase

### Agregar una nueva herramienta:

```python
@tool
def mi_nueva_herramienta(parametro: str) -> str:
    """
    Descripción de lo que hace la herramienta.
    
    Args:
        parametro: Descripción del parámetro
    """
    # Tu lógica aquí
    return "resultado"

# Agregar a la lista de tools
tools = [
    calculadora,
    obtener_fecha_hora,
    convertir_temperatura,
    buscar_informacion,
    mi_nueva_herramienta,  # Nueva herramienta
]
```

### Cambiar el modelo:

```python
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0,
)
```

## 🐛 Solución de Problemas

**Error: "Ollama no está ejecutándose"**
```bash
# Inicia el servicio de Ollama
ollama serve
```

**Error: "Modelo no encontrado"**
```bash
# Asegúrate de haber descargado el modelo
ollama pull llama3.2:3b
```

**Error de importación de LangChain**
```bash
# Reinstala las dependencias
pip install --upgrade -r requirements.txt
```

## 📖 Recursos Adicionales

- [Documentación de Ollama](https://ollama.ai/)
- [Documentación de LangChain](https://python.langchain.com/)
- [Guía de Agentes en LangChain](https://python.langchain.com/docs/modules/agents/)

## 💡 Notas para Estudiantes

- El modelo phi3.5:3.8b es ligero y rápido, ideal para demostraciones
- El parámetro `verbose=True` muestra el "pensamiento" del agente
- Las herramientas son simples intencionalmente para enfocarse en el concepto
- Experimenta agregando tus propias herramientas

--