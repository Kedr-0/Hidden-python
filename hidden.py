from encrypter import encrypter
from decrypter import decrypter


valor, abc = encrypter("password", "test")
print("-"*10)
print(valor)
print("-"*10)
print(abc)
print("-"*10)
print(decrypter("password", "129329634129"))