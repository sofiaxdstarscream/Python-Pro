meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "XD": "Una respuesta común a algo gracioso",
            }
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Esa palabra no existe :(")
