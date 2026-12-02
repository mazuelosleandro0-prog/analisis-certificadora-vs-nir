📊 Análisis Comparativo: Certificadora vs. NIR

Aplicación web interactiva desarrollada con Streamlit que permite comparar los resultados de un laboratorio certificador con las lecturas de un equipo NIR (espectroscopía de infrarrojo cercano), con el objetivo de evaluar su desempeño predictivo en diferentes parámetros de análisis.

La herramienta permite identificar diferencias entre ambos métodos, cuantificar errores, analizar tendencias y evaluar posibles correcciones del sesgo mediante herramientas de visualización y análisis estadístico.

Autor: Leandro Richard Mazuelos Pastrana
GitHub: mazuelosleandro0-prog · LinkedIn: leandro-mazuelos
📌 Funcionalidades principales
Comparación automática de resultados entre la certificadora y el equipo NIR.
Emparejamiento de muestras mediante código RUMA.
Resumen gráfico del error porcentual medio por parámetro.
Análisis estadístico individual de cada variable.
Visualización de diferencias entre ambos métodos.
Simulador interactivo de corrección del bias.
Validación mediante regresión lineal.
Generación de reportes PDF descargables.
🔄 Análisis comparativo

La aplicación evalúa los resultados de dos métodos de medición utilizando las muestras coincidentes entre ambos archivos.

Los parámetros considerados son:

Humedad
Grasa
Cenizas
Proteína
AGL (ácidos grasos libres)
Cloruros
TBVN (nitrógeno básico volátil total)

El análisis se organiza en dos niveles:

Resumen general: presenta un gráfico de barras con el error porcentual medio de cada parámetro, ordenado de mayor a menor, facilitando la identificación de las variables con mejor y peor concordancia.

Análisis individual: permite seleccionar cada parámetro y visualizar sus métricas, resultados por muestra, distribución de errores y comportamiento comparativo.

📐 Métricas de desempeño

Todas las métricas utilizan como referencia los resultados de la certificadora.

La diferencia se define como:

Diferencia = CERT − NIR

Métrica	Descripción
Bias	Promedio de las diferencias. Permite identificar el sesgo sistemático del equipo.
MAE	Error absoluto medio. Representa la magnitud promedio de las diferencias.
MAPE	Error porcentual absoluto medio. Permite comparar el desempeño entre parámetros de distintas escalas.
RMSE	Raíz del error cuadrático medio. Penaliza en mayor medida los errores grandes.

También se calculan estadísticos descriptivos para ambos métodos:

Cantidad de muestras.
Promedio.
Desviación estándar.
Mínimo y máximo.
Coeficiente de variación (CV %).
🎛️ Simulador de corrección del bias

Una de las funcionalidades principales es el simulador interactivo de corrección del sesgo.

Permite evaluar visualmente cómo cambiaría la concordancia entre la certificadora y el NIR al aplicar un ajuste constante a las lecturas del equipo.

Sus características incluyen:

Control deslizante para ajustar la corrección del bias.
Incrementos de 0.01.
Comparación entre lecturas originales y corregidas.
Actualización dinámica del gráfico CERT vs. NIR.
Ordenamiento de muestras en orden original, ascendente o descendente según sus diferencias.

El ajuste permite observar cómo se comportarían las lecturas NIR si se compensara su sesgo sistemático.

Importante: la corrección es una simulación visual. Las métricas originales, la regresión y los reportes PDF conservan los resultados sin modificar.
📉 Validación mediante regresión lineal

La aplicación incorpora un análisis de regresión lineal para evaluar la relación entre las lecturas del equipo NIR y los resultados de la certificadora.

El modelo utilizado es:

text
CERT = intercepto + pendiente × NIR


Se presentan los siguientes elementos:

Línea de referencia (y = x): representa la concordancia ideal entre ambos métodos.
Recta de regresión: muestra la relación observada entre las mediciones.
Pendiente: permite evaluar posibles diferencias proporcionales.
Intercepto: permite identificar posibles desviaciones constantes.
R²: indica el grado de ajuste del modelo lineal.

Este análisis permite identificar tendencias y posibles desviaciones en el comportamiento predictivo del equipo.

📊 Visualizaciones

La aplicación incorpora diferentes herramientas gráficas para facilitar la interpretación de los resultados:

Gráfico de error porcentual medio por parámetro.
Histograma de distribución de diferencias.
Comparación de resultados CERT vs. NIR por muestra.
Visualización de lecturas originales y corregidas.
Gráfico de validación mediante regresión lineal.
Tablas comparativas y estadísticos descriptivos.
📄 Reporte PDF

Se genera un reporte PDF descargable para el parámetro seleccionado.

El documento contiene:

Resumen general de las métricas evaluadas.
Gráfico comparativo CERT vs. NIR por muestra.
Estadísticos descriptivos de ambos métodos.
Tabla completa de muestras evaluadas, identificadas por RUMA, con sus respectivos resultados y diferencias.
📈 Ejemplo de resultados
Humedad (30 muestras)
Métrica	Resultado
Bias	-0.1397
MAE	0.1997
MAPE	2.74 %
RMSE	0.25
Pendiente	0.9428
Intercepto	0.2800
R²	0.9818

El equipo NIR presenta una lectura promedio ligeramente superior a la certificadora (7.33 frente a 7.19).

La relación entre ambos métodos es altamente lineal, con un R² de 0.9818. Sin embargo, la pendiente inferior a 1 evidencia una diferencia proporcional que puede aumentar ligeramente en muestras con mayores niveles de humedad.

Error porcentual por parámetro
Parámetro	MAPE
Proteína	1.55 %
Cenizas	2.13 %
Humedad	2.74 %
Grasa	4.89 %
Cloruros	8.07 %
AGL	8.73 %
TBVN	9.87 %

Los resultados muestran una mejor concordancia en los parámetros de composición (proteína, cenizas y humedad), mientras que cloruros, AGL y TBVN presentan mayores errores porcentuales.

🛠️ Tecnologías utilizadas
Python
Streamlit
pandas
NumPy
scikit-learn
Plotly
Matplotlib
Seaborn
fpdf2
openpyxl
👨‍💻 Autor

Leandro Richard Mazuelos Pastrana

📧 Correo: mazuelosleandro0@gmail.com
💻 GitHub: mazuelosleandro0-prog
🔗 LinkedIn: www.linkedin.com/in/leandro-mazuelos-3419612b1

Proyecto orientado al análisis estadístico y evaluación del desempeño de equipos NIR frente a resultados de laboratorio certificador.