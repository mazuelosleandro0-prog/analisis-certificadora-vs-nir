import streamlit as st
from Extraer import *
from Graficos import *
st.set_page_config(
    page_title="ANÁLISIS COMPARATIVO | CERTIFICADORA VS. NIR",layout='wide'
)


st.title("Análisis Comparativo: Certificadora vs. NIR")
st.write(
    "Carga los archivos de la certificadora y del equipo NIR "
    "para realizar la comparación de resultados y evaluar "
    "el desempeño predictivo del equipo."
)

Archivo1=st.file_uploader("Archivo excel Certificadora",type="xlsx")
Archivo2=st.file_uploader("Archivo excel Nir",type="xlsx")

# guardamos en cache el pdf
@st.cache_data
def generar_pdf_cache(parametro, bias, mae, mape, datos,tabla1,tabla2):
    return generar_pdf(parametro,bias,mae,mape,datos,tabla1,tabla2)



# formato de las tarjetas



st.markdown("""
<style>

/* ================================= */
/* FONDO GENERAL */
/* ================================= */
.stApp {
    background: #0B1220;
}

/* SIDEBAR */
[data-testid="stSidebar"],
[data-testid="stSidebarContent"] {
    background-color: #0E1628;
}

/* ================================= */
/* FILE UPLOADER */
/* ================================= */
[data-testid="stFileUploader"] {
    background-color: transparent;
    border: none;
    padding: 0;
}

[data-testid="stFileUploader"] label {
    color: #E6EDF3;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #0E1628;
    border: 1px dashed #14B8A6;
    border-radius: 10px;
}

[data-testid="stFileUploaderDropzone"]:hover {
    background-color: #12203A;
    border-color: #2DD4BF;
}

[data-testid="stFileUploaderDropzone"] small {
    color: #9FB0C3;
}

[data-testid="stFileUploader"] button {
    background-color: #14B8A6;
    color: #04121A;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

[data-testid="stFileUploader"] button:hover {
    background-color: #2DD4BF;
    color: #04121A;
}

/* ================================= */
/* BOTÓN DESCARGAR PDF */
/* ================================= */
[data-testid="stDownloadButton"] button {
    background-color: #14B8A6;
    color: #04121A;
    border: 1px solid #14B8A6;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: 600;
    transition: all 0.3s ease;
}

[data-testid="stDownloadButton"] button:hover {
    background-color: #2DD4BF;
    border-color: #2DD4BF;
    color: #04121A;
    transform: translateY(-2px);
}

[data-testid="stDownloadButton"] button p {
    color: #04121A;
}

/* ================================= */
/* TARJETAS METRIC */
/* ================================= */
[data-testid="stMetric"] {
    background-color: #111B2E;
    border: 1px solid #1E2D47;
    border-radius: 12px;
    padding: 15px;
}

/* ================================= */
/* FILTROS SELECTBOX */
/* ================================= */

/* CONTENEDOR PRINCIPAL */
[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #0E1628 !important;
    border: 1px solid #1E2D47 !important;
    border-radius: 8px !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover {
    border-color: #14B8A6 !important;
}

[data-testid="stSelectbox"] span {
    color: #E6EDF3 !important;
}

/* INPUT */
[data-testid="stSelectbox"] input[role="combobox"] {
    background-color: #0E1628 !important;
    color: #E6EDF3 !important;
}

/* LISTA DESPLEGABLE */
[role="listbox"] {
    background-color: #0E1628 !important;
    border: 1px solid #1E2D47 !important;
}

/* OPCIONES */
[role="option"] {
    background-color: #0E1628 !important;
    color: #E6EDF3 !important;
}

/* HOVER */
[role="option"]:hover {
    background-color: #16233B !important;
}

/* OPCIÓN SELECCIONADA */
[role="option"][aria-selected="true"] {
    background-color: #123B3A !important;
    color: #5EEAD4 !important;
}

/* ================================= */
/* FLECHA DEL SELECTBOX */
/* ================================= */

/* COLOR DEL ICONO SVG */
[data-testid="stSelectbox"] [data-baseweb="select"] svg {
    color: #E6EDF3 !important;
    fill: #E6EDF3 !important;
}

/* FONDO DEL BOTÓN DE LA FLECHA */
[data-testid="stSelectbox"] [data-baseweb="select"] > div > div:last-child {
    background-color: #0E1628 !important;
    border-left: 1px solid #1E2D47 !important;
}

/* HOVER DE LA FLECHA */
[data-testid="stSelectbox"] [data-baseweb="select"] > div > div:last-child:hover {
    background-color: #12203A !important;
}

/* ================================= */
/* SLIDER */
/* ================================= */
[data-testid="stSlider"] [role="slider"] {
    background-color: #14B8A6 !important;
}

/* ================================= */
/* TABLAS DATAFRAME - GLIDE */
/* ================================= */

/* CONTENEDOR PRINCIPAL */
[data-testid="stDataFrame"] {
    background: transparent !important;
    border: none !important;
}

/* CONTENEDOR GLIDE */
[data-testid="stDataFrame"] .stDataFrameGlideDataEditor {
    background: transparent !important;
    border: none !important;
}

/* SCROLLER */
[data-testid="stDataFrame"] .dvn-scroller {
    background: transparent !important;
}

/* CONTENEDOR INTERNO */
[data-testid="stDataFrame"] .dvn-scroll-inner,
[data-testid="stDataFrame"] .dvn-stack {
    background: transparent !important;
}

</style>
""", unsafe_allow_html=True)


