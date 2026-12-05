import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

ALM, AC, TC, SIC = "Aptitud Lógico Matemática", "Aptitud Comunicativa", "Tecnologías Computacionales", "Sicotécnico"

EXAM = dict(id="especial-2022-I", titulo="Examen Especial 2022-I (Canal A-B)", tipo="Especial",
            fecha="Sábado 13 de noviembre", canal="A-B", fuente="Canal_B.pdf, págs. 37-40", orden=7)

CROPS = {
    "q01": (38, "L", (50, 138, 562, 302)),
    "q03": (38, "L", (165, 615, 375, 815)),
    "q10": (38, "R", (190, 958, 522, 1212)),
    "q11": (38, "R", (100, 1348, 522, 1602)),
    "q12": (39, "L", (100, 250, 580, 335)),
    "q14": (39, "L", (160, 870, 410, 1105)),
    "q24": (40, "L", (50, 818, 602, 1072)),
    "q25": (40, "L", (190, 1138, 422, 1372)),
    "q26": (40, "R", (30, 188, 642, 622)),
    "q27": (40, "R", (20, 738, 642, 905)),
    "q28": (40, "R", (180, 1088, 522, 1372)),
}

P = [
q(1, ALM, "¿Cuántos triángulos se contarán en la figura 50?", ops("351", "121", "301", "251", "151"), "e",
  r"""Se cuentan los triángulos de las primeras figuras: 4, 7, 10, … (aumentan de 3 en 3):
$$T_n=3n+1\Rightarrow T_{50}=3(50)+1=151$$""", "q01"),
q(2, ALM, "En un examen de 50 preguntas, un estudiante gana 2 puntos por respuesta correcta pero pierde un punto por cada equivocación. ¿Cuántas preguntas respondió correctamente, si obtuvo 64 puntos y contestó todas las preguntas?",
  ops("36", "32", "24", "38", "42"), "d",
  r"""Con $c$ correctas: $2c-(50-c)=64\Rightarrow3c=114\Rightarrow c=38$."""),
q(3, ALM, "Si el lado del cuadrado es 12 m, halle el área de la región sombreada.", ops("36 m²", "72 m²", "144 m²", "108 m²", "120 m²"), "b",
  r"""Los trazos parten de vértices y puntos medios; cada región sombreada tiene una compañera sin sombrear de igual área (misma base y altura). Entonces la región sombreada es la **mitad** del cuadrado:
$$\frac{12^2}{2}=72\text{ m}^2$$""", "q03"),
q(4, AC, "Identifique el antónimo de IMPUNIDAD.", ops("interdicción", "sanción", "penitencia", "reproche", "afrenta"), "b",
  "Impunidad = falta de castigo. Su antónimo es **sanción** (castigo)."),
q(5, AC, "Analogía. SIDA : SANGRE ::", ops("cáncer : cigarrillo", "cólera : cebiche", "sordera : mudo", "rabia : saliva", "resfrío : virus"), "d",
  "Relación **enfermedad : medio de contagio**. El SIDA se transmite por la sangre y la **rabia por la saliva**."),
q(6, AC, "En el siguiente texto poético de Garcilaso de la Vega, ¿qué sentido tiene la palabra «nieve»? «Coged de vuestra alegre primavera / el dulce fruto antes que el tiempo / airado cubra de nieve la hermosa cumbre».",
  ops("senectud", "decadencia", "juventud", "hielo", "frialdad"), "a",
  "La «primavera» es la juventud y la «nieve» sobre la cumbre (la cabeza) son las canas: la **vejez (senectud)**."),
q(7, TC, "Es una aplicación que nos permite interactuar utilizando videoconferencia", ops("Word", "Excel", "Google Drive", "Zoom", "Power Point"), "d",
  "**Zoom** es una plataforma de videoconferencias."),
q(8, "Aritmética", r"Si: $\overline{(a-2)\,b\,(c-2)\,(b+1)\,(a+2)\,(6-a)}$ es un numeral capicúa. Calcule: $a+b+c$.",
  ops("17", "18", "19", "20", "21"), "c",
  r"""En un capicúa, las cifras equidistantes son iguales:
- $a-2=6-a\Rightarrow a=4$
- $b=a+2=6$
- $c-2=b+1=7\Rightarrow c=9$
$$a+b+c=19$$"""),
q(9, "Álgebra", r"Determinar: $(a+b+c)$, sabiendo que el polinomio $P(x)=3x^2+ax-5+bx^2-11x+c$ es idénticamente nulo.",
  ops("12", "13", "14", "15", "16"), "b",
  r"""$P(x)=(3+b)x^2+(a-11)x+(c-5)\equiv0$:
$b=-3$, $a=11$, $c=5$ → $a+b+c=13$."""),
q(10, "Geometría", "Calcule el valor de «x».", ops("14", "15", "16", "17", "18"), "a",
  r"""Teorema de las cuerdas: $(7a)(10)=(5a)(x)\Rightarrow x=14$.""", "q10"),
q(11, "Trigonometría", "De la figura determine la longitud de «x».", ops("7", "8", "9", "10", "11"), "c",
  r"""El ángulo de abajo a la derecha es $\theta$ (complemento de $90^\circ-\theta$).
En el triángulo pequeño: $\sin\theta=\frac23$. En el grande: $\sin\theta=\frac6x$.
$$\frac6x=\frac23\Rightarrow x=9$$""", "q11"),
q(12, "Estadística y Probabilidades", "La tabla muestra el resultado de una encuesta de tallas de zapatos que utilizan los estudiantes de una institución educativa: talla 32→2, 33→1, 34→5, 35→10, 36→7, 37→6, 38→2, 39→3. ¿A cuántos estudiantes se les encuestó y cuál es la talla más usada?",
  ops("36 - 34", "35 - 35", "36 - 36", "35 - 36", "36 - 35"), "e",
  r"""Total: $2+1+5+10+7+6+2+3=36$. La moda (frecuencia 10) es la talla **35**."""),
q(13, "Lenguaje", "¿En qué oración se ha utilizado correctamente la tilde especial?",
  ops("Estudió, más no aprobó el examen.", "El obrero gana entre 20 ó 30 soles diarios.", "María solicita un té con naranja.", "Gracias a éste conseguimos todo.", "Mi amigo, él de traje azul, es militar."), "c",
  "**Té** (infusión) lleva tilde diacrítica. a: «mas» (pero) va sin tilde; b: «o» entre cifras ya no se tilda; d: «este» no se tilda; e: «el de traje azul» es artículo, sin tilde."),
q(14, "Física", "La gráfica x–t mostrada indica el movimiento de un móvil, halle el valor de su velocidad.", ops("6 km/h", "5 km/h", "4 km/h", "3 km/h", "2 km/h"), "e",
  r"""Pendiente de la gráfica posición-tiempo:
$$v=\frac{18-2}{8-0}=2\text{ km/h}$$""", "q14"),
q(15, "Química", "¿Cuál de las siguientes soluciones puede ser separada sus componentes mediante destilación simple?",
  ops("petróleo", "ácido muriático", "aire", "latón", "alcohol y agua"), "e",
  "Alcohol y agua son líquidos miscibles con puntos de ebullición distintos (78 °C y 100 °C): se separan por **destilación**. El petróleo requiere destilación fraccionada; el aire, licuación."),
q(16, "Biología", "Base nitrogenada pirimidina presente en el ácido ribonucleico (ARN).", ops("adenina", "uracilo", "prolina", "guanina", "serina"), "b",
  "Pirimidinas: C, T, U. El **uracilo** es exclusivo del ARN. (A y G son purinas; prolina y serina son aminoácidos.)"),
q(17, "Ecología", "El papel o rol que desempeña una población en el ecosistema se denomina:", ops("habitat", "nicho ecológico", "biotipo", "ecotipo", "holotipo"), "b",
  "El **nicho ecológico** es la función o «profesión»; el hábitat es la «dirección»."),
q(18, "Cívica", "Una de las funciones del Congreso de la República es ________.",
  ops("fiscalizar y elaborar leyes", "recaudar los tributos", "administrar justicia", "elaborar el presupuesto de la república", "ejecutar obras públicas"), "a",
  "El Congreso **legisla y fiscaliza**. El presupuesto lo elabora el Ejecutivo (el Congreso lo aprueba)."),
q(19, "Sicología", "La habilidad socioemocional, que consiste en comunicarnos de forma clara y respetuosa, es la(el) ________.",
  ops("asertividad", "autoestima", "empatía", "autoconcepto", "escucha activa"), "a", "La **asertividad** es expresar ideas y sentimientos con claridad y respeto."),
q(20, "Filosofía", "La doctrina filosófica que problematiza el origen y evolución del hombre, es la ________.",
  ops("axiología", "antropología filosófica", "epistemología", "ontología", "gnoseología"), "b", "El problema del **hombre** es propio de la **antropología filosófica**."),
q(21, "Geografía", "La premisa «produce y consume los recursos sin afectar a las futuras generaciones», hace alusión al concepto de ________.",
  ops("consumismo", "desarrollo sostenible", "productividad", "producción", "economía"), "b", "Es la definición del **desarrollo sostenible** (Informe Brundtland, 1987)."),
q(22, "Economía", "El precio del dólar sube porque ________.",
  ops("hay abundancia de dólares en el mercado", "no hay dólares en el mercado", "hay algunos dólares en el mercado", "hay un exceso de dólares en el mercado", "hay escasez de dólares en el mercado"), "e",
  "Si la oferta de dólares baja respecto a su demanda (**escasez**), su precio sube."),
q(23, "Historia", "El plan Inca orientó las reformas que desarrolló el gobierno de ________.",
  ops("Víctor Raúl Haya de la Torre", "Fernando Belaunde Terry", "Juan Velasco Alvarado", "Francisco Morales Bermúdez", "Alan García Pérez"), "c",
  "El **Plan Inca** fue el programa del Gobierno Revolucionario de **Juan Velasco Alvarado** (1968-1975)."),
q(24, SIC, "¿Cuál de las alternativas corresponde al desarrollo del siguiente sólido?", FIG, "d",
  r"""Al armar el desarrollo con el 6 al frente: izquierda 2, derecha 1, atrás 3, arriba 5 y abajo 4.
Pares opuestos: 2–1, 6–3 y 5–4. Con **5 arriba y 6 al frente, a la derecha va el 1** → alternativa **d**.
*(b muestra el 2 a la derecha, que corresponde a la imagen en espejo. Clave por verificar en el original.)*""", "q24"),
q(25, SIC, "¿Cuántas caras tiene el siguiente sólido?", ops("12", "13", "14", "15", "16"), "c",
  r"""Se cuentan por grupos: laterales izquierda y derecha (2), base (1), parte posterior (1), asiento: superior y frontal (2), cara interior del respaldo (1), parte superior del respaldo con la muesca (3), escalones del brazo (3), cara interior del brazo (1).
Total: **14**. *(Conteo por verificar con la figura original.)*""", "q25"),
q(26, SIC, "¿Qué figura sigue?", FIG, "c",
  r"""Cada símbolo gira por los brazos de la cruz:
- ○ y △ giran en sentido **antihorario** (○: arriba → izq. → abajo → **der.**; △: abajo → der. → arriba → **izq.**).
- × y □ giran en sentido **horario** (×: izq. → arriba → der. → **abajo**; □: der. → abajo → izq. → **arriba**).
Resultado: □ arriba, △ izquierda, ○ derecha, × abajo → **c**.""", "q26"),
q(27, SIC, "¿Cuál es la escalera más segura cuando se sube, si las escaleras se observan de costado y tienen la misma longitud?",
  ops("Escalera 1 y 3", "Escalera 2 y 3", "Escalera 1", "Escalera 2", "Escalera 3"), "d",
  r"""La inclinación segura es de unos $75^\circ$ (regla 1:4: la base se separa de la pared ¼ de la altura). Una escalera muy tendida (3) resbala en la base, y la 1 queda poco inclinada. La **escalera 2** es la más cercana al ángulo seguro. *(Clave por verificar.)*""", "q27"),
q(28, SIC, "En la figura, se tiene una sucesión de cubos iguales. ¿Cuántas caras del cubo 25 están en contacto con las demás?",
  ops("1", "2", "3", "4", "5"), "d",
  "Según el orden de numeración, el cubo 25 está oculto en el interior y toca a 4 cubos vecinos (arriba, abajo y dos laterales). *(Clave según la prueba; por verificar.)*", "q28"),
]
EXAM["preguntas"] = P
