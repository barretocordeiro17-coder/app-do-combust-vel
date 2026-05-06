import streamlit as st
st.title('Calculadora de Combustível⛽')
st.subheader('Escolha entre gasolina ou Etanol🍃')
gasol =  st.number_input('Digite o valor da gasolina',min_value = 0.0)
etanol = st.number_input('Digite o valor do Etanol', min_value = 0.0)
if gasol >0:
    resultado = etanol/gasol
    if resultado <0.7:
        msg = 'Abasteça com Etanol🍃'
    else:
        msg = 'Abasteça com Gasolina ⛽'
else:
    st.warning('Os valores não podem ser 0')
if st.button('Calcular'):
    st.info(msg)
    st.balloons()