if Archivo1 is not None and Archivo2 is not None:
    Cert=leer_archivo(Archivo1)
    Nir=leer_archivo(Archivo2)
    Resumenes,Bias,Mae,Rmse,Mape,Estadisticos= calcular_resumenes(Cert,Nir)

    # Gráfico de desempeño por parámetro
    fig=graficar_error_por_parametro(Mape)
    st.plotly_chart(fig, use_container_width=True)
    
    st.sidebar.header("Filtros")
    parametro_seleccionado=st.sidebar.selectbox("Seleccione un parámetro:",
                                                  options=[c for c in Nir.columns if c not in ['RUMA','HISTAMINA']])

    if not parametro_seleccionado :
        st.info("Seleccione un parámetro para el análisis..")
    else:
        st.subheader(f"ANÁLISIS DE {parametro_seleccionado}",divider=True)

        col1,col2,col3,col4=st.columns(4)
        with col1:
            st.metric("Bias",Bias[parametro_seleccionado],border=True)
        with col2:
            st.metric("Error Absoluto Medio",Mae[parametro_seleccionado],border=True)
        with col3:
             st.metric("Error Porcentual Medio",f"{Mape[parametro_seleccionado]} %",border=True)
        with col4:
            st.metric("RMSE",Rmse[parametro_seleccionado],border=True)
        
        col1,col2,col3=st.columns([2,1,2])
        with col1:
            st.subheader("Tabla Comparativa")
            st.dataframe(Resumenes[parametro_seleccionado],width='content',hide_index=True)
        with col2:
            st.subheader("Estadísticos")
            st.dataframe(Estadisticos[parametro_seleccionado],width='content')
        with col3:
            st.subheader("Distribución de Errores")
            
            # Histograma de Frecuencia de errores
            fig=histograma(Resumenes[parametro_seleccionado]['DIFERENCIA'].values)
            st.plotly_chart(fig, use_container_width=True)

        
        datos = Resumenes[parametro_seleccionado].copy()
        
        # Selector de orden
        
        orden = st.selectbox(
            "Ordenar muestras por diferencia:",options=
            ["Orden original", "Ascendente", "Descendente"],index=0
        )
    
        # Ordenar datos
        if orden == "Ascendente":
            datos = datos.sort_values('DIFERENCIA', ascending=True)
        
        elif orden == "Descendente":
            datos = datos.sort_values('DIFERENCIA', ascending=False)

        
        bias_original = float(Bias[parametro_seleccionado])
       
                
        sin_ajuste=datos.copy()

        correccion = st.slider("Ajustar Corrección del Bias",min_value=bias_original-5.0,
                                max_value=bias_original+5.0,value=0.0,step=0.01,
                                 help="Desplaza el resultado NIR para simular una corrección del sesgo.")
        
        # Función para simular un ajuste Bias
        ajuste=ajuste_bias(datos,correccion)

        
        # Visualizar la relación CERT vs NIR después del ajuste Bias
        fig = graficar_cert_vs_nir(ajuste,parametro_seleccionado)
        st.plotly_chart(fig, use_container_width=True)

        # Visualizar la regresión lineal con los datos originales (sin corrección Bias)
        fig=Linear_regression(sin_ajuste,parametro_seleccionado)
        st.plotly_chart(fig, use_container_width=True)

        # Creamos boton y vinculamos la generación de nuestro pdf
        
        pdf_bytes=generar_pdf_cache(parametro_seleccionado,
                                     Bias[parametro_seleccionado],
                                     Mae[parametro_seleccionado],
                                     Mape[parametro_seleccionado],sin_ajuste,
                                     Estadisticos[parametro_seleccionado],
                                     Resumenes[parametro_seleccionado])
        st.download_button("Descargar reporte PDF",
                                    data=pdf_bytes,
                                    file_name="Análisis_Bias.pdf",
                                    mime="application/pdf")

               
else:
    st.info("Esperando la carga de ambos archivos...")



