import streamlit as st
import streamlit as st

from procesamiento import (
    leer_archivo,
    validar_columnas,
    detectar_duplicados,
    detectar_vacios,
    detectar_fechas_invalidas,
    detectar_cantidades_invalidas,
    detectar_precios_invalidos,
    clasificar_errores,
    obtener_registros_validos,
    convertir_tipos,
    limpiar_textos,
    calcular_importes,
    calcular_calidad

)

st.title("DataFlow")

st.write("Automatización y análisis de datos empresariales")

# Seleccionar archivo
archivo = st.file_uploader("Selecciona un archivo CSV o Excel", type=["csv", "xlsx"])

if archivo is not None:

    # Leer archivo
    try:
        datos = leer_archivo(archivo)

    except Exception:
        st.error("No se ha podido leer el archivo.")
        st.stop()

    # Comprobar si hay datos
    if datos.empty:
        st.warning("El archivo no contiene registros.")
        st.stop()

    # Comprobar las columnas obligatorias
    columnas_faltantes = validar_columnas(datos)

    if len(columnas_faltantes) > 0:
        st.error("Faltan columnas obligatorias en el archivo.")

        for columna in columnas_faltantes:
            st.write("- " + columna)

        st.stop()

    # Mostrar datos originales
    st.subheader("Datos originales")
    st.dataframe(datos)

    # Información del archivo
    st.subheader("Información del archivo")
    st.write("Número de registros:", datos.shape[0])
    st.write("Número de columnas:", datos.shape[1])

    # Detectar registros duplicados
    duplicados = detectar_duplicados(datos)

    st.subheader("Registros duplicados")
    st.write("Total de duplicados:", len(duplicados))

    st.dataframe(duplicados)

    # Detectar campos vacíos
    vacios = detectar_vacios(datos)

    st.subheader("Registros con campos vacíos")
    st.write("Total de registros:", len(vacios))

    st.dataframe(vacios)

    # Detectar fechas incorrectas
    fechas_invalidas = detectar_fechas_invalidas(datos)

    st.subheader("Registros con fechas incorrectas")
    st.write("Total de registros:", len(fechas_invalidas))

    st.dataframe(fechas_invalidas)

    # Detectar cantidades incorrectas
    cantidades_invalidas = detectar_cantidades_invalidas(datos)

    st.subheader("Registros con cantidades incorrectas")
    st.write("Total de registros:", len(cantidades_invalidas))

    st.dataframe(cantidades_invalidas)

    # Detectar precios incorrectos
    precios_invalidos = detectar_precios_invalidos(datos)

    st.subheader("Registros con precios incorrectos")
    st.write("Total de registros:", len(precios_invalidos))

    st.dataframe(precios_invalidos)

    # Clasificar los registros incorrectos
    registros_incorrectos = clasificar_errores(datos)

    st.subheader("Resumen de registros incorrectos")
    st.write("Total de registros incorrectos:", len(registros_incorrectos))

    st.dataframe(registros_incorrectos)

    # Obtener los registros válidos
    registros_validos = obtener_registros_validos(datos, registros_incorrectos)

    # Convertir los tipos de datos
    registros_validos = convertir_tipos(registros_validos)

    # Limpiar los textos
    registros_validos = limpiar_textos(registros_validos)

    # Calcular los importes
    registros_validos = calcular_importes(registros_validos)

    st.subheader("Registros válidos")
    st.write("Total de registros válidos:", len(registros_validos))

    st.dataframe(registros_validos,column_config=
      {"fecha": st.column_config.DateColumn
       (
            "Fecha",
            format="DD/MM/YYYY"
        )
    }
    )

    # Calcular la calidad de los datos
    calidad = calcular_calidad(datos, registros_validos)

    st.subheader("Calidad de los datos")

    st.write("Registros analizados:", len(datos))
    st.write("Registros válidos:", len(registros_validos))
    st.write("Registros descartados:", len(registros_incorrectos))
    st.write("Calidad de los datos:", str(calidad) + "%")

else:
    st.info("Sube un archivo para comenzar.")






