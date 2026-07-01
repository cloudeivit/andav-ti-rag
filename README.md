# ANDAV TI - Agente Inteligente de Soporte Técnico
## 1. Descripción
La solución implementa un agente inteligente para soporte TI utilizando Retrieval-Augmented Generation (RAG) y posteriormente incorpora herramientas de observabilidad para medir su desempeño mediante métricas, logs y dashboards.

## 2. Objetivo

Apoyar la gestión de incidentes de soporte TI mediante un agente inteligente que entregue respuestas contextualizadas y recomendaciones basadas en documentación interna y experiencias previas registradas en tickets históricos.

## 3. Tecnologías Utilizadas

| Tecnología | Uso en el proyecto |
|------------|--------------------|
| Python 3.11 | Lenguaje principal del proyecto. |
| LangChain | Orquestación del agente inteligente y herramientas. |
| ChromaDB | Base de datos vectorial para la recuperación semántica (RAG). |
| GitHub Models | Modelo de lenguaje utilizado para generar las respuestas. |
| Streamlit | Dashboard para visualizar métricas y observabilidad. |
| Pandas | Procesamiento y análisis de métricas. |
| Psutil | Medición del uso de memoria del agente. |
| Matplotlib | Generación de gráficos del dashboard. |


## 4. Arquitectura de la Solución
Flujo general: 
El usuario ingresa un incidente. El agente funcional consulta la base vectorial mediante recuperación semántica (RAG), utiliza sus herramientas para analizar el problema, genera una respuesta con el modelo GPT-4o y registra métricas y logs para su posterior análisis mediante el módulo de observabilidad.

![alt text](imagen-arquitectura.png)


## 5. Herramientas Implementadas

### buscar_documentacion()
Busca información relevante dentro de la base de conocimiento y tickets históricos.

### clasificar_prioridad()
Clasifica el incidente como:
- Baja
- Media
- Alta

### decidir_escalamiento()
Determina si el caso puede resolverse en mesa de ayuda o debe ser derivado a soporte nivel 2.

### generar_plan_accion()
Genera una secuencia de actividades recomendadas para la resolución del incidente.

### registrar_ticket()
Registra la consulta realizada para mantener trazabilidad.

## 6. Memoria del Agente

El agente incorpora memoria de corto plazo mediante almacenamiento de conversaciones recientes.

Esto permite:
- Mantener contexto entre consultas.
- Relacionar incidentes similares.
- Entregar respuestas más coherentes.

Ejemplo:

Consulta 1:
- VPN no conecta

![alt text](image-2.png)


Consulta 2:

- También Outlook dejó de sincronizar correos (El agente reconoce ambos problemas como parte del mismo contexto.)

![alt text](image-3.png)

El agente reconoce ambos problemas como parte del mismo contexto.

## 7. Recuperación Semántica (RAG)

La información utilizada por el agente proviene de:

- Manuales técnicos.
- Procedimientos internos.
- Tickets históricos.

Estos documentos son procesados mediante embeddings y almacenados en ChromaDB para permitir búsquedas semánticas.

## 8. Observabilidad

Para monitorear el comportamiento del agente se implementó un módulo de observabilidad que registra métricas de ejecución, eventos y resultados de las pruebas.

Las principales métricas implementadas son:

- Precisión estimada.
- Consistencia entre tickets similares.
- Latencia de respuesta.
- Frecuencia de errores.
- Uso de memoria.
- Longitud de la respuesta generada.

Toda esta información queda almacenada para su posterior análisis mediante logs y dashboards.

## 9. Logs y Trazabilidad

Durante la ejecución del agente se registran eventos importantes como:

- Inicio del procesamiento de un ticket.
- Finalización de la respuesta.
- Errores detectados.
- Métricas de ejecución.

Los registros quedan almacenados en:

logs/
    agent_logs.jsonl

Las métricas quedan registradas en:

metrics/
    agent_metrics.csv

## 10. Dashboard de Observabilidad

Se desarrolló un dashboard utilizando Streamlit para visualizar el comportamiento del agente mediante indicadores y gráficos.

