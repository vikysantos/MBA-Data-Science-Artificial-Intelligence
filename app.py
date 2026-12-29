import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv('vehicles_us.csv')

st.header('Anúncios de venda de carros')

if st.button('Criar histograma'):
    st.write('Histograma da quilometragem')
    fig = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig)

if st.button('Criar gráfico de dispersão'):
    st.write('Relação entre quilometragem e preço')
    fig = px.scatter(car_data, x="odometer", y="price")
    st.plotly_chart(fig)
