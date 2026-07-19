# PictogramIA

Herramienta que convierte lecturas e instrucciones de clase en secuencias
de pictogramas, mediante inteligencia artificial generativa y el banco
abierto de pictogramas ARASAAC. Está pensada para docentes que trabajan
con estudiantes con dificultades de comunicación, Trastorno del Espectro
Autista (TEA) o discapacidad intelectual.

## Problema

Hoy, adaptar una lectura o instrucción de clase a formato de pictogramas
es un proceso manual: el docente busca imagen por imagen, ordena la
secuencia y arma el material a mano. Esto consume tiempo considerable y
limita la frecuencia con la que se pueden crear materiales accesibles
nuevos.

## Cómo funciona

El flujo se divide en tres etapas:

1. **Simplificación del texto** — El contenido original se procesa
   mediante un modelo de inteligencia artificial generativa, que lo
   convierte en oraciones cortas de vocabulario básico, conservando la
   idea principal.
2. **Extracción de conceptos y búsqueda de pictogramas** — Del texto
   simplificado se identifican los conceptos clave, que se buscan en
   [ARASAAC](https://arasaac.org), un banco abierto de pictogramas usado
   en Comunicación Aumentativa y Alternativa (CAA).
3. **Generación del material** — Se arma una grilla visual de pictograma
   + palabra, descargable en PDF, lista para imprimir o proyectar.

A diferencia de otras herramientas que generan un pictograma por cada
palabra del texto original, PictogramIA simplifica primero el contenido
para buscar únicamente los conceptos clave, e interpreta variaciones
gramaticales (como verbos conjugados) antes de la búsqueda, evitando así
secuencias saturadas o coincidencias fallidas por diferencias de forma
gramatical.

## Stack técnico

- **Python** como lenguaje principal
- **Streamlit** para la interfaz web
- **OpenRouter** para la simplificación de texto con IA generativa
- **ARASAAC** para la obtención de pictogramas
- **fpdf2** para la generación del PDF final

## Estructura del proyecto

```
pictogramia/
├── app.py                     # Interfaz principal de Streamlit
├── core/
│   ├── simplificador.py       # Simplificación de texto con IA (OpenRouter)
│   ├── pictogramas.py         # Búsqueda de pictogramas en ARASAAC
│   └── generador_pdf.py       # Armado y exportación del PDF
├── utils/
│   └── limpieza_texto.py      # Limpieza y extracción de palabras clave
├── tests/
│   └── ejemplos_texto.py      # Textos de prueba
├── requirements.txt
└── .env.example                # Plantilla de variables de entorno
```

## Instalación y uso local

1. Clona el repositorio:
```bash
   git clone https://github.com/bryanmma/pictogramia.git
   cd pictogramia
```

2. Instala las dependencias:
```bash
   pip install -r requirements.txt
```

3. Crea un archivo `.env` en la raíz del proyecto con tu clave de
   OpenRouter (revisa `.env.example` como referencia):
OPENROUTER_API_KEY=tu-clave-aqui
   Puedes obtener una en [openrouter.ai/keys](https://openrouter.ai/keys).
   El modelo a usar se configura con la variable opcional
   `OPENROUTER_MODEL`.

4. Corre la aplicación:
```bash
   streamlit run app.py
```

## Estado del proyecto

Prototipo funcional en desarrollo.

## Autores

- Bryan Minchola
- Diego Díaz