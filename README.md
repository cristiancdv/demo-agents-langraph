# Demo Agent - AI Workflow con LangGraph y OCR

Este proyecto implementa un sistema de workflow dinámico para procesamiento de documentos, extracción de texto (OCR) y análisis con modelos de lenguaje (LLM), utilizando una arquitectura basada en nodos y grafos definidos en base de datos.

## Tabla de Contenidos

- [Características](#características)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Uso](#uso)
- [Descripción de Componentes](#descripción-de-componentes)
- [Ejemplo de Flujo](#ejemplo-de-flujo)
- [Créditos](#créditos)

---

## Características

- Extracción de texto desde imágenes PDF almacenadas en S3 usando AWS Textract.
- Definición dinámica de nodos, conexiones, prompts y validaciones desde base de datos.
- Ejecución de flujos de trabajo (workflows) mediante grafos de estado con [langgraph](https://github.com/langchain-ai/langgraph).
- Integración con modelos de lenguaje de OpenAI.
- Modularidad y extensibilidad para nuevos tipos de nodos.

## Estructura del Proyecto

```
.
├── main.py
├── requirements.txt
├── Dockerfile.dev
├── .env.example
├── db/
│   └── configDb.py
├── models/
│   ├── base.py
│   ├── connections.py
│   ├── description.py
│   ├── nodes.py
│   ├── prompts.py
│   └── validations.py
├── repositories/
│   ├── CrudConnections.py
│   ├── CrudDescriptions.py
│   ├── CrudNodes.py
│   ├── CrudPrompts.py
│   └── CrudValidations.py
├── schemas/
│   ├── ConnectionSchema.py
│   ├── DescriptionSchema.py
│   ├── NodeSchema.py
│   ├── PromptSchema.py
│   └── ValidationSchema.py
├── Classes/
│   ├── CreateFactoryLangGraph.py
│   ├── CreateNodes.py
│   ├── CreatePrompts.py
│   ├── pruebaLangGraph.py
│   └── typeNodes/
│       ├── ConditionalNode.py
│       ├── ExtractOCRNode.py
│       ├── FormatingNode.py
│       ├── LLMNode.py
│       └── PromptNode.py
├── service/
│   └── createAIWorkflow.py
├── settings/
│   ├── LangGraphState.py
│   ├── openAI.py
│   ├── settings.py
│   └── textTract.py
└── data_example/
    └── example_ia_test.sql
```

## Instalación

1. **Clona el repositorio y entra al directorio:**
   ```sh
   git clone <repo-url>
   cd demo-agent
   ```

2. **Instala las dependencias:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Configura el entorno:**
   - Copia `.env.example` a `.env` y completa los valores necesarios (cadena de conexión a BD, claves de OpenAI y AWS, etc).

4. **(Opcional) Usa Docker para entorno de desarrollo:**
   ```sh
   docker build -f Dockerfile.dev -t demo-agent-dev .
   docker run --env-file .env -it demo-agent-dev
   ```

## Configuración

Completa el archivo `.env` con tus credenciales y parámetros. Ejemplo:

```env
DB_CONNECTION_STRING="postgresql://user:pass@host:port/db"
DB_SCHEMA="test_ai"

OPENAI_API_KEY="sk-..."
OPENAI_MODEL_NAME="gpt-4o-mini"
OPENAI_TEMP=0.1
OPENAI_MAX_TOKENS=4096

TEXTTRACT_MAX_RETRIES=3
TEXTTRACT_CONNECT_TIMEOUT=10
TEXTTRACT_READ_TIMEOUT=60
TEXTTRACT_ACCESS_KEY_ID="..."
TEXTTRACT_SECRET_ACCESS_KEY="..."
REGION_TEXTTRACT="us-east-1"
TEXTTRACT_BUCKET="comprobantes-pdf"

DEBUG=True
```

## Uso

1. **Inicializa la base de datos y ejecuta el workflow:**
   ```sh
   python main.py
   ```

   Esto creará las tablas (si no existen) y ejecutará el flujo de trabajo definido en la base de datos, usando el archivo PDF de ejemplo.

2. **Personaliza el flujo:**
   - Modifica los nodos, conexiones, prompts y validaciones en la base de datos para definir nuevos flujos.

## Descripción de Componentes

- [`main.py`](main.py): Punto de entrada. Inicializa la BD y ejecuta el workflow.
- [`db/configDb.py`](db/configDb.py): Configuración y utilidades de la base de datos.
- [`models/`](models/): Modelos ORM de SQLAlchemy para cada entidad.
- [`repositories/`](repositories/): CRUD para cada entidad de la base de datos.
- [`schemas/`](schemas/): Esquemas Pydantic para validación y serialización.
- [`Classes/CreateFactoryLangGraph.py`](Classes/CreateFactoryLangGraph.py): Construye el grafo de nodos a partir de la BD.
- [`Classes/CreateNodes.py`](Classes/CreateNodes.py): Fábrica de nodos según tipo.
- [`Classes/typeNodes/`](Classes/typeNodes/): Implementación de cada tipo de nodo (OCR, LLM, Prompt, Condicional, Formateo).
- [`settings/`](settings/): Configuración general, integración con OpenAI y AWS Textract.
- [`service/createAIWorkflow.py`](service/createAIWorkflow.py): Orquestador del workflow.
- [`data_example/example_ia_test.sql`](data_example/example_ia_test.sql): Ejemplo de estructura y datos de la base.

## Ejemplo de Flujo

1. **Extracción OCR:** El nodo `extract_ocr` toma una imagen PDF desde S3 y extrae el texto usando AWS Textract.
2. **Prompt Dinámico:** El nodo `prompt` genera un prompt para el LLM usando plantillas y datos extraídos.
3. **LLM:** El nodo `llm` consulta a OpenAI con el prompt generado.
4. **Condición:** El nodo `condition` evalúa la respuesta del LLM y decide el siguiente paso.
5. **Formateo:** El nodo `formating` actualiza el estado o genera mensajes finales.

## Créditos

- Basado en [LangGraph](https://github.com/langchain-ai/langgraph), [LangChain](https://github.com/langchain-ai/langchain), [OpenAI](https://platform.openai.com/), y [AWS Textract](https://aws.amazon.com/textract/).
- Desarrollado por Cristian Vazquez en colaboracion con el Equipo de IA Taligent.

---

¿Tienes dudas o sugerencias? ¡Abre un issue o Contactame!