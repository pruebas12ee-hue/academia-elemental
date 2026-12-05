LIKERT = {"a": "totalmente de acuerdo", "b": "de acuerdo", "c": "ni de acuerdo, ni desacuerdo",
          "d": "en desacuerdo", "e": "totalmente en desacuerdo"}
FREC = {"a": "siempre", "b": "casi siempre", "c": "a veces", "d": "casi nunca", "e": "nunca"}
ENC_SOL = "Pregunta de opinión (vocacional / valores): no tiene respuesta correcta y no suma puntaje."


def enc(n, curso, texto, ops=None):
    return dict(n=n, curso=curso, enunciado=texto, opciones=ops or LIKERT, clave=None,
                solucion=ENC_SOL, puntua=False)


def q(n, curso, enunciado, opciones, clave, solucion, imagen=None):
    d = dict(n=n, curso=curso, enunciado=enunciado, opciones=opciones, clave=clave, solucion=solucion, puntua=True)
    if imagen:
        d["imagen"] = imagen
    return d


def ops(*xs):
    return dict(zip("abcde", xs))


FIG = ops("Figura a", "Figura b", "Figura c", "Figura d", "Figura e")
