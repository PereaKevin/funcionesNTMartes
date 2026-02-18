#Funcion para crear una liste de diccionarios
def crear_Lista_de_diccionarios(id,documento,nombre,esBecado,cantidadEstdiantes):
    estudiantes=[]
    for i in range(cantidadEstdiantes):
        estudiante=[]
        estudiante["id"]=input("id: ")
        estudiante["documento"]=input("documento: ")
        estudiante["esBecado"]=input("esBecado: ")
        estudiante["nombre"]=input("nombre: ")
        estudiante.append(estudiante)
    return estudiantes