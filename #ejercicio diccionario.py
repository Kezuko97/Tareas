#ejercicio diccionario
emoji_diccionario = {"feliz": "😊", "triste": "😢", "enojado": "😠", "sorprendido": "😲", "amo": "😍", "risa": "😆", \
                     "guiño": "😉", "beso": "😘", "llorar": "😭", "confundido": "😕", "sonrisa": "🙂", "aplauso": "👏",\
                        "reir": "😂", "corazón": "❤️", "fuego": "🔥", "pensando": "🤔", "maravillado": "🤩"}

frase = input("Escribe una frase: ")
frase = frase.lower()
palabras = frase.split()
respuesta = ""
for palabra in palabras:
    if palabra in emoji_diccionario:
        respuesta = respuesta + emoji_diccionario[palabra] + " "
    else:
        respuesta = respuesta + palabra + " "
print(respuesta)