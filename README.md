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

### Paso 3: Crear entorno virtual y activarlo

**En Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

**En Windows:**
```cmd
python -m venv venv
.\venv\Scripts\activate.bat
```

### Paso 4: Instalar dependencias de Python

```bash
pip install -r requirements.txt
```

## ▶️ Ejecución

### Paso 1: Asegúrate de que Ollama esté ejecutándose
```bash
ollama serve
```

### Paso 2: Ejecuta el showcase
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

1. **Crear el archivo de la herramienta** en `src/tools/`:
```python
# src/tools/mi_herramienta.py
from langchain.tools import tool

@tool
def mi_nueva_herramienta(parametro: str) -> str:
    """
    Descripción de lo que hace la herramienta.
    
    Args:
        parametro: Descripción del parámetro
    """
    # Tu lógica aquí
    return "resultado"
```

2. **Agregar a `src/tools/__init__.py`**:
```python
from .mi_herramienta import mi_nueva_herramienta

__all__ = [
    "calculadora",
    "obtener_fecha_hora", 
    "convertir_temperatura",
    "buscar_informacion",
    "mi_nueva_herramienta"  # Nueva herramienta
]
```

3. **Importar en `src/main.py`**:
```python
from tools import (
    calculadora,
    obtener_fecha_hora,
    convertir_temperatura,
    buscar_informacion,
    mi_nueva_herramienta  # Nueva herramienta
)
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

# Verifica que el modelo esté instalado
ollama list
```

**Error de importación de LangChain**
```bash
# Reinstala las dependencias
pip install --upgrade -r requirements.txt
```

**Error: "does not support tools"**
- Este error ocurre cuando el modelo no soporta herramientas
- Asegúrate de usar `llama3.2:3b` que sí las soporta
- Otros modelos compatibles: `qwen2.5:3b`, `mistral:7b`

**Error con PowerShell en Windows**
```cmd
# En lugar de .ps1, usa el archivo .bat
.\venv\Scripts\activate.bat

# O cambia la política de ejecución (como administrador):
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 📖 Recursos Adicionales

- [Documentación de Ollama](https://ollama.ai/)
- [Documentación de LangChain](https://python.langchain.com/)
- [Guía de Agentes en LangChain](https://python.langchain.com/docs/modules/agents/)

## 💡 Notas para Estudiantes

- El modelo llama3.2:3b es ligero (~2GB) y soporta herramientas, ideal para demostraciones
- El parámetro `verbose=True` muestra el "pensamiento" del agente
- Las herramientas son simples intencionalmente para enfocarse en el concepto
- Experimenta agregando tus propias herramientas
- Si tienes problemas con PowerShell, usa `.\venv\Scripts\activate.bat` en lugar de `.ps1`

--