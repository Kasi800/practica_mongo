from Utils import imprimir_resultados


def cargar_datos_iniciales(coleccion):
    """Carga alumnos de prueba diseñados específicamente para que funcionen todas tus operaciones."""
    coleccion.drop()
    
    alumnos_prueba = [
        {"nombre": "Jorge", "apellido": "Baron", "edad": 13, "matriculaHonor": False, "contacto": "600111222"},
        {"nombre": "Lucia", "apellido": "Perez", "edad": 14, "matriculaHonor": False},
        {"nombre": "Carlos", "apellido": "Ruiz", "edad": 14, "matriculaHonor": True, "contacto": None},
        {"nombre": "Elena", "apellido": "Gomez", "edad": 16, "matriculaHonor": True, "contacto": "600333444"},
        {"nombre": "Javier", "apellido": "Lopez", "edad": 15, "matriculaHonor": True},
        {"nombre": "Sofia", "apellido": "Diaz", "edad": 12, "matriculaHonor": False, "contacto": "600555666"},
        {"nombre": "Alvaro", "apellido": "Sanz", "edad": 15, "matriculaHonor": False, "contacto": None},
        {"nombre": "Beatriz", "apellido": "Mora", "edad": 17, "matriculaHonor": True, "contacto": "600777888"},
        {"nombre": "Diego", "apellido": "Vega", "edad": 13, "matriculaHonor": False},
        {"nombre": "Nuria", "apellido": "Castro", "edad": 16, "matriculaHonor": True, "contacto": "600999000"},
        {"nombre": "Hugo", "apellido": "Ortiz", "edad": 14, "matriculaHonor": False, "contacto": None}
    ]
    
    res = coleccion.insert_many(alumnos_prueba)
    print(f"\n[0] Base de datos reiniciada. Se han cargado {len(res.inserted_ids)} alumnos iniciales:")
    imprimir_resultados(coleccion.find())

#1 - Inserta un registro en una Colección (0.5 puntos)
def op1(coleccion):
    alumno_insertar = { "nombre": "Mario", "apellido": "Hotmail", "edad": 15 }
    resultado = coleccion.insert_one(alumno_insertar)
    
    print(f"\n[1] Registro insertado:")
    imprimir_resultados(coleccion.find({"_id": resultado.inserted_id}))

#2 - Insertar varios registros en una Coleccion  (0.5 puntos)
def op2(coleccion):
    alumnos_insertar = [
    { "nombre": "Marta", "apellido": "Gmail", "edad": 14, "matriculaHonor": True, "contacto": None },
    { "nombre": "Paco", "apellido": "Hotmail", "edad": 17, "matriculaHonor": False, "contacto": "644562281" },
    { "nombre": "Pepe", "apellido": "Rodríguez", "edad": 12, "matriculaHonor": True, "contacto": "777679921" },
    { "nombre": "Carla", "apellido": "Picasso", "edad": 16, "contacto": None }
    ]
    resultado = coleccion.insert_many(alumnos_insertar)

    print(f"\n[2] Registros insertados ({len(resultado.inserted_ids)}):")
    imprimir_resultados(coleccion.find({"_id": {"$in": resultado.inserted_ids}}))

#3 - Actualizar un registro de una Colección  (0.5 puntos)
def op3(coleccion):
    filtro = { "nombre": "Jorge", "apellido": "Baron" }
    nuevos_valores = { "$set": { "edad": 14 } }
    print("\n[3] Registros actuales:")
    imprimir_resultados([coleccion.find_one(filtro)])
    res = coleccion.update_one(filtro, nuevos_valores)
    print(f"\n[3] Registros actualizados ({res.modified_count}):")
    imprimir_resultados([coleccion.find_one(filtro)])

#4 - Actualizar varios registros en una Colección  (0.5 puntos)
def op4(coleccion):
    filtro = { "edad": 14 }
    nuevos_valores = { "$set": { "matriculaHonor": True } }
    print("\n[4] Registros actuales:")
    imprimir_resultados(coleccion.find(filtro))
    res = coleccion.update_many(filtro, nuevos_valores)
    print(f"\n[4] Registros actualizados ({res.modified_count}):")
    imprimir_resultados(coleccion.find(filtro))

#5 - Obtener varios registros por un filtro de un atributo dentro de una Colección  (0.5 puntos)
def op5(coleccion):
    print("\n[5] Alumnos con 14 años:")
    imprimir_resultados(coleccion.find({ "edad": 14 }))

#6 - Obtener varios registros por un filtro por varios atributos dentro de una Colección  (0.5 puntos)
def op6(coleccion):
    print("\n[6] Alumnos con matricula de honor y mayor igual a 13 años:")
    imprimir_resultados(coleccion.find({ "matriculaHonor": True, "edad": {"$gte": 13} }))

