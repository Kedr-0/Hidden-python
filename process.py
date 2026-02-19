import hashlib
import string

def no_dup(lista):
    for i in range(len(lista)):
        # Mientras el número se repita en el resto de la lista
        while lista[i] in lista[:i] + lista[i+1:]:
            lista[i] += 1

            if lista[i] > 999:
                lista[i] = 100

    return lista

def process(_password):

    long = 410

    no_formateado = []

    abc = string.ascii_letters + string.digits + string.punctuation + "áéíóúüñ" + "\n\r "

    _password = _password.encode('utf-8')
    _password = hashlib.shake_256(_password)
    _password = _password.hexdigest(long)

    filtrar_numeros = "".join(filter(lambda x: x.isdigit() and x != '0', _password))

    for i in range(0, len(filtrar_numeros), 3):

        trio = filtrar_numeros[i:i+3]
        valor_texto = trio.ljust(3, '0')
        no_formateado.append(int(valor_texto))

    return no_dup(no_formateado) , abc