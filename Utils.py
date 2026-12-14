def imprimir_resultados(cursor_o_lista):
    """Función auxiliar para mostrar los documentos de forma legible."""
    resultados = list(cursor_o_lista)
    if not resultados:
        print(" -> No se encontraron registros.")
    for doc in resultados:
        print(doc)
        print("-" * 40)