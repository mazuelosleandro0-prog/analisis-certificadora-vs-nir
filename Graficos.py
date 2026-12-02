import plotly.express as px
import plotly.graph_objects as go 



def graficar_error_por_parametro(data):
    fig = px.bar(x=list(data.values()),y=list(data.keys()),orientation='h',title='Error % por variable')
    fig.update_traces(marker=dict(color="#A6286D", cornerradius=10))
    fig.update_layout( yaxis={'categoryorder': 'total ascending'}, xaxis_title='Error porcentual (%)',
                      yaxis_title='Parámetros analizados', title_x=0.5,paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)')
    fig.update_traces(
    texttemplate='%{x:.2f}%',
    textposition='outside')
    return fig


def histograma(data):
    fig = px.histogram(x=list(data),nbins=6,title=False,
                              labels={"DIFERENCIA": "Error (CERT - NIR)"},color_discrete_sequence=["skyblue"])
    fig.update_layout(xaxis_title="Diferencia CERT - NIR",yaxis_title="Frecuencia",bargap=0.1,paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)'
                              )
    fig.update_traces(marker=dict(color="#A6286D"))
    return fig 


def graficar_cert_vs_nir(data,parametro_seleccionado):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=data['RUMA'], y=data.iloc[:, 1],mode='lines+markers',name='Certificadora',line=dict(color='#1f77b4')))
    fig.add_trace(go.Scatter(x=data['RUMA'],y=data.iloc[:, 2],mode='lines+markers',name='NIR',line=dict(color='#A6286D')))
    fig.update_layout(title=f'Comparación CERT vs. NIR - {parametro_seleccionado}',
                      title_x=0.5,
                      xaxis_title='Número de muestra (RUMA)',
                      yaxis_title='Resultado',
                      legend_title='Método',
                      hovermode='x unified',
                      paper_bgcolor='rgba(0,0,0,0)',
                      plot_bgcolor='rgba(0,0,0,0)')
    return fig 


        
