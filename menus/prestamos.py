from menus.utils import URL_SERVER, pedir_opcion, pedir_id, _respuesta

import requests
import json
import streamlit as st

def mostrar_prestamo():
    id = pedir_id(" \n Ingresa el ID del prestamo del que quieres obtener información: \n")

    respuesta = requests.get(f"{URL_SERVER}/prestamo/{id}")

    if respuesta.status_code == 200:
        print("\n Información del prestamo: \n", json.dumps(respuesta.json(), indent=4))
    else:
        print(f"\n Error al obtener información: {respuesta.status_code}: ", respuesta.text)

def mostrar_prestamos():
    respuesta = requests.get(f"{URL_SERVER}/prestamos")

    if respuesta.status_code == 200:
        print("\n Listado de autores: \n", json.dumps(respuesta.json(), indent=4))
    else:
        print(f"\n Error al obtener información: {respuesta.status_code}: ", respuesta.text)

def crear_prestamo():
    usuario = pedir_id("\n Ingresa el id del usuario: \n")
    libro = pedir_id("\n Ingresa el id del libro: \n")
    respuesta = requests.post(f"{URL_SERVER}/prestamo", json={"usuario": usuario, "libro": libro})
    if respuesta.status_code == 200:
        print("\n Prestamo Creado con éxito \n", json.dumps(respuesta.json(), indent=4))
    else:
        print(f"\n Error al crear {respuesta.status_code}: ", respuesta.text)

def renovar_prestamo():
    id = pedir_id(" \n Ingresa el ID del prestamo que quieres modificar: \n")
    
    respuesta = requests.patch(f"{URL_SERVER}/prestamo/{id}/renovar")

    if respuesta.status_code == 200:
        print("\n Prestamo actualizado con éxito", json.dumps(respuesta.json(), indent=4))
    else:
        print(f"\n Error al modificar prestamo: {id}, {respuesta.status_code}", respuesta.text)

def devolver_prestamo():
    id = pedir_id(" \n Ingresa el ID del prestamo que quieres devolver: \n")

    respuesta = requests.patch(f"{URL_SERVER}/prestamo/{id}/devolver")

    if respuesta.status_code == 200:
        print("\n Prestamo devuelto con éxito", json.dumps(respuesta.json(), indent=4))
    else:
        print(f"\n Error al devolver el prestamo: {id}, {respuesta.status_code}", respuesta.text)


def mostrar_menu_prestamo():
    opcion = 0
    while opcion != 6:
        print("\n --- Menú prestamos --- \n")
        print(" 1 - Mostrar prestamo por ID \n 2 - Mostrar Todos los prestamos \n 3 - Crear prestamo \n 4 - Renovar prestamo \n 5 - Devolver prestamo \n 6 - Volver al menú principal \n")
        opcion = pedir_opcion()

        if opcion == 1:
            mostrar_prestamo()
        elif opcion == 2:
            mostrar_prestamos()
        elif opcion == 3:
            crear_prestamo()
        elif opcion == 4:
            renovar_prestamo()
        elif opcion == 5:
            devolver_prestamo()

def render():
    st.header("Prestamos")

    mostrar_prestamoui, mostrar_prestamosui, crear_prestamoui, renovar_prestamoui, devolver_prestamoui = st.tabs(
        ["Mostrar prestamo", "Mostrar prestamos", "Crear prestamos", "Renovar prestamos", "Devolver prestamos"]
    )

    with mostrar_prestamoui:
        with st.form("mostrar_prestamouiform"):
            id_libro = st.number_input("ID del prestamo", min_value=1, step=1)
            enviar = st.form_submit_button("Consultar")

        if enviar:
            respuesta = requests.get(f"{URL_SERVER}/prestamo/{id_libro}")
            _respuesta(respuesta)

    with mostrar_prestamosui:
        with st.form("mostrar_prestamosuiform"):
            enviar = st.form_submit_button("Consultar prestamos")

        if enviar:
            respuesta = requests.get(f"{URL_SERVER}/prestamos")
            _respuesta(respuesta)


    with crear_prestamoui:
        with st.form("crear_prestamosuiform"):
            id_usuario = st.number_input("ID del usuario", min_value=1, step=1)
            id_libro = st.number_input("ID del libro", min_value=1, step=1)

            enviar = st.form_submit_button("Crear prestamo")

        if enviar:
            respuesta = requests.post(f"{URL_SERVER}/prestamo", json={"usuario": id_usuario, "libro": id_libro})
            _respuesta(respuesta)
    
    with renovar_prestamoui:
        with st.form("renovar_prestamoui"):
            id_libro = st.number_input("ID del prestamo", min_value=1, step=1)
            enviar = st.form_submit_button("Consultar")

        if enviar:
            respuesta = requests.patch(f"{URL_SERVER}/prestamo/{id}/renovar")
            _respuesta(respuesta)

    with devolver_prestamoui:
        with st.form("devolver_prestamoui"):
            id_libro = st.number_input("ID del prestamo", min_value=1, step=1)
            enviar = st.form_submit_button("Consultar")

        if enviar:
            respuesta = requests.patch(f"{URL_SERVER}/prestamo/{id}/devolver")
            _respuesta(respuesta)