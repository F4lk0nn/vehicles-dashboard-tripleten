
import streamlit as st
import pandas as pd
import plotly.express as px

st.header('Análise de anúncios de veículos')

car_data = pd.read_csv('vehicles_us.csv')

st.write('Explore os dados dos anúncios de veículos.')

hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Histograma da quilometragem dos veículos')

    fig = px.histogram(
        car_data,
        x='odometer',
        title='Distribuição da quilometragem dos veículos'
    )

    st.plotly_chart(fig, use_container_width=True)

scatter_button = st.button('Construir gráfico de dispersão')

if scatter_button:
    st.write('Relação entre preço e quilometragem')

    fig = px.scatter(
        car_data,
        x='odometer',
        y='price',
        title='Preço por quilometragem'
    )

    st.plotly_chart(fig, use_container_width=True)
