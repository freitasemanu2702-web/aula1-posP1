import streamlit as st

st.title ("Meu Programa")
st.write ("Alô mundo")

nome = st.text_input("Digite o seu nome:")
if nome:
  st.write(nome.upper())
  
