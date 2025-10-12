import streamlit as st

st.title ("Meu Programa")
st.write ("Alô mundo, meu programa foi feito na FGV Direito Rio, durante as aulas de programação com o professor Josir. ")

nome = st.text_input("Digite o seu nome:")
if nome:
  st.write(nome.upper())

python soma.py
a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
print("A soma é:", a + b)
st.write ("Obrigada por utilizar o meu programa!")
  
