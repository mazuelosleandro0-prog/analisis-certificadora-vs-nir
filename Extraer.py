import pandas as pd 
from sklearn.metrics import root_mean_squared_error
from sklearn.metrics import mean_absolute_percentage_error
import numpy as np
from fpdf import FPDF,XPos,YPos
from datetime import datetime
from io import BytesIO
import matplotlib.pyplot as plt
import seaborn as sns 
import plotly.express as px
import plotly.graph_objects as go 
from sklearn.linear_model import LinearRegression
import numpy as np



# Paleta
BG       = "#0E1117"
TXT      = "#E6EAF0"
MUTED    = "#8B95A5"
GRID     = "#232A36"
PTS      = "#7AA2FF"   # muestras
REG      = "#22D3EE"   # regresión (cian)
IDEAL    = "#AEB7C4"   # y = x (gris claro)
HIGHLIGHT = "#FBBF24"  # muestras con mayor diferencia (ámbar
ruta_nir=r"C:\Users\richa\Downloads\nir_prueba.xlsx"
ruta_cert=r"C:\Users\richa\Downloads\cert_prueba.xlsx"

Nir=pd.read_excel(ruta_nir)
Cert=pd.read_excel(ruta_cert)
print(Nir)
print(Cert)


Columnas=['RUMA','HUMEDAD','GRASA','CENIZAS','PROTEINA','AGL','HISTAMINA','CLORUROS','TBVN']
Excluir=['RUMA','HISTAMINA']
def leer_archivo(ruta):
    data=pd.read_excel(ruta)
    data.columns = data.columns.str.strip().str.upper()
    columns=[c for c in data.columns if c in Columnas]
    return data[columns]

Nir=leer_archivo(ruta_nir)
Cert=leer_archivo(ruta_cert)

print(Nir.dtypes)

def calcular_resumenes(df1,df2):
    resumenes={}
    bias={}
    mae={}
    rmse={}
    mape={}
    estadisticos={}
    for i in [c for c in df2.columns if c not in Excluir]:
        resumenes[i]=pd.merge(df1[['RUMA',i]],df2[['RUMA',i]],on='RUMA',how='right',suffixes=('_CERT','_NIR')).dropna()
        resumenes[i]['DIFERENCIA'] = round((resumenes[i].iloc[:, 1] - resumenes[i].iloc[:, 2]),2)
        bias[i]=np.round(np.mean(resumenes[i]['DIFERENCIA']),4)
        mae[i]=np.round(np.mean(abs(resumenes[i]['DIFERENCIA'])),4)
        rmse[i]=np.round(root_mean_squared_error(resumenes[i].iloc[:, 1],resumenes[i].iloc[:, 2]),2)
        mape[i]=np.round(mean_absolute_percentage_error(resumenes[i].iloc[:, 1],resumenes[i].iloc[:, 2])* 100,2)
        
        mean_cert=np.round(np.mean(resumenes[i].iloc[:, 1]),2)
        mean_nir=np.round(np.mean(resumenes[i].iloc[:, 2]),2)
        cantidad_cert=len((resumenes[i].iloc[:, 1]))
        cantidad_nir=len((resumenes[i].iloc[:, 2]))
        sd_cert=np.round((resumenes[i].iloc[:, 1]).std(),2)
        sd_Nir=np.round((resumenes[i].iloc[:, 2]).std(),2)
        min_Cert=np.round(min(resumenes[i].iloc[:, 1]),2)
        max_Cert=np.round(max(resumenes[i].iloc[:, 1]),2)
        min_Nir=np.round(min(resumenes[i].iloc[:, 2]),2)
        max_Nir=np.round(max(resumenes[i].iloc[:, 2]),2)
        cv_Cert=np.round((sd_cert/abs(mean_cert))*100,2)
        cv_Nir=np.round((sd_Nir/abs(mean_nir))*100,2)
        estadisticos[i]=pd.DataFrame({"CERT":[cantidad_cert,mean_cert,sd_cert,min_Cert,max_Cert,cv_Cert],
                                      "NIR":[cantidad_nir,mean_nir,sd_Nir,min_Nir,max_Nir,cv_Nir]},
                                      index=["CANTIDAD","PROMEDIO","DS","MÍNIMO","MÁXIMO","CV (%)"])

    return resumenes,bias,mae,rmse,mape,estadisticos

Resumenes,Bias,Mae,Rmse,Mape,Estadisticos= calcular_resumenes(Cert,Nir)

def ajuste_bias(df,bias):
    df.iloc[:, 2]=np.round(df.iloc[:, 2]+bias,2)
    return df 


def grafico(data):
    plt.figure(figsize=(8, 3)) 
    sns.lineplot(data=data,x='RUMA',y=data.iloc[:,1],label='CERTIFICADORA',linewidth=2)
    sns.lineplot(data=data,x='RUMA',y=data.iloc[:,2],label='NIR',linewidth=2,color='#F40B61')
    plt.title("Comparación CERT vs NIR",fontname="times new roman")
    plt.xlabel("RUMA",fontname="times new roman")
    plt.ylabel("Valor",fontname="times new roman")
    plt.legend(prop={'family': 'Times New Roman', 'size': 9},loc='upper right',bbox_to_anchor=(1, 1),frameon=True)
    plt.grid(alpha=0.3)
    plt.xticks(rotation=45)
    plt.savefig("grafico.png", dpi=300, bbox_inches="tight")
    plt.close()



