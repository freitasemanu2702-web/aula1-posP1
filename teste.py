import streamlit as st

st.title ("Meu Programa")
st.write ("Alô mundo, meu programa foi feito na FGV Direito Rio, durante as aulas de programação com o professor Josir. ")

nome = st.text_input("Digite o seu nome:")
if nome:
  st.write(nome.upper())

idade = input ("Digite a sua idade:") 
profissao = st.text_input ("Digite sua profissão:")
st.write ("Obrigada por utilizar o meu programa!")
  
