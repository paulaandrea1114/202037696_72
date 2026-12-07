"""Sistema simulado de gestión de energía solar fotovoltaica."""

from control.control_baterias import monitorear_baterias
from diccionarios.registros_mppt import main as consultar_mppt
from diccionarios.registros_mppt import mostrar_mapa_completo


def main():
    """Gestiona las funcionalidades del sistema integrado."""
    while True:
        print("\n" + "=" * 55)
        print("SISTEMA DE GESTIÓN DE ENERGÍA SOLAR FOTOVOLTAICA")
        print("=" * 55)
        print("1. Monitorear banco de baterías")
        print("2. Consultar registros del controlador MPPT")
        print("3. Ejecutar diagnóstico general")
        print("0. Salir del sistema")

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            monitorear_baterias()

        elif opcion == "2":
            consultar_mppt()

        elif opcion == "3":
            mostrar_mapa_completo()
            monitorear_baterias()

        elif opcion == "0":
            print("Sistema finalizado.")
            break

        else:
            print("ERROR: Seleccione una opción válida.")


if __name__ == "__main__":
    main()
