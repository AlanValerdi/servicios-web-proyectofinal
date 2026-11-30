import streamlit as st
from menus.autor import render as autorRender
from menus.libro import render as libroRender
from menus.prestamos import render as prestamoRender
from menus.usuario import render as usuarioRender

st.title("Menús disponibles")
st.caption("Selecciona sobre qué entidad quieres realizar operaciones.")

tab1, tab2, tab3, tab4 = st.tabs(["Autor", "Libro", "Prestamos", "Usuario"])

with tab1:
    autorRender()
    
with tab2:
    libroRender()
    
with tab3:
    prestamoRender()

with tab4:
    usuarioRender()
    