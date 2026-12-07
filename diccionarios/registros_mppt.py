"""Tarea 3"""

# Paso 1. Diccionario anidado corregido

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

# Nombres descriptivos para facilitar las consultas.

nombres_registros = {
    "0x10": "Voltaje del arreglo FV",
    "0x11": "Corriente de carga de bateria",
    "0x15": "Estado del relevador de salida",
}


# Paso 2. Función de consulta segura con .get().

def consultar_registro(entrada):
    """Busca por direccion, nombre u origen y muestra los datos."""

    termino = entrada.strip().casefold()
    direccion = termino
    datos = mppt_phocos.get(direccion)

    # Buscar por nombre u origen si no coincide la direccion
    if datos is None:
        for clave, registro in mppt_phocos.items():
            nombre = nombres_registros.get(clave, "")
            origen = registro.get("hardware_source", "")

            if termino in (nombre.casefold(), origen.casefold()):
                direccion = clave
                datos = registro
                break

   # Buscar por nombre u origen si no coincide la dirección.
    if datos is None:
        print("\nERROR: No se encontro el registro solicitado.")
        print("Direcciones validas: " + ", ".join(mppt_phocos.keys()))
        return False

    # Mostrar error si el registro no existe.
    print("\n--- REGISTRO ENCONTRADO ---")
    print(f"Direccion: {direccion}")
    print(f"Nombre: {nombres_registros.get(direccion, 'N/D')}")
    print(f"Origen: {datos.get('hardware_source', 'N/D')}")
    print(f"Limite numerico: {datos.get('max_safe_value', 'N/D')}")
    print(f"Bandera del sistema: {datos.get('system_flag', 'N/D')}")

    return True


# Paso 3. Función para mostrar el mapa completo.

def mostrar_mapa_completo():
    """Presenta todos los registros de forma tabular."""

    print("\n" + "=" * 91)
    print(" MAPA DE REGISTROS - CONTROLADOR SOLAR PHOCOS MPPT")
    print("=" * 91)

    print(
        f"{'Direccion':<12} {'Nombre':<32} "
        f"{'Origen':<15} {'Limite':<12} {'Bandera':<8}"
    )
    print("-" * 91)

    for direccion, datos in mppt_phocos.items():
        nombre = nombres_registros.get(direccion, "N/D")
        origen = datos.get("hardware_source", "N/D")
        limite = datos.get("max_safe_value", "N/D")
        bandera = str(datos.get("system_flag", "N/D"))

        print(
            f"{direccion:<12} {nombre:<32} "
            f"{origen:<15} {limite!s:<12} {bandera:<8}"
        )

    print("=" * 91)


# Paso 4. Bucle principal de consultas controlado.
def main():
    """Permite un maximo de cinco consultas no vacias."""

    print("SISTEMA DE CONSULTA - CONTROLADOR SOLAR FOTOVOLTAICO")
    print("Tarea 3 - Lenguajes Interpretados")

    # Mostrar todos los registros disponibles.
    mostrar_mapa_completo()

    # Control numérico del ciclo de consultas.
    max_consultas = 5
    contador = 0

    print(f"\nPuede realizar un maximo de {max_consultas} consultas.")
    print("Busque por direccion, nombre u origen.")
    print("Escriba 'salir' para terminar antes.")

    while contador < max_consultas:

        entrada = input(
            f"\n[Consulta {contador + 1}/{max_consultas}] "
            "Ingrese un registro: "
        ).strip()

       # Salida anticipada.
        if entrada.casefold() == "salir":
            print("Finalizacion solicitada por el usuario.")
            break

        # Validar que la entrada no esté vacía.
        if not entrada:
            print("Debe ingresar una direccion o nombre.")
            print("Intente de nuevo.")
            continue

        # Ejecutar consulta segura.
        consultar_registro(entrada)
        contador += 1

    # Mensajes de finalización.
    if contador >= max_consultas:
        print(f"\nLimite de {max_consultas} consultas alcanzado.")

    print(f"Programa finalizado. Consultas realizadas: {contador}.")


# Punto de entrada.

if __name__ == "__main__":
    main()
