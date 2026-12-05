import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

ALM, AC, TC, SIC = "Aptitud Lógico Matemática", "Aptitud Comunicativa", "Tecnologías Computacionales", "Sicotécnico"

EXAM = dict(id="especial-2021-II", titulo="Examen Especial 2021-II (Canal A y B)", tipo="Especial",
            fecha="Viernes 9 de abril", canal="A-B", fuente="Canal_B.pdf, págs. 41-45", orden=8)

CROPS = {
    "q02": (42, "L", (60, 518, 422, 722)),
    "q10": (42, "R", (100, 998, 482, 1182)),
    "q11": (42, "R", (100, 1368, 452, 1562)),
    "q12": (43, "L", (120, 298, 522, 527)),
    "q14": (43, "L", (60, 1048, 562, 1182)),
    "q21": (44, "L", (60, 603, 562, 727)),
    "q24": (44, "R", (40, 278, 622, 382)),
    "q25": (44, "R", (60, 608, 502, 1082)),
    "q26": (44, "R", (70, 1218, 602, 1562)),
    "q27": (45, "L", (330, 383, 880, 562)),
}

P = [
q(1, ALM, "Briana al ser interrogada por su edad responde: La suma de mi edad actual y de la edad que tendré dentro de cuatro años es igual al triple de mi edad hace cuatro años. ¿Qué edad tiene Briana?",
  ops("17 años", "12 años", "13 años", "15 años", "16 años"), "e",
  r"""$x+(x+4)=3(x-4)\Rightarrow2x+4=3x-12\Rightarrow x=16$ años."""),
q(2, ALM, "¿Qué porcentaje del área total representa el área de la región sombreada? (todos los cuadraditos son iguales)",
  ops("20%", "30%", "40%", "50%", "60%"), "c",
  r"""La figura es una escalera de $5+4+3+2+1=15$ cuadraditos, de los cuales 6 están sombreados:
$$\frac{6}{15}\times100\%=40\%$$""", "q02"),
q(3, ALM, r"Si: $\overline{papap}\times6=212118$. Halle: $p+a+p+a$.", ops("8", "24", "18", "16", "22"), "d",
  r"""$\overline{papap}=\frac{212118}{6}=35353\Rightarrow p=3,\;a=5$.
$$p+a+p+a=2(3+5)=16$$"""),
q(4, AC, "Señale el sinónimo de VELOZ.", ops("rápido", "hábil", "liviano", "inusual", "inteligente"), "a", "Veloz = **rápido**."),
q(5, AC, "Identifique el término que incluye a los demás.", ops("tenis", "deporte", "vóley", "natación", "básquet"), "b",
  "**Deporte** es el hiperónimo; los demás son tipos de deporte (hipónimos)."),
q(6, AC, "Identifique el sustantivo colectivo.", ops("manzana", "eucalipto", "librero", "ciprés", "bosque"), "e",
  "**Bosque** = conjunto de árboles: es un sustantivo colectivo."),
q(7, TC, "Es un programa pensado para poder reproducirse por sí mismo, su funcionamiento es similar a cualquier enfermedad contagiosa, nos referimos a los(as) ________.",
  ops("bases de datos", "virus informáticos", "procesadores de datos", "sistemas operativos", "programas de aplicación"), "b",
  "Los **virus informáticos** se replican e «infectan» otros archivos, como una enfermedad."),
q(8, "Aritmética", "Por pandemia COVID-19 se sabe que el transporte vehicular de Yauli a Huancavelica se da de la siguiente forma: en las mañanas circulan 22 autos, en las tardes 18, en las noches 10, en las mañanas y las tardes 8, en las tardes y las noches 4, en las mañanas y las noches 5, además 3 autos trabajan todo el día. ¿Determine cuántos autos son en total?",
  ops("42", "30", "36", "50", "26"), "c",
  r"""Principio de inclusión–exclusión con tres conjuntos:
$$n(M\cup T\cup N)=22+18+10-8-4-5+3=36$$"""),
q(9, "Álgebra", r"Si $2^{8^{n-20}}=4^{4^{n+10}}$, halle el valor de «n + 1».", ops("82", "81", "80", "84", "85"), "a",
  r"""$4^{4^{n+10}}=2^{2\cdot4^{n+10}}\Rightarrow 8^{n-20}=2\cdot4^{n+10}$
$$2^{3n-60}=2^{2n+21}\Rightarrow n=81\Rightarrow n+1=82$$"""),
q(10, "Geometría", "En el trapecio ABCD, se sabe que las longitudes de las bases BC = 30 cm y AD = 54 cm, «P» es un punto en AD, si al unir «P» con «C» da como resultado dos áreas iguales, ¿halle la distancia de PA?",
  ops("10 cm", "12 cm", "24 cm", "18 cm", "21 cm"), "b",
  r"""Área del trapecio $=\frac{(30+54)h}{2}=42h$. El triángulo PCD debe tener la mitad:
$$\frac{PD\cdot h}{2}=21h\Rightarrow PD=42\Rightarrow PA=54-42=12\text{ cm}$$""", "q10"),
q(11, "Trigonometría", r"En el gráfico mostrado, halle el valor de $\sec\theta\cdot\csc\theta$, si $(a+b)^2=5ab$.", ops("1/2", "1/3", "6", "3", "1"), "d",
  r"""Catetos $a$ (opuesto) y $b$ (adyacente), hipotenusa $c$:
$(a+b)^2=5ab\Rightarrow a^2+b^2=3ab\Rightarrow c^2=3ab$.
$$\sec\theta\csc\theta=\frac cb\cdot\frac ca=\frac{c^2}{ab}=3$$""", "q11"),
q(12, "Estadística y Probabilidades", "El cuadro de distribución de frecuencia muestra las calificaciones de 6 estudiantes. ¿Halle el valor de a + b?",
  ops("50", "36", "47", "58", "69"), "e",
  r"""$a=21-11=10$; $b=49+10=59$. Entonces $a+b=69$.""", "q12"),
q(13, "Lenguaje", "Señale la palabra que tiene prefijo.", ops("lapicero", "césped", "destetar", "librero", "comentario"), "c",
  "**Des-tetar**: «des-» es un prefijo. Lapicero y librero llevan sufijos."),
q(14, "Física", "Un vagón de 6 m de longitud se desplaza en MRU con una rapidez de 72 km/h, atraviesa un túnel en 2 s, ¿qué longitud mide el túnel?",
  ops("36 m", "24 m", "20 m", "32 m", "34 m"), "e",
  r"""$72$ km/h $=20$ m/s. Para atravesarlo recorre túnel + vagón:
$$20\cdot2=L+6\Rightarrow L=34\text{ m}$$""", "q14"),
q(15, "Química", "Luis desea preparar panqueques, para lo cual necesita como insumos: harina, agua, azúcar (sacarosa), aceite, bicarbonato de sodio, canela, clavo de olor. Determine la cantidad de sustancias que Luis necesita.",
  ops("1", "2", "3", "4", "5"), "c",
  "Sustancias puras (composición fija): **agua, sacarosa y bicarbonato de sodio** = 3. La harina, el aceite, la canela y el clavo son mezclas."),
q(16, "Biología", "Las proteínas son responsables de la mayoría de propiedades y funciones de la membrana celular. Relacione: I. Fosfolípidos, II. Glucolípidos, III. Esteroides — A. Disminuye la fluidez en la membrana. B. Determina la hidrofilia superficial e hidrofobia central de la membrana. C. Son moléculas anfipáticas que conforman la bicapa lipídica.",
  ops("I A", "II B", "III C", "III A", "II C"), "d",
  "Los **esteroides** (colesterol) estabilizan la membrana y **disminuyen su fluidez**: III-A. (Los fosfolípidos son las moléculas anfipáticas de la bicapa: I-C.)"),
q(17, "Ecología", "Laura presenta un informe sobre la pirámide trófica. Marque la relación que no corresponde a los niveles y su ejemplo propuesto en el trabajo realizado por Laura.",
  ops("carnívoro: lagartija", "carroñeros: culebras", "productores: fitoplancton", "omnívoros: oso de anteojos", "herbívoros: orugas"), "b",
  "Las **culebras** son depredadoras (carnívoras), no carroñeras. Carroñeros son, por ejemplo, el gallinazo o el cóndor."),
q(18, "Cívica", "El nacimiento del hijo de mi amigo César, quien no se casó con mi prima Hilda, deberá ser inscrita en ________.",
  ops("el hospital", "la RENIEC", "la municipalidad", "el ESSALUD", "el JNE"), "b",
  "Los nacimientos se inscriben en el **RENIEC** (registro civil), sin importar el estado civil de los padres."),
q(19, "Sicología", "Alfredo al degustar un pollo a la brasa está integrando información visual, gustativa y olfativa. ¿Qué función de la percepción se está manifestando?",
  ops("integración", "interpretación", "discriminación", "introducción", "socialización"), "a",
  "Unir datos de varios sentidos en una sola experiencia es la **integración** perceptual."),
q(20, "Filosofía", "Cuando las personas emiten un juicio negativo o positivo sobre la conducta moral de un candidato político, están utilizando principios de la ________.",
  ops("axiología", "epistemología", "ética filosófica", "noseología", "antropología filosófica"), "c", "Juzgar la **conducta moral** corresponde a la **ética**."),
q(21, "Geografía", "Las siguientes viñetas (dilatación, contracción, exfoliación) nos muestran la ________.",
  ops("erosión", "meteorización", "tectonismo", "orogénesis", "epirogénesis"), "b",
  "La dilatación y contracción por cambios de temperatura fracturan la roca en su sitio (exfoliación): **meteorización física**. La erosión implica transporte.", "q21"),
q(22, "Economía", "Es una consecuencia económica de la pandemia de la COVID-19.",
  ops("desempleo masivo", "mejora de los ingresos de los consumidores", "exceso de demanda y oferta", "crecimiento del producto bruto interno", "disminución de la deuda externa"), "a",
  "Por la cuarentena y la paralización de actividades hubo **desempleo masivo**."),
q(23, "Historia", "Los grupos políticos del APRA (Alianza Popular Revolucionaria Americana) y el Partido Socialista se originan criticando la situación de la sociedad semicolonial, en el gobierno ________.",
  ops("civilista de Nicolás de Piérola", "militar de Velasco Alvarado", "acciopopulista de Fernando Belaunde Terry", "aprista de Alan García Pérez", "de la «Patria Nueva» de Augusto B. Leguía"), "e",
  "El APRA (1924) y el Partido Socialista de Mariátegui (1928) nacieron durante el **Oncenio de Leguía** (Patria Nueva, 1919-1930)."),
q(24, SIC, "¿Qué arco soportaría más peso?", ops("A y C", "C", "A", "B", "B y C"), "c",
  "El **arco de medio punto (A)** reparte la carga por toda su curva hacia la base: es el que más soporta. El dintel recto (C) trabaja a flexión y es el más débil. *(Clave por verificar.)*", "q24"),
q(25, SIC, "¿Cuál(es) de las alternativas contiene la vista incorrecta?", ops("(vista a)", "(vista b)", "(vista c)", "(vista d)", "a y b"), "e",
  "Al comparar con el sólido, las vistas **a** y **b** no corresponden (no muestran correctamente la ranura y el plano inclinado). *(Clave según la prueba; por verificar.)*", "q25"),
q(26, SIC, "Indique la figura que continúa.", FIG, "a",
  r"""- El cuadrado **sombreado** sube una casilla por la columna izquierda (fila 1 → 4 → 3 → 2) y vuelve a la **fila 1**.
- El cuadrado **blanco**, en la columna derecha, se desplaza −1, +2, −3, +4 filas (de forma cíclica) y queda en la **fila 1**.
Ambos quedan en la fila superior → **a**.""", "q26"),
q(27, SIC, "Indique el número de caras del siguiente sólido.", ops("10", "11", "12", "13", "14"), "a",
  r"""Es un prisma cuya base tiene forma de «U» (un polígono de 8 lados):
$$\text{caras}=8\text{ laterales}+2\text{ bases}=10$$""", "q27"),
q(28, SIC, "¿Qué número continúa? 4; 4; 8; 24; 96; …", ops("440", "480", "450", "430", "420"), "b",
  r"""Se multiplica sucesivamente por $\times1,\times2,\times3,\times4,\times5$:
$$96\times5=480$$"""),
]
EXAM["preguntas"] = P