#7 - Obtener todos los registros que no tengan valores nulos en un atributo dentro de una Colección (Debe existir atributos con valor a nulo)  (0.5 puntos)
def op7(coleccion):
    print("\n[7] Alumnos sin un valor nulo en el campo 'Contacto':")
    imprimir_resultados(coleccion.find({ "contacto": {"$ne": None} }))

#8 - Obtener todos los registros que no tengan un atributo en concreto dentro de una Colección (Debe existir registros que tengan no tengan ese atributo)  (0.5 puntos)
def op8(coleccion):
    print("\n[8] Alumnos sin 'Contacto' como campo:")
    imprimir_resultados(coleccion.find({ "contacto": {"$exists": False} }))

#9 - Obtener todos los registros que tengan un valor que coincida con una lista de valores.  (0.5 puntos)
def op9(coleccion):
    print("\n[9] Alumnos llamados Paco o Carla:")
    imprimir_resultados(coleccion.find({ "nombre": {"$in": ["Paco", "Carla"]} }))

#10 - Obtener todos los registros que tengan un atributo numérico y que su valor sea superior al especificado en el filtro.  (0.5 puntos)
def op10(coleccion):
    print("\n[10] Alumnos mayores de 14 años:")
    imprimir_resultados(coleccion.find({ "edad": {"$gt": 14} }))

#11- Obtener todos los registros que cumpla una condición u otra (0.5 puntos)
def op11(coleccion):
    print("\n[11] Alumnos con el campo de contacto marcado o menores de 14 años:")
    imprimir_resultados(coleccion.find({ "$or": [{ "contacto": {"$exists": False} }, { "edad": {"$lt": 14} }]}))

#12 - Obtener todos los registros que no cumplan una condición en concreto (0.5 puntos)
def op12(coleccion):
    print("\n[12] Alumnos que NO se apellidan 'Gmail':")
    imprimir_resultados(coleccion.find({ "apellido": {"$ne": "Gmail"} }))

#13 - Eliminar un registro de una Colección  (0.5 puntos)
def op13(coleccion):
    filtro = { "nombre": "Paco", "apellido": "Hotmail" }
    inicio = coleccion.count_documents({})
    doc_a_eliminar = coleccion.find_one(filtro)
    if doc_a_eliminar:
        coleccion.delete_one(filtro)
        fin = coleccion.count_documents({})
        print(f"\n[13] Registros al inicio ({inicio}) || Registros al final ({fin}) || Registro eliminado:")
        imprimir_resultados([doc_a_eliminar])
    else:
        print("\n[13] No se encontró el registro para eliminar.")

#14 - Eliminar varios registros de una Colección  (0.5 puntos)
def op14(coleccion):
    filtro = { "nombre": {"$regex": "^M"} }
    inicio = coleccion.count_documents({})
    docs_a_eliminar = list(coleccion.find(filtro))
    if docs_a_eliminar:
        res = coleccion.delete_many(filtro)
        fin = coleccion.count_documents({})
        print(f"\n[14] Registros al inicio ({inicio}) || Registros al final ({fin}) || Registros eliminados ({res.deleted_count}):")
        imprimir_resultados(docs_a_eliminar)
    else:
        print("\n[14] No se encontraron registros para eliminar.")

#15 - Realiza una búsqueda y ordenala de forma ascedente.   (0.5 puntos)
def op15(coleccion):
    alumnos = coleccion.find().sort("nombre")
    print("\n[15] Alumnos ordenados por nombre ASCENDENTE:")
    imprimir_resultados(alumnos)

#16 - Realiza una búsqueda y ordenala de forma descendente.   (0.5 puntos)
def op16(coleccion):
    alumnos = coleccion.find().sort("nombre", -1)
    print("\n[16] Alumnos ordenados por nombre DESCENDENTE:")
    imprimir_resultados(alumnos)

#17 - Realiza una búsqueda que este limitada por 10 registros.   (0.5 puntos)
def op17(coleccion):
    alumnos = coleccion.find().limit(10)
    print("\n[17] Búsqueda limitada a 10 registros:")
    imprimir_resultados(alumnos)

#18 - Realizar una operación que filtre por una expresión regular. (0.5 puntos)
def op18(coleccion):
    alumnos = coleccion.find({ "nombre": {"$regex": "^J"} })
    print("\n[18] Alumnos cuyo nombre comienza por 'J' (Regex):")
    imprimir_resultados(alumnos)

#19 - Realizar una operación que filtre con una operación de tipo Array (0.5 puntos)
def op19(coleccion):
    alumnos = coleccion.find({ "nombre": {"$in": ["Jorge", "Carla"]} })
    print("\n[19] Alumnos llamados Jorge y Carla (Operador Array $in):")
    imprimir_resultados(alumnos)

#20 - Realizar una operación que filtre con una operación de tipo Evaluation, que no sea regex. (0.5 puntos)
def op20(coleccion):
    alumnos = coleccion.find({ "edad": {"$mod": [2, 0]} })
    print("\n[20] Alumnos cuya edad es par (Operador Evaluation $mod):")
    imprimir_resultados(alumnos)