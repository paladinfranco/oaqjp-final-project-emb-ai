# Final project

**Detector de emociones: aplicación web con Watson NLP y Flask**

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Flask 3](https://img.shields.io/badge/Flask-3-000000?logo=flask&logoColor=white)
![Pylint 10/10](https://img.shields.io/badge/Pylint-10%2F10-brightgreen)
![Licencia Apache 2.0](https://img.shields.io/badge/Licencia-Apache%202.0-blue)

¡Hola y gracias por visitar este proyecto! 👋

Esta aplicación analiza un texto en inglés, como la opinión de un cliente sobre un producto, y muestra cuánto expresa de cinco emociones: ira, asco, miedo, alegría y tristeza. También indica cuál es la dominante.

![Resultado del análisis de una frase en la aplicación](docs/images/emotion-detection.png)

## Contenido

- [Características](#características)
- [Cómo funciona](#cómo-funciona)
- [Instalación y ejecución](#instalación-y-ejecución)
- [Uso](#uso)
- [Manejo de errores](#manejo-de-errores)
- [Pruebas y calidad](#pruebas-y-calidad)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Créditos y licencia](#créditos-y-licencia)

## Características

- Puntuación de cinco emociones e identificación de la dominante.
- Interfaz web sencilla y ruta HTTP para consultar el resultado.
- Lógica de detección separada del servidor, en un paquete de Python reutilizable.
- Mensajes claros ante textos vacíos o fallos del servicio.
- Pruebas unitarias con y sin conexión a Watson.

## Cómo funciona

```mermaid
flowchart LR
    A[Navegador] -->|texto| B[server.py<br>Flask]
    B --> C[EmotionDetection<br>paquete de Python]
    C -->|POST| D[Watson NLP<br>Emotion Predict]
    D -->|puntuaciones| C
    C -->|resultado| B
    B -->|mensaje| A
```

## Instalación y ejecución

> [!IMPORTANT]
> El servicio de Watson NLP que usa el proyecto solo es accesible desde el laboratorio de [IBM Skills Network](https://skills.network). En otro equipo la aplicación se inicia, pero al analizar un texto avisará de que el servicio no está disponible.

Necesitas Python 3.10 o superior.

```bash
git clone https://github.com/paladinfranco/oaqjp-final-project-emb-ai.git
cd oaqjp-final-project-emb-ai

python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt

python3 server.py
```

En Windows, activa el entorno con `.venv\Scripts\activate`.

La aplicación queda disponible en <http://localhost:5000>. En el laboratorio, ábrela desde **Launch Application** con el puerto `5000`. Se ejecuta con el servidor de desarrollo de Flask, que no está pensado para producción.

## Uso

### Desde el navegador

Escribe una frase en inglés y pulsa **Run Sentiment Analysis**.

### Desde Python

```python
from EmotionDetection import emotion_detector

emotion_detector("I am so happy I am doing this.")
```

```python
{
    "anger": 0.0043339236,
    "disgust": 0.00037549555,
    "fear": 0.0034732423,
    "joy": 0.9947189,
    "sadness": 0.012704818,
    "dominant_emotion": "joy",
}
```

### Por HTTP

```bash
curl -G http://localhost:5000/emotionDetector \
  --data-urlencode "textToAnalyze=I think I am having fun"
```

```text
For the given statement, the system response is 'anger': 0.029103195, 'disgust': 0.0067921067, 'fear': 0.027528232, 'joy': 0.876574 and 'sadness': 0.06151191. The dominant emotion is joy.
```

## Manejo de errores

| Situación | `emotion_detector` | Mensaje en la aplicación |
|---|---|---|
| Watson rechaza el texto (estado 400), por ejemplo si está vacío | Devuelve todos los valores en `None` | `Invalid text! Please try again!` |
| Sin conexión, tiempo de espera agotado u otro error HTTP | Lanza `EmotionServiceError` | `Service unavailable! Please try again later!` |
| Respuesta incompleta o con un formato inesperado | Lanza `EmotionServiceError` | `Service unavailable! Please try again later!` |

![Mensaje de la aplicación ante un texto vacío](docs/images/error-handling.png)

## Pruebas y calidad

```bash
# Sin conexión a Watson: comprueba el manejo de errores
python3 test_error_handling.py

# Con Watson real: ejecútalo en el laboratorio
python3 test_emotion_detection.py

# Análisis de código estático
python3 -m pip install pylint
python3 -m pylint EmotionDetection *.py
```

El código obtiene una puntuación de 10/10 en Pylint.

## Estructura del proyecto

```text
.
├── EmotionDetection/
│   ├── __init__.py             # Interfaz pública del paquete
│   └── emotion_detection.py    # Consulta a Watson y formato del resultado
├── docs/images/                # Capturas de este README
├── static/mywebscript.js       # Envío del texto desde el navegador
├── templates/index.html        # Página principal
├── server.py                   # Servidor Flask
├── test_emotion_detection.py   # Pruebas con Watson real
├── test_error_handling.py      # Pruebas sin conexión
└── requirements.txt            # Dependencias
```

## Créditos y licencia

Desarrollado por **Roberto Franco** ([@paladinfranco](https://github.com/paladinfranco)) como proyecto final del curso de desarrollo de aplicaciones de IA con Python y Flask de IBM Skills Network. La interfaz web y la base del repositorio provienen del [proyecto original](https://github.com/ibm-developer-skills-network/oaqjp-final-project-emb-ai).

Se distribuye bajo la [licencia Apache 2.0](LICENSE).

Si tienes alguna sugerencia o encuentras un error, abre una *issue*. ¡Gracias por tu interés!
