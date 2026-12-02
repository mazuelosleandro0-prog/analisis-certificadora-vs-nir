# 📊 Análisis Comparativo: Certificadora vs. NIR

Aplicación web interactiva desarrollada con **Streamlit** que permite comparar los resultados de un laboratorio certificador con las lecturas de un equipo **NIR** (espectroscopía de infrarrojo cercano), con el objetivo de evaluar su desempeño predictivo en diferentes parámetros de análisis.

La herramienta permite identificar diferencias entre ambos métodos, cuantificar errores, analizar tendencias y evaluar posibles correcciones del sesgo mediante herramientas de visualización y análisis estadístico.

**Autor:** Leandro Richard Mazuelos Pastrana
**LinkedIn:** [leandro-mazuelos](https://www.linkedin.com/in/leandro-mazuelos-3419612b1/)

---

## 📌 Funcionalidades principales

- Comparación automática de resultados entre la certificadora y el equipo NIR.
- Emparejamiento de muestras mediante código **RUMA**.
- Resumen gráfico del error porcentual medio por parámetro.
- Análisis estadístico individual de cada variable.
- Visualización de diferencias entre ambos métodos.
- Simulador interactivo de corrección del bias.
- Validación mediante regresión lineal.
- Generación de reportes PDF descargables.

---

## 🔄 Análisis comparativo

La aplicación evalúa los resultados de dos métodos de medición utilizando las muestras coincidentes entre ambos archivos.

**Parámetros considerados:**

- Humedad
- Grasa
- Cenizas
- Proteína
- AGL (ácidos grasos libres)
- Cloruros
- TBVN (nitrógeno básico volátil total)

El análisis se organiza en dos niveles:

1. **Resumen general:** presenta un gráfico de barras con el error porcentual medio de cada parámetro, ordenado de mayor a menor, facilitando la identificación de las variables con mejor y peor concordancia.
2. **Análisis individual:** permite seleccionar cada parámetro y visualizar sus métricas, resultados por muestra, distribución de errores y comportamiento comparativo.

---

## 📐 Métricas de desempeño

Todas las métricas utilizan como referencia los resultados de la certificadora. La diferencia se define como:

```
Diferencia = CERT − NIR
```

| Métrica | Descripción |
|---|---|
| **Bias** | Promedio de las diferencias. Permite identificar el sesgo sistemático del equipo. |
| **MAE** | Error absoluto medio. Representa la magnitud promedio de las diferencias. |
| **MAPE** | Error porcentual absoluto medio. Permite comparar el desempeño entre parámetros de distintas escalas. |
| **RMSE** | Raíz del error cuadrático medio. Penaliza en mayor medida los errores grandes. |

También se calculan **estadísticos descriptivos** para ambos métodos:

- Cantidad de muestras
- Promedio
- Desviación estándar
- Mínimo y máximo
- Coeficiente de variación (CV %)

---

## 🎛️ Simulador de corrección del bias

Una de las funcionalidades principales es el simulador interactivo de corrección del sesgo. Permite evaluar visualmente cómo cambiaría la concordancia entre la certificadora y el NIR al aplicar un ajuste constante a las lecturas del equipo.

**Características:**

- Control deslizante para ajustar la corrección del bias.
- Incrementos de 0.01.
- Comparación entre lecturas originales y corregidas.
- Actualización dinámica del gráfico CERT vs. NIR.
- Ordenamiento de muestras en orden original, ascendente o descendente según sus diferencias.

El ajuste permite observar cómo se comportarían las lecturas NIR si se compensara su sesgo sistemático.

> **Importante:** la corrección es una simulación visual. Las métricas originales, la regresión y los reportes PDF conservan los resultados sin modificar.

---

## 📉 Validación mediante regresión lineal

La aplicación incorpora un análisis de regresión lineal para evaluar la relación entre las lecturas del equipo NIR y los resultados de la certificadora. El modelo utilizado es:

```text
CERT = intercepto + pendiente × NIR
```

**Elementos que se presentan:**

| Elemento | Qué indica |
|---|---|
| **Línea de referencia (y = x)** | Concordancia ideal entre ambos métodos. |
| **Recta de regresión** | Relación observada entre las mediciones. |
| **Pendiente** | Permite evaluar posibles diferencias proporcionales. |
| **Intercepto** | Permite identificar posibles desviaciones constantes. |
| **R²** | Indica el grado de ajuste del modelo lineal. |

Este análisis permite identificar tendencias y posibles desviaciones en el comportamiento predictivo del equipo.

---

## 📊 Visualizaciones

La aplicación incorpora diferentes herramientas gráficas para facilitar la interpretación de los resultados:

- Gráfico de error porcentual medio por parámetro.
- Histograma de distribución de diferencias.
- Comparación de resultados CERT vs. NIR por muestra.
- Visualización de lecturas originales y corregidas.
- Gráfico de validación mediante regresión lineal.
- Tablas comparativas y estadísticos descriptivos.

**Descripción de cada vista:**

- **Carga de archivos:** dos cargadores independientes (certificadora y NIR) para archivos `.xlsx`. Mientras falte alguno, la aplicación indica que está esperando la carga de ambos.
- **Error porcentual por variable:** gráfico de barras horizontales con el MAPE de cada parámetro, ordenado de mayor a menor.
- **Selección de parámetro:** menú lateral para elegir la variable a analizar (Humedad, Grasa, Cenizas, Proteína, AGL, Cloruros o TBVN).
- **Análisis por parámetro:** tarjetas con Bias, MAE, MAPE y RMSE; tabla comparativa por muestra (RUMA, valor CERT, valor NIR y diferencia); tabla de estadísticos descriptivos e histograma de la distribución de errores.
- **Comparación CERT vs. NIR:** gráfico de líneas con ambas series por muestra, selector de orden y control deslizante del simulador de bias.
- **Validación mediante regresión lineal:** gráfico de dispersión NIR vs. CERT con la recta de regresión, la línea de concordancia perfecta (y = x), la ecuación y el R².

---

## 📄 Reporte PDF

Se genera un único reporte PDF descargable para el parámetro seleccionado, con título, resumen general, gráfico, estadísticos y tabla de datos. El documento contiene:

1. Resumen general de las métricas evaluadas.
2. Gráfico comparativo CERT vs. NIR por muestra.
3. Estadísticos descriptivos de ambos métodos.
4. Tabla completa de muestras evaluadas, identificadas por RUMA, con sus respectivos resultados y diferencias.

---

## 📈 Ejemplo de resultados

### Humedad (30 muestras)

| Métrica | Resultado |
|---|---|
| Bias | -0.1397 |
| MAE | 0.1997 |
| MAPE | 2.74 % |
| RMSE | 0.25 |
| Pendiente | 0.9428 |
| Intercepto | 0.2800 |
| R² | 0.9818 |

El equipo NIR presenta una lectura promedio ligeramente superior a la certificadora (7.33 frente a 7.19).

La relación entre ambos métodos es altamente lineal, con un R² de 0.9818. Sin embargo, la pendiente inferior a 1 evidencia una diferencia proporcional que puede aumentar ligeramente en muestras con mayores niveles de humedad.

### Error porcentual por parámetro

| Parámetro | MAPE |
|---|---|
| Proteína | 1.55 % |
| Cenizas | 2.13 % |
| Humedad | 2.74 % |
| Grasa | 4.89 % |
| Cloruros | 8.07 % |
| AGL | 8.73 % |
| TBVN | 9.87 % |

Los resultados muestran una mejor concordancia en los parámetros de composición (proteína, cenizas y humedad), mientras que cloruros, AGL y TBVN presentan mayores errores porcentuales.

---

## 🛠️ Tecnologías utilizadas

- Python
- Streamlit
- pandas
- NumPy
- scikit-learn
- Plotly
- Matplotlib
- Seaborn
- fpdf2
- openpyxl

---

## 🚀 Instalación y uso

El proyecto se gestiona con **uv**. Desde la carpeta del proyecto:

```bash
uv sync
uv run streamlit run app.py
```

**Archivos de entrada:** dos archivos `.xlsx` (certificadora y NIR) con una fila por muestra y las columnas `RUMA`, `HUMEDAD`, `GRASA`, `CENIZAS`, `PROTEINA`, `AGL`, `CLORUROS` y `TBVN`.

---

## 👨‍💻 Autor

**Leandro Richard Mazuelos Pastrana**

- 📧 Correo: mazuelosleandro0@gmail.com
- 🔗 LinkedIn: [leandro-mazuelos](https://www.linkedin.com/in/leandro-mazuelos-3419612b1/)

*Proyecto orientado al análisis estadístico y evaluación del desempeño de equipos NIR frente a resultados de laboratorio certificador.*
