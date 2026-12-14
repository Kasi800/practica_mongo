from Conector import ConectorMongoDB
from Operaciones import *

conector = ConectorMongoDB()
client = conector.conectarse()
db = client["alumnos"]
coleccion = db["alumnos"]

def menu():
    opciones = {
        "0": cargar_datos_iniciales,
        "1": op1, "2": op2, "3": op3, "4": op4, "5": op5,
        "6": op6, "7": op7, "8": op8, "9": op9, "10": op10,
        "11": op11, "12": op12, "13": op13, "14": op14, "15": op15,
        "16": op16, "17": op17, "18": op18, "19": op19, "20": op20
    }

    while True:
        print("\n" + "="*55)
        print("        GESTIÓN DE ALUMNOS - MONGODB (CRUD)")
        print("="*55)
        print(" 0  - [INICIALIZAR] Cargar datos de prueba")
        print(" 1  - Insertar un alumno")
        print(" 2  - Insertar varios alumnos")
        print(" 3  - Actualizar un alumno (Jorge Baron)")
        print(" 4  - Actualizar varios alumnos (edad 14)")
        print(" 5  - Buscar por un atributo (edad 14)")
        print(" 6  - Buscar por varios atributos (Matrícula + >=13 años)")
        print(" 7  - Alumnos sin 'contacto' nulo")
        print(" 8  - Alumnos sin el campo 'contacto'")
        print(" 9  - Alumnos llamados Paco o Carla ($in)")
        print(" 10 - Alumnos mayores de 14 años ($gt)")
        print(" 11 - Sin contacto O menores de 14 años ($or)")
        print(" 12 - Alumnos que NO se apellidan 'Gmail' ($ne)")
        print(" 13 - Eliminar un alumno (Paco Hotmail)")
        print(" 14 - Eliminar varios alumnos (nombre empieza por M)")
        print(" 15 - Listar ordenados por nombre ASCENDENTE")
        print(" 16 - Listar ordenados por nombre DESCENDENTE")
        print(" 17 - Listar limitado a 10 registros")
        print(" 18 - Buscar por Expresión Regular (empieza por J)")
        print(" 19 - Buscar con operador Array ($in)")
        print(" 20 - Buscar con operador Evaluation ($mod edad par)")
        print(" S  - Salir")
        print("="*55)

        eleccion = input("Elige una opción: ").strip().upper()

        if eleccion == "S":
            print("Saliendo del programa...")
            break
        elif eleccion in opciones:
            opciones[eleccion](coleccion)
            input("\nPresiona ENTER para continuar...")
        else:
            print("\n[!] Opción no válida. Introduce un número del 0 al 20 o 'S'.")

if __name__ == "__main__":
    menu()