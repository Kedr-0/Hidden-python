from process import process

def encrypter(_password, data):

    diccionario = {}
    contador, key = 0, 0
    abc_dicc = []
    
    formateado, abc = process(_password)

    for formateado in formateado:
        contador += 1
        if contador <= len(abc):
            diccionario[abc[key]] = formateado
            key += 1

    
    for clave, valor in diccionario.items():
        abc_dicc.append(f"{clave}:{valor}")


    return "".join(str(diccionario[char]) for char in data if char in diccionario), abc_dicc
