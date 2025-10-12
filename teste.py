import streamlit as st

st.title ("Meu Programa")
st.write ("Alô mundo, meu programa foi feito na FGV Direito Rio, durante as aulas de programação com o professor Josir. ")

nome = st.text_input("Digite o seu nome:")
if nome:
  st.write(nome.upper())

numero = int(input("Digite um número: "))
if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")
st.write ("Obrigada por utilizar o meu programa!")
  
