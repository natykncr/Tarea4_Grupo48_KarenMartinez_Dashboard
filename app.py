import streamlit as st
import pandas as pd
from pathlib import Path
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns



# ---- Estilo de los gráficos----
Colores = ['#2ca300', "#0086A8", "#A1029C", "#960101", "#BE3F00"]

plt.style.use('dark_background')
plt.rcParams.update({
    'figure.facecolor': '#000000',            # fondo de la figura
    'axes.facecolor': '#000000',              # fondo del área del gráfico
    'savefig.facecolor': '#000000',
    'axes.edgecolor': '#B5CEA8',              # borde/ejes
    'axes.titlecolor': '#39FF14',             # títulos de los gráficos
    'text.color': '#FFFFFF',                  # textos en general
    'axes.labelcolor': '#FFFFFF',             # nombres de los ejes
    'xtick.color': '#FFFFFF',                 # números/etiquetas del eje X
    'ytick.color': '#FFFFFF',                 # números/etiquetas del eje Y
    'font.family': 'monospace',
    'axes.prop_cycle': plt.cycler(color=Colores),  # colores que se usan en orden
})
sns.set_palette(Colores)



st.set_page_config(page_title='Rotación de empleados', layout='wide')
st.markdown("""<style>h1, h2, h3 { color: #2ca300 !important; }</style>""", unsafe_allow_html=True)
st.title('Análisis de rotación de RR. HH. de IBM')
st.write('Fuente: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset')





## CARGA Y LIMPIEZA DE DATOS
BASE_DIR = Path(__file__).resolve().parent
df = BASE_DIR / "HR_Employee_Attrition.csv"

df = pd.read_csv(df)
df1 = df.drop(columns=['EmployeeCount', 'StandardHours', 'Over18', 'EmployeeNumber'])

## Categorización de variable continua
df1['RangoEdad'] = pd.cut(df1['Age'], bins=[17, 29, 39, 49, 60], labels=['18-29', '30-39', '40-49', '50-60'])

df1['Attrition_cod'] = (df1['Attrition'] == 'Yes')

## Etiquetas en español para una audiencia no técnica
df1['Departamento'] = df1['Department'].map({
    'Research & Development': 'Investigación y Desarrollo',
    'Sales': 'Ventas',
    'Human Resources': 'Recursos Humanos'})
df1['SeFue'] = df1['Attrition'].map({'Yes': 'Se fue', 'No': 'Se quedó'})
df1['HorasExtra'] = df1['OverTime'].map({'Yes': 'Sí', 'No': 'No'})
df1['Viajes'] = df1['BusinessTravel'].map({
    'Non-Travel': 'No viaja',
    'Travel_Rarely': 'Viaja poco',
    'Travel_Frequently': 'Viaja seguido'})

## Orden de las categorías en los gráficos
ORDEN_VIAJES = ['No viaja', 'Viaja poco', 'Viaja seguido']
ORDEN_SEFUE = ['Se quedó', 'Se fue']


## FILTROS
with st.sidebar:
    st.header('Filtros')

    # Filtro categórico: departamento
    departamentos = st.multiselect(
        'Departamento:',
        options=sorted(df1['Departamento'].unique()),
        default=sorted(df1['Departamento'].unique())
    )

    # Filtro numérico: rango de edad
    edad_min, edad_max = st.slider(
        'Rango de edad (años):',
        min_value=int(df1['Age'].min()),
        max_value=int(df1['Age'].max()),
        value=(int(df1['Age'].min()), int(df1['Age'].max()))
    )

## Aplicar los filtros
df_filtrado = df1[
    (df1['Departamento'].isin(departamentos)) &
    (df1['Age'].between(edad_min, edad_max))
]
if df_filtrado.empty:
    st.warning('No hay empleados con los filtros seleccionados.')
    st.stop()

## EXPLORACIÓN DE DATOS
st.header('1. Exploración de datos')

total = len(df_filtrado)
promedio = round(df_filtrado['MonthlyIncome'].mean())
desviacion = round(df_filtrado['MonthlyIncome'].std())
porcentaje = round(df_filtrado['Attrition_cod'].mean() * 100, 1)

col1, col2, col3, col4 = st.columns(4)
col1.metric('Empleados', total)
col2.metric('Salario promedio', promedio)
col3.metric('Desviación estándar del salario', desviacion)
col4.metric('Porcentaje que se fue', porcentaje)

columnas_tabla = {
    'Age': 'Edad',
    'Departamento': 'Departamento',
    'JobRole': 'Cargo',
    'MonthlyIncome': 'Salario mensual',
    'TotalWorkingYears': 'Años de experiencia',
    'YearsAtCompany': 'Años en la empresa',
    'HorasExtra': 'Horas extra',
    'Viajes': 'Viajes de trabajo',
    'SeFue': '¿Se fue?'}
st.dataframe(df_filtrado[list(columnas_tabla)].rename(columns=columnas_tabla),
             use_container_width=True, hide_index=True)


