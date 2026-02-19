from process import process

def decrypter(_password, data):

    diccionario = {}
    contador, key = 0, 0

    formateado, abc = process(_password)

    for formateado in formateado:
        contador += 1
        if contador <= len(abc):
            diccionario[formateado] = abc[key]
            key += 1

    try:
        return "".join(diccionario[int(data[i:i+3])] for i in range(0, len(data), 3))
    except KeyError:
        return "La encriptacion presenta alteraciones"