Indicadores visualizados:

- Total de pruebas ejecutadas
- Precisión estimada
- Latencia promedio
- Uso de memoria
- Distribución de prioridades
- Escalamientos
- Consistencia
- Logs recientes

![alt text](image-6.png)
![alt text](image-7.png)
![alt text](image-8.png)
![alt text](image-9.png)
![alt text](image-10.png)

## 11. Instalación

1. Configurar variables de entorno (.env)
```env
GITHUB_TOKEN=TU_TOKEN
OPENAI_BASE_URL=https://models.inference.ai.azure.com
MODEL_NAME=gpt-4o
EMBEDDING_MODEL=text-embedding-3-small
```

2. Crear entorno virtual:
```bash
python -m venv .venv
```

3. Activar entorno:
```bash
.venv\Scripts\activate
```

4. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## 12. Construcción de la Base Vectorial

Este proceso transforma los documentos y tickets históricos en embeddings y los almacena en ChromaDB para permitir búsquedas semánticas durante la ejecución del agente.

Es necesario ejecutar este proceso cada vez que se agreguen nuevos documentos o tickets históricos a la carpeta data/, para actualizar la base vectorial utilizada por el agente.
```bash
python -m src.build_vectorstore
```

## 13. Ejecución del Agente
```bash
python main_agent.py
```

## 14. Ejecución de Observabilidad

- Para generar las métricas y los logs:

```bash
python -m src.run_observability_tests
```

- Luego ejecutar:

```bash
streamlit run dashboard.py
```

## 15.Casos de Prueba
Para validar el funcionamiento del agente se ejecutaron distintos escenarios representativos de incidentes de soporte TI, verificando la clasificación de prioridad, el plan de acción, el escalamiento y el uso de memoria.
### Caso 1

- Ticket:
VPN no conecta
- Resultado:
Prioridad Media.

![alt text](image-2.png)

### Caso 2

- Ticket:
Servidor principal caído, usuarios sin acceso al sistema.
- Resultado:
Prioridad Alta y escalamiento a soporte nivel 2.

![alt text](image-4.png)

### Caso 3

- Ticket:
La impresora de recepción no imprime.
- Resultado:
Prioridad Baja y resolución en mesa de ayuda.

![alt text](image-5.png)

## 16. Seguridad y uso responsable

La solución incorpora medidas básicas de seguridad y buenas prácticas para proteger la información utilizada por el agente.

Entre ellas se consideran:

- Uso de variables de entorno para almacenar credenciales.
- Exclusión del archivo .env mediante .gitignore.
- No almacenamiento de información sensible en los registros.
- Validación humana antes de aplicar las recomendaciones generadas por el agente.
- Uso responsable de la inteligencia artificial como apoyo a la toma de decisiones y no como reemplazo del criterio humano.

## 17. Recomendaciones de mejora

A partir de las métricas obtenidas se identificaron oportunidades de mejora:

- Incrementar la base de conocimiento con nuevos documentos.
- Optimizar la clasificación automática de prioridades.
- Reducir la latencia optimizando la recuperación de contexto.
- Incorporar monitoreo continuo del agente.
- Agregar autenticación y control de acceso para ambientes de producción.

## 18. Estructura del Proyecto
```text
andav_ti_rag/
├── data/
├── docs/
├── logs/
├── metrics/
├── src/
│   ├── tools.py
│   ├── agent_memory.py
│   ├── support_agent.py
│   ├── build_vectorstore.py
│   ├── load_documents.py
│   ├── observability.py
│   ├── run_observability_test.py
│   └── rag_agent.py
├── main.py
├── main_agent.py
├── requirements.txt
├── dashboard.py
└── README.md
```

## 19. Conclusión

El proyecto permitió ampliar el agente inteligente desarrollado en las etapas anteriores incorporando herramientas de observabilidad, métricas, trazabilidad y un dashboard para monitorear su comportamiento. Esto permitió evaluar el desempeño del agente, detectar oportunidades de mejora y respaldar futuras optimizaciones mediante información objetiva obtenida durante las pruebas.