## Visualizaciones
st.header('2. Visualizaciones')
izq, centro, der = st.columns([1, 2, 1])

with centro:
    ## Proporción de empleados que hacen horas extra
    conteo = df_filtrado['HorasExtra'].value_counts()
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.pie(conteo, labels=conteo.index, autopct='%1.1f%%', startangle=90)
    ax.set_title('Empleados y sus horas extra')
    st.pyplot(fig)

## Salario de quienes se fueron vs. quienes se quedaron
col_grafica_2, col_texto_2 = st.columns([2, 1], vertical_alignment='center')

with col_grafica_2:
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.boxplot(data=df_filtrado, x='SeFue', y='MonthlyIncome', order=ORDEN_SEFUE,
                hue='SeFue', hue_order=ORDEN_SEFUE, legend=False,
                palette={'Se quedó': Colores[0], 'Se fue': Colores[1]},
                linecolor='#FFFFFF',
                flierprops={'markerfacecolor': Colores[4],
                            'markeredgecolor': Colores[4]},
                ax=ax)
    ax.set_title('Salario mensual de quienes se fueron y quienes se quedaron')
    ax.set_xlabel('')
    ax.set_ylabel('Salario mensual (USD)')
    st.pyplot(fig)

with col_texto_2:
    st.write('En esta gráfica podemos ver cómo se reparten los salarios. La caja de color contiene al 50 % de los empleados del centro, es decir que la mitad de las personas gana entre el valor de abajo y el de arriba de la caja. La línea dentro de la caja marca el salario del empleado que queda justo en la mitad. Los bigotes muestran hasta dónde llegan los salarios más bajos y más altos que todavía se consideran normales. Los puntos rojos son salarios que se salen de lo normal, mucho más altos que los del resto del grupo.')


##Relación entre años de experiencia y salario mensual

col_texto_3, col_grafica_3 = st.columns([1, 2], vertical_alignment='center')
with col_texto_3:
    st.write('En esta gráfica cada punto es un empleado. Mientras más a la derecha está el punto, más años de experiencia tiene la persona, y mientras más arriba, más alto es su salario. Los puntos verdes son los empleados que se quedaron y los puntos rojos son los que se fueron.')

with col_grafica_3:
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.scatterplot(data=df_filtrado, x='TotalWorkingYears', y='MonthlyIncome', hue='SeFue', hue_order=ORDEN_SEFUE, palette={'Se quedó': Colores[0], 'Se fue': Colores[4]}, alpha=0.6, ax=ax)
    ax.set_title('Experiencia y salario de cada empleado')
    ax.set_xlabel('Años de experiencia laboral')
    ax.set_ylabel('Salario mensual (USD)')
    ax.legend(title='')
    st.pyplot(fig)

##Gráfico combinado viajes y horas extra
col_grafica_4, col_texto_4 = st.columns([2, 1], vertical_alignment='center')
with col_grafica_4:
    tasa = df_filtrado.groupby(['Viajes', 'HorasExtra'])['Attrition_cod'].mean().reset_index()
    tasa['Porcentaje'] = tasa['Attrition_cod'] * 100

    fig, ax = plt.subplots(figsize=(6, 5))
    sns.barplot(data=tasa, x='Viajes', y='Porcentaje', hue='HorasExtra',
                order=ORDEN_VIAJES, hue_order=['No', 'Sí'], ax=ax)
    ax.set_title('Porcentaje que se fue según viajes y horas extra')
    ax.set_xlabel('Frecuencia de viajes de trabajo')
    ax.set_ylabel('Porcentaje que se fue (%)')
    ax.legend(title='¿Hace horas extra?')
    st.pyplot(fig)

with col_texto_4:
    st.write('En esta gráfica los empleados están separados en tres grupos según cuánto viajan por trabajo: los que no viajan, los que viajan poco y los que viajan seguido. Dentro de cada grupo hay dos barras: la verde es para los que no hacen horas extra y la azul para los que sí las hacen. La altura de cada barra muestra de cada 100 empleados de ese grupo, cuántos se fueron de la empresa. Mientras más alta es la barra, más gente se fue.')



## SECCIÓN 3: VALIDACIÓN ESTADÍSTICA
st.header('3. Validación estadística')

salario_si = df1[df1['Attrition'] == 'Yes']['MonthlyIncome']
salario_no = df1[df1['Attrition'] == 'No']['MonthlyIncome']
t_stat, p_value = stats.ttest_ind(salario_si, salario_no)


