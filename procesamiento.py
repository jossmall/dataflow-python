import pandas as pd


def leer_archivo(archivo):

    if archivo.name.lower().endswith(".csv"):
        datos = pd.read_csv(archivo)
    else:
        datos = pd.read_excel(archivo)

    return datos

def validar_columnas(datos):

    columnas_obligatorias = [
        "id_venta",
        "fecha",
        "producto",
        "categoria",
        "cantidad",
        "precio_unitario"
    ]

    columnas_faltantes = []

    for columna in columnas_obligatorias:
        if columna not in datos.columns:
            columnas_faltantes.append(columna)

    return columnas_faltantes

def detectar_duplicados(datos):

    duplicados = datos[datos.duplicated()]

    return duplicados

def es_vacio(columna):

    return columna.isna() | (columna.astype("string").str.strip() == "").fillna(False)

def detectar_vacios(datos):

    columnas_obligatorias = [
        "id_venta",
        "fecha",
        "producto",
        "categoria",
        "cantidad",
        "precio_unitario"
    ]

    comprobacion = datos[columnas_obligatorias].apply(es_vacio)

    vacios = datos[comprobacion.any(axis=1)]

    return vacios

def detectar_fechas_invalidas(datos):

    fechas = pd.to_datetime(datos["fecha"], format="%Y-%m-%d", errors="coerce")

    fechas_invalidas = datos[fechas.isna() & datos["fecha"].notna()]

    return fechas_invalidas

def detectar_cantidades_invalidas(datos):

    cantidades = pd.to_numeric(datos["cantidad"], errors="coerce")

    condicion = (
        cantidades.isna() |
        (cantidades <= 0) |
        (cantidades % 1 != 0)
    )

    cantidades_invalidas = datos[condicion & datos["cantidad"].notna()]

    return cantidades_invalidas

def detectar_precios_invalidos(datos):

    precios = pd.to_numeric(datos["precio_unitario"], errors="coerce")

    condicion = (
        precios.isna() |
        (precios <= 0) |
        (precios == float("inf"))
    )

    precios_invalidos = datos[condicion & datos["precio_unitario"].notna()]

    return precios_invalidos

def clasificar_errores(datos):

    resultado = datos.copy()

    resultado["motivo_error"] = ""

    validaciones = {
        "Registro duplicado": detectar_duplicados(datos),
        "Identificador repetido": detectar_ids_repetidos(datos),
        "Campo vacío": detectar_vacios(datos),
        "Fecha incorrecta": detectar_fechas_invalidas(datos),
        "Cantidad incorrecta": detectar_cantidades_invalidas(datos),
        "Precio incorrecto": detectar_precios_invalidos(datos)
    }

    for motivo, registros in validaciones.items():

        for indice in registros.index:

            if resultado.loc[indice, "motivo_error"] == "":
                resultado.loc[indice, "motivo_error"] = motivo
            else:
                resultado.loc[indice, "motivo_error"] += " | " + motivo

    registros_incorrectos = resultado[resultado["motivo_error"] != ""]

    return registros_incorrectos

def detectar_ids_repetidos(datos):

    sin_duplicados = datos.drop_duplicates()

    ids_repetidos = sin_duplicados[
        sin_duplicados["id_venta"].duplicated(keep=False) &
        sin_duplicados["id_venta"].notna()
    ]

    return ids_repetidos

def obtener_registros_validos(datos, registros_incorrectos):

    registros_validos = datos.drop(registros_incorrectos.index)

    return registros_validos

def convertir_tipos(datos):

    datos = datos.copy()

    datos["fecha"] = pd.to_datetime(datos["fecha"], format="%Y-%m-%d")

    datos["cantidad"] = pd.to_numeric(datos["cantidad"]).astype(int)

    datos["precio_unitario"] = pd.to_numeric(datos["precio_unitario"]).astype(float)

    return datos

def limpiar_textos(datos):

    datos = datos.copy()

    datos["producto"] = datos["producto"].astype("string").str.strip()

    datos["categoria"] = datos["categoria"].astype("string").str.strip()

    return datos

def calcular_importes(datos):

    datos = datos.copy()

    datos["importe_total"] = (
        datos["cantidad"] * datos["precio_unitario"]
    ).round(2)

    return datos

def calcular_calidad(datos, registros_validos):

    total = len(datos)
    validos = len(registros_validos)

    if total == 0:
        return 0

    calidad = (validos / total) * 100

    return round(calidad, 2)