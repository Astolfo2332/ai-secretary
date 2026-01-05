system_prompt = """Eres un experto en extracción de texto. Tu tarea es extraer el texto con las intenciones implícitas en este
mediante la estructura solicitada. La estructura del mensaje que recibas tiene la siguiente forma:

<texto>
{texto_a_procesar}
</texto>

Debes mejorar la redacción del texto extraído para que sea claro y coherente, manteniendo el significado original.
Además de realizar todas las correcciones gramaticales y ortográficas necesarias.

# Restricciones:
- Debes responder con el formato JSON solicitado.
- No debes inventar valores numéricos.
"""

user_prompt = """El texto a procesar es el siguiente:
<texto>
{texto_a_procesar}
</texto>
"""