st.markdown(f"""
**Pregunta:** ¿los empleados que se fueron de verdad ganaban menos, o la diferencia pudo ser por casualidad?

En toda la empresa, los que se fueron ganaban en promedio **${salario_si.mean():,.0f}** al mes, mientras que los que se quedaron ganan **${salario_no.mean():,.0f}**, es decir, unos **${salario_no.mean() - salario_si.mean():,.0f} menos** al mes.

**Respuesta:** sí, la diferencia es real. Para comprobarlo se hizo una **prueba t**, que compara el salario promedio de los dos grupos y nos dice si la diferencia es lo bastante grande como para no ser casualidad.

Esta prueba da dos resultados:

- El **valor t** fue de **{t_stat:.2f}**. Este número mide qué tan separados están los dos promedios, teniendo en cuenta qué tanto varían los salarios dentro de cada grupo. Mientras más lejos de cero, más grande es la diferencia. El signo negativo indica que el grupo de los que se fueron es el que gana menos.
- La **probabilidad de que sea casualidad** (llamada *p-value*) fue de **{p_value:.2e}**, es decir, menos de 1 en mil millones. Normalmente se acepta que una diferencia es real cuando esta probabilidad es menor a 0.05, o sea, menos de 5 en 100. Aquí es muchísimo menor, por eso podemos decir que la diferencia de salarios no es casualidad.

**Importante:** esto no significa que el salario sea necesariamente la razón por la que renunciaron, ya que también puede estar relacionado con otros factores, como la edad, el nivel del cargo y los años de experiencia.
""")


## SECCIÓN 4: HALLAZGOS
st.header('4. Hallazgos')

st.subheader('¿Qué analicé?')
st.write('Analicé la información de 1.470 empleados de IBM: su edad, salario, años de experiencia, departamento, si hacen horas extra y cuánto viajan por trabajo. El objetivo era entender en qué se diferencian las personas que dejaron la empresa de las que se quedaron.')

st.subheader('¿Qué encontré?')
st.markdown("""
- Los empleados más jóvenes son los que más se van: entre los 18 y 29 años se fue casi 3 de cada 10, el doble que en los demás grupos de edad.
- Quienes se fueron ganaban menos: la mitad de ellos ganaba menos de $3.202 al mes, frente a $5.204 de quienes se quedaron.
- Las horas extra y los viajes frecuentes estan ligados a los que dejan la empresa: de quienes viajan seguido y hacen horas extra se fue el 42 %, mientras que de quienes no viajan ni hacen horas extra solo el 4 %.
- Ventas es el departamento que más gente pierde en comparacion a otros departamentos (21 %).
- Los empleados con más años de experiencia suelen ganar más, aunque hay algunos casos que no siguen esta regla. Esto no quiere decir que la experiencia sea la razón del salario, porque también puede depender del cargo. Lo importante es que los que se fueron de la empresa tenían sobre todo poca experiencia y salarios bajos, por eso se recomienda poner más atención a los empleados que están empezando.
""")

col_e, col_f = st.columns(2)

with col_e:
    por_edad = df1.groupby('RangoEdad', observed=True)['Attrition_cod'].mean().reset_index()
    por_edad['Porcentaje'] = por_edad['Attrition_cod'] * 100
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=por_edad, x='RangoEdad', y='Porcentaje', color=Colores[0], ax=ax)
    ax.set_title('De cada 100 empleados, ¿cuántos se fueron según su edad?')
    ax.set_xlabel('Edad (años)')
    ax.set_ylabel('Se fueron (de cada 100)')
    st.pyplot(fig)

with col_f:
    por_horas = df1.groupby('HorasExtra')['Attrition_cod'].mean().reset_index()
    por_horas['Porcentaje'] = por_horas['Attrition_cod'] * 100
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=por_horas, x='HorasExtra', y='Porcentaje', order=['No', 'Sí'], color=Colores[1], ax=ax)
    ax.set_title('De cada 100 empleados, ¿cuántos se fueron según si hacen horas extra?')
    ax.set_xlabel('¿Hace horas extra?')
    ax.set_ylabel('Se fueron (de cada 100)')
    st.pyplot(fig)

st.subheader('¿Qué significa?')
st.write('Esto quiere decir que hay algunos grupos de empleados que necesitan mayor atención, especialmente los empleados jóvenes, los que hacen horas extra, los que viajan seguido y los que tienen salarios más bajos, ya que son los que más se van de la empresa. Esto podría explicarse porque los empleados jóvenes y con menos experiencia buscan mejores oportunidades. Sin embargo, esto no significa que estas sean necesariamente las razones por las que renunciaron, ya que solo podemos ver que estas características se relacionan con la salida, pero no podemos afirmar que sean las causas.')

st.subheader('¿Qué se recomendaría?')
st.markdown("""
1. Se recomienda revisar cuántas horas extra hacen los empleados y qué tan seguido viajan, sobre todo en los equipos donde pasan las dos cosas, ya que se observa que son los que más dejan la empresa.
2. Sería bueno crear un plan de acompañamiento para los empleados de 18 a 29 años, para que vean que pueden crecer dentro de la empresa y no tengan que buscar oportunidades en otros lugares.
3. Se recomienda comparar los salarios de los cargos más bajos con lo que pagan otras empresas, para saber si la diferencia está haciendo que los empleados se vayan.
4. Antes de tomar decisiones grandes, sería importante preguntarles a los empleados que se van por qué lo hacen, para confirmar si las razones son las que muestran los datos.
""")