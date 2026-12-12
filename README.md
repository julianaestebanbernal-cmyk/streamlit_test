# 🎸 Rock Colombia | Dashboard de Análisis de Datos

### 📊 Explorando la cultura del rock colombiano a través de los datos

**Rock Colombia** es un proyecto de análisis y visualización de datos desarrollado para transformar información en conocimiento mediante un dashboard interactivo.

A través de una interfaz visual e intuitiva, el proyecto permite explorar información, identificar patrones, consultar indicadores y descubrir perspectivas relevantes sobre los datos relacionados con el universo del rock colombiano.

El objetivo es facilitar la interpretación de los datos y demostrar cómo las herramientas de análisis y visualización pueden convertir conjuntos de información en experiencias dinámicas, comprensibles y útiles para la toma de decisiones.

> 🎶 Los datos cuentan historias. Este proyecto busca descubrirlas, visualizarlas y convertirlas en conocimiento.

---

## 🚀 Instalación y ejecución en local

¿Quieres explorar el proyecto o ejecutarlo en tu propio equipo? Sigue estos pasos:

### 1. 📥 Clonar el repositorio

Abre una terminal y ejecuta el siguiente comando:

```bash
git clone URL_DE_TU_REPOSITORIO
```

Ingresa a la carpeta del proyecto:

```bash
cd NOMBRE_DEL_REPOSITORIO
```

*Reemplaza `URL_DE_TU_REPOSITORIO` y `NOMBRE_DEL_REPOSITORIO` por los datos reales de tu repositorio.*

### 2. 🐍 Crear y activar un entorno virtual (recomendado)

Crea un entorno virtual para gestionar las dependencias del proyecto:

```bash
python -m venv venv
```

Actívalo según tu sistema operativo:

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 3. 📦 Instalar las dependencias

Instala las bibliotecas necesarias utilizando el archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. ▶️ Ejecutar el dashboard

Inicia la aplicación con Streamlit:

```bash
streamlit run data/app.py
```

Una vez ejecutado el comando, Streamlit abrirá automáticamente el dashboard en tu navegador predeterminado.

Si no se abre automáticamente, ingresa a:

```text
http://localhost:8501
```

### 5. 🎯 ¡Explora el proyecto!

Interactúa con el dashboard, consulta los indicadores, utiliza los filtros y explora las visualizaciones para descubrir información relevante.

---

## 🛠️ Tecnologías utilizadas

Este proyecto integra herramientas del ecosistema Python para el procesamiento, análisis y visualización interactiva de datos.

| Tecnología | Aplicación |
|---|---|
| 🐍 **Python** | Lenguaje de programación principal. |
| 📊 **Pandas** | Manipulación, limpieza y análisis de datos. |
| 📈 **Plotly Express** | Creación de gráficos y visualizaciones interactivas. |
| 🎨 **Streamlit** | Desarrollo de la aplicación web y el dashboard interactivo. |
| 📄 **CSV** | Formato utilizado para almacenar y consultar los datos. |
| 🌐 **Git y GitHub** | Control de versiones y alojamiento del proyecto. |

---

## 📁 Estructura del proyecto

```text
streamlit_test/
│
├── data/
│   ├── app.py          # Aplicación principal del dashboard
│   └── datos.csv       # Conjunto de datos utilizado
│
├── requirements.txt    # Dependencias del proyecto
├── README.md           # Documentación del proyecto
└── .gitignore          # Archivos excluidos del control de versiones
```

---

## 💡 Propósito del proyecto

Este desarrollo representa una oportunidad para aplicar conocimientos de programación, análisis y visualización de datos en una experiencia práctica.

Más allá de presentar cifras y gráficos, **Rock Colombia busca demostrar el valor de los datos como herramienta para explorar información, identificar tendencias y comunicar hallazgos de manera efectiva.**

---

## 👩‍💻 Autora

**Proyecto desarrollado como parte de mi proceso de formación y aprendizaje en Ciencia de Datos.**

> Transformando datos en historias, información en conocimiento y conocimiento en nuevas oportunidades. 🚀

**¡Gracias por visitar Rock Colombia!** 🎸
