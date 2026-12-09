# Dashboard de rotación de empleados – IBM HR Analytics

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://tarea4grupo48karenmartinezdashboard-iywyhyde6sbafm2phuojkk.streamlit.app/)

## Descripción

Este proyecto consiste en un dashboard interactivo realizado en Streamlit, donde se muestran los resultados del análisis exploratorio de datos que se hizo en la Tarea 3 sobre la rotación de empleados.

La idea principal es presentar la información de una forma sencilla y fácil de entender, especialmente para personas que no tienen conocimientos de estadística, como gerentes o encargados del área de Recursos Humanos. De esta manera, pueden conocer algunas características de los empleados que deciden dejar la empresa.

Para realizar el análisis se utilizó el dataset IBM HR Analytics Employee Attrition & Performance, disponible en Kaggle. Este conjunto de datos contiene información de 1.470 empleados, como la edad, el salario, el departamento, los años de experiencia, las horas extra, los viajes de trabajo y si el empleado continúa o no en la empresa.

Se escogió este dataset porque la rotación de empleados es un tema importante para las empresas, ya que cuando una persona se va, puede generar gastos y afectar el trabajo del equipo. Por eso, analizar estos datos permite identificar algunos patrones y tener más información para tomar decisiones.


## Dashboard publicado

🔗 https://tarea4grupo48karenmartinezdashboard-iywyhyde6sbafm2phuojkk.streamlit.app/
![Captura del dashboard](p2.jpg)

## Hallazgos principales

- Los empleados de 18 a 29 años son los que más se van: casi 3 de cada 10 dejaron la empresa.
- Los empleados que se fueron ganaban menos, y la prueba t confirmó que la diferencia de salario es significativa.
- De quienes viajan seguido y hacen horas extra se fue el 42 %, mientras que de quienes no viajan ni hacen horas extra solo el 4 %.
- Ventas es el departamento con mayor proporción de salidas (21 %).
- Los empleados con más experiencia suelen ganar más, y los que se fueron tenían sobre todo poca experiencia y salarios bajos.

## Cómo ejecutar el proyecto en tu computador

Descargar o clonar este repositorio.

Abrir una terminal dentro de la carpeta del proyecto.

Instalar las librerías necesarias con el siguiente comando:

pip install -r requirements.txt

Ejecutar el dashboard con:

streamlit run app.py

Después de ejecutar el comando, el dashboard se abrirá en el navegador en la dirección http://localhost:8501.

## Estructura del proyecto

app.py: contiene el código utilizado para crear el dashboard.

HR_Employee_Attrition.csv: archivo con los datos utilizados para el análisis.

requirements.txt: contiene las librerías necesarias para ejecutar el proyecto.

.streamlit/config.toml: archivo donde se configura el tema visual del dashboard (fondo negro).

## Fuente de los datos

Pavansubhasht. (s. f.). IBM HR Analytics Employee Attrition & Performance [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

## Autoría

Karen Natalia Martínez Romero
Programación para el Análisis de Datos (203008069) – Grupo 48
Universidad Nacional Abierta y a Distancia (UNAD)
Diciembre de 2026