def agregar_tabla(titulo,pdf, df,n,reset_index):

    pdf.ln(8)

    # Título
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(0, 0, 0)

    pdf.cell(0, 8, titulo,
             new_x=XPos.LMARGIN,
             new_y=YPos.NEXT)

    pdf.ln(2)

    # Ancho de columnas
    ancho = n / len(df.columns)

    # Encabezados
    pdf.set_fill_color(5, 58, 92)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 9)
    reset=reset_index
    if reset== True:
        df = df.reset_index().rename(columns={'index': 'ESTADÍSTICO'})
    else:
        pass
    for columna in df.columns:
        pdf.cell(ancho, 8, str(columna),
                 border=1, align="C", fill=True)

    pdf.ln()

    # Filas
    pdf.set_font("Helvetica", "", 8)

    for posicion, (_, fila) in enumerate(df.iterrows()):

        # Colores alternados
        if posicion % 2 == 0:
            pdf.set_fill_color(235, 242, 247)
        else:
            pdf.set_fill_color(255, 255, 255)

        pdf.set_text_color(0, 0, 0)

        for valor in fila:
            pdf.cell(ancho, 7, str(valor),
                     border=1, align="C", fill=True)

        pdf.ln()



def generar_pdf(parametro,bias,mae,mape,graf,tabla1,tabla2,ruta=None):
    pdf=FPDF()
    pdf.add_page()


    pdf.set_fill_color(5,58,92)
    pdf.set_text_color(255,255,255)
    pdf.set_font("Helvetica","B",18)
    pdf.cell(0,15,f"ANÁLISIS CERT VS NIR", align="C",
             fill=True,new_x=XPos.LMARGIN,new_y=YPos.NEXT,border=0)
    
    pdf.ln(8)
    pdf.set_fill_color(5,58,92)
    pdf.set_text_color(0,0,0)
    pdf.set_font("Helvetica","B",13)
    pdf.cell(0,8,"Resumen General", align="l",new_x=XPos.LMARGIN,new_y=YPos.NEXT,border=0)
    pdf.ln(2)

    ahora=datetime.now()
    fecha_hora = ahora.strftime("%d/%m/%Y %H:%M")

    pdf.set_font("Helvetica","",11)
    pdf.cell(0,7, f"Fecha de Descarga: {fecha_hora}",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    pdf.cell(0,7, f"Parámetro Evaluado: {parametro.capitalize()}",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    pdf.cell(0,7, f"Bias: {bias}",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    pdf.cell(0,7, f"Error Porcentual Medio: {mape} %",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    pdf.cell(0,7, f"Error Abosulto Medio: {mae}",new_x=XPos.LMARGIN,new_y=YPos.NEXT)

    grafico(graf)
    pdf.ln(10)
    pdf.set_fill_color(242, 245, 248)
    pdf.rect(12, pdf.get_y(), 190, 100, style="F")
    pdf.image("grafico.png", x=15, w=180)
    agregar_tabla('Estadísticos Descriptivos', pdf,tabla1,80,True)
    pdf.ln(10)
    agregar_tabla('Datos Evaluados', pdf,tabla2,150,False)
    if ruta is None:
        return bytes(pdf.output())
    pdf.output(ruta)




def Linear_regression(data,i):
     

     x = data.iloc[:,[2]]  #  Equipo NIR
     y = data.iloc[:,1]  #  Método de referencia
     
     # Regresión lineal
     modelo = LinearRegression()

     modelo.fit(x,y)
     pendiente = modelo.coef_[0]
     intercepto = modelo.intercept_
     r2 = modelo.score(x,y)
     
     # Valores para las líneas
     x_line = np.linspace(x.min().iloc[0], x.max().iloc[0], 100)
     y_line = pendiente * x_line + intercepto
     
     # Crear gráfico
     fig = go.Figure()
     
     # Dispersión
     fig.add_trace(go.Scatter(
         x=x.iloc[:,0],
         y=y,
         mode="markers",
         name="Muestras",
         marker=dict(color="royalblue", size=8, opacity=0.7)
     ))
     
     # Línea de regresión
     fig.add_trace(go.Scatter(
         x=x_line,
         y=y_line,
         mode="lines",
         name="Regresión lineal",
         line=dict(color=REG, width=3)
     ))
     
     # Línea de concordancia perfecta
     fig.add_trace(go.Scatter(
         x=x_line,
         y=x_line,
         mode="lines",
         name="Concordancia perfecta (y=x)",
         line=dict(color="#8B95A5", dash="dash", width=2)
     ))
     
     # Ecuación y R2
     texto = (f"y = {intercepto:.4f} {pendiente:+.4f}x<br>"
        f"R² = {r2:.4f}")      
     
     fig.add_annotation(
     x=0.05, y=0.95,
     xref="paper", yref="paper",
     text=texto,
     showarrow=False,
     bgcolor="rgba(0,0,0,0)",
     bordercolor="rgba(0,0,0,0)",
     font=dict(
         color="white",
         size=14))
     # Diseño
     fig.update_layout(
         title="Validación: CERT vs NIR",
         xaxis_title=f"{i} NIR",
         yaxis_title=f"{i} CERT",
         template="plotly_white",
         width=900,
         height=600,paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)'
     )
     
     return fig


