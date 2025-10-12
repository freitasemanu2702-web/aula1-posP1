import streamlit as st

st.title ("Meu Programa")
st.write ("Alô mundo, meu programa foi feito na FGV Direito Rio, durante as aulas de programação com o professor Josir. ")

nome = st.text_input("Digite o seu nome:")
if nome:
  st.write(nome.upper())

texto = st.text_input("Digite uma frase:")
vogais = "AEIOUaeiou"
contador = 0
for letra in texto:
  if letra in vogais:
    contador += 1
st.write ("A frase tem", contador, "vogais.")
st. write ("Obrigada por utilizar o meu programa!")


  
