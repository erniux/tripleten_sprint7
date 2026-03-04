import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# Leer el archivo CSV en un DataFrame
car_data = pd.read_csv('vehicles_us.csv')

# Encabezado de la aplicación
st.header('Análisis de anuncios de venta de vehículos')

# Botón para construir histograma
hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Creación de un histograma para la columna odometer')

    fig = go.Figure(data=[go.Histogram(x=car_data['odometer'])])

    fig.update_layout(
        title='Distribución del kilometraje de los vehículos',
        xaxis_title='Kilometraje',
        yaxis_title='Frecuencia'
    )

    st.plotly_chart(fig)

# Botón para construir gráfico de dispersión
scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:
    st.write('Creación de un gráfico de dispersión entre odometer y price')

    fig = go.Figure(data=[go.Scatter(
        x=car_data['odometer'],
        y=car_data['price'],
        mode='markers'
    )])

    fig.update_layout(
        title='Relación entre kilometraje y precio',
        xaxis_title='Kilometraje',
        yaxis_title='Precio'
    )

    st.plotly_chart(fig)