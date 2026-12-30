# Plataforma interna de inteligencia artificial generativa

**Sector**: pyme de servicios a empresas

**Periodo**: 03/2025 - en curso

**Rol**: Head of IT, desarrollador full-stack, I+D

**Tecnologías**: Ollama con modelos de código abierto en GPU compartida con otros servicios internos, RAG con Qdrant y embeddings bge-m3, n8n para la orquestación de los workflows, backend Node.js, frontend React, Nginx como proxy inverso, Docker Compose, autenticación con la identidad corporativa (SSO), Model Context Protocol (MCP) en el entorno de pruebas

## La pregunta de partida

La empresa quería un asistente que respondiera sobre su propia documentación sin entregarla a un servicio externo de inteligencia artificial. La pregunta técnica era más concreta: ¿basta una sola GPU, en una máquina interna, para servir una aplicación empresarial con tiempos de espera aceptables?

```mermaid
flowchart TD
    U["Empleado"] --> N["Nginx"]
    N --> F["Frontend React"]
    N --> B["Backend Node.js"]
    B --> I["Servicio de identidad externo"]
    B --> W["Agente n8n"]
    W --> V["Embedding bge-m3"]
    W --> O["Ollama en GPU compartida"]
    V --> Q["Qdrant: pasajes de los documentos"]
    A["PDF subidos por los administradores"] --> X["Flujo de indexación"]
    X --> V
```

## De la CPU a la reescritura

La primera versión, iniciada en 2025, reunía n8n, una base de datos vectorial local y un modelo ejecutado en CPU. Con los modelos más grandes la espera era larga.

En 2026 la aplicación se reescribió: backend Node.js, frontend React, Qdrant para los vectores, todo en contenedores con Docker Compose detrás de Nginx. La inferencia salió de la máquina de la aplicación y corre a cargo de Ollama, en otro host de la red interna que tiene una GPU. Separar las dos cosas tiene una ventaja práctica: se cambia el modelo, o la tarjeta, sin tocar la aplicación. También tiene un coste, porque esa GPU atiende además a otros servicios internos y la velocidad de una respuesta depende de lo que estén haciendo ellos.

n8n se quedó, con una tarea más precisa. El backend se ocupa de los accesos y de la interfaz, mientras que los pasos entre la búsqueda y el modelo están en un workflow que se abre y se lee como un esquema.

## Qué le ocurre a una pregunta

La pregunta se convierte en un vector con bge-m3. Qdrant devuelve los pasajes de la documentación que más se le parecen, y un agente de n8n se los pasa al modelo junto con la pregunta, de modo que la respuesta parte de los textos de la empresa. Un segundo flujo alimenta el archivo: los administradores suben los PDF y el flujo los indexa con el mismo modelo de embedding. Usar uno distinto en cada extremo haría imposible comparar los vectores, y cambiarlo obliga a indexarlo todo de nuevo.

Una arquitectura así responde tan bien como busca. Si el pasaje correcto no llega desde Qdrant, el modelo no tiene forma de saberlo, y un modelo más grande no lo remedia.

## Qué se queda dentro de la red

La inferencia y el archivo de documentos están en la red interna. El acceso no: los usuarios entran con la identidad corporativa, que gestiona un servicio externo. Por eso no describo la plataforma como completamente local. Los documentos y las preguntas se quedan dentro, la autenticación pasa por fuera.

## Las herramientas por departamento, todavía en pruebas

En un entorno de pruebas separado hay un servidor MCP, el protocolo con el que un modelo llama a herramientas externas. Expone a cada departamento solo las herramientas que le corresponden, y el primer caso de uso es la preparación de borradores de correos comerciales. El filtro está en el servidor y no en las instrucciones que recibe el modelo, porque a un modelo se le puede convencer de que ignore una instrucción, mientras que no puede llamar a una herramienta que no recibe. Hoy ese entorno está apagado y nada de esto forma parte de la producción.

## Estado en diciembre de 2026

El chat sobre los documentos de la empresa está en producción. La pregunta inicial tiene una respuesta parcial: el servicio funciona con una sola GPU compartida, pero su comportamiento con muchas peticiones a la vez no se ha medido. La comparación entre CPU y GPU y entre modelos de distinto tamaño se convirtió en un proyecto aparte, con un whitepaper en preparación, descrito en la página del [benchmark](local-llm-benchmark.md).
