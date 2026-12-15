import streamlit as st
st.title("Python for Analytics Ed. 65")
st.sidebar.image ("DMC.png")
st.sidebar.title ("Parámetros")
st.write("Elaborado por: Alfredo Perez")

st.image("Python_logo.png", width=300)


Inicio_lista = st.number_input("Ingrese el valor inicial del rango de su lista", value= 0)
fin_lista = st.number_input("Ingrese el valor final del rango de su lista", value= 0)
lista = list(range(inicio_lista, fin_iista))
st.write(lista)

st.sidebar.selecbox("selecione un módulo", ["Listas", "Arreglos" ,"Funciones", "POO"])
