import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

ALM, AC, TC, SIC = "Aptitud Lógico Matemática", "Aptitud Comunicativa", "Tecnologías Computacionales", "Sicotécnico"

EXAM = dict(id="ordinario-2024-I", titulo="Examen Ordinario 2024-I", tipo="Ordinario",
            fecha="Domingo 27 de agosto", canal="B", fuente="Canal_B.pdf, págs. 13-18", orden=3)

CROPS = {
    "q02": (14, "L", (265, 610, 435, 765)),
    "q04": (14, "L", (100, 1145, 600, 1240)),
    "q05": (14, "L", (140, 1365, 545, 1565)),
    "q17": (15, "L", (75, 1112, 565, 1258)),
    "q18": (15, "L", (165, 1360, 465, 1508)),
    "q19": (15, "R", (60, 270, 560, 410)),
    "q22": (15, "R", (165, 960, 465, 1128)),
    "q25": (16, "L", (200, 405, 485, 532)),
    "q33": (16, "R", (245, 1088, 485, 1262)),
    "q44": (17, "R", (150, 792, 505, 1042)),
    "q45": (17, "R", (150, 1205, 565, 1442)),
    "q47": (18, "L", (150, 462, 455, 722)),
    "q50": (18, "L", (115, 1258, 575, 1505)),
}

P = [
q(1, ALM, r"Si: ◇1 $=1+2\times3$; ◇2 $=2\times3+4$; ◇3 $=3+4\times5$; ◇4 $=4\times5+6$; … Halle: ◇15 + ◇20.",
  ops("969", "692", "729", "927", "1032"), "c",
  r"""Si $n$ es impar: $n+(n+1)(n+2)$. Si $n$ es par: $n(n+1)+(n+2)$.
◇15 $=15+16\cdot17=287$; ◇20 $=20\cdot21+22=442$.
$$287+442=729$$"""),
q(2, ALM, "A partir del siguiente esquema de raíz cuadrada, halle el valor del radicando.", ops("250", "350", "450", "240", "145"), "d",
  r"""La raíz es $\overline{a5}$ y el residuo final es 15. En el segundo paso se resta $(2a\cdot10+5)\cdot5=100a+25$:
$$\overline{14*}-(100a+25)=15\Rightarrow \overline{14*}=100a+40\Rightarrow a=1,\;\overline{14*}=140$$
Primer paso: $d_1-1^2=1\Rightarrow d_1=2$. Radicando $=240$. Comprobación: $\sqrt{240}=15$, residuo $240-225=15$ ✓.""", "q02"),
q(3, ALM, "Cuando Juan nació, yo tenía la edad que Mario tiene, que a su vez es la edad que Juan tenía cuando Mario nació. Dentro de 8 años, yo tendré el doble de la edad que tenía cuando Mario nació, ¿cuántos años tiene Mario?",
  ops("4", "8", "6", "10", "12"), "b",
  r"""Edades actuales: yo $Y$, Juan $J$, Mario $M$.
- Cuando Mario nació, Juan tenía $M$: $J=2M$.
- Cuando Juan nació, yo tenía $M$: $Y=J+M=3M$.
- $Y+8=2(Y-M)\Rightarrow 3M+8=4M\Rightarrow M=8$."""),
q(4, ALM, "Usando las fichas de ajedrez como pesas: una de 1 kg, otra de 3 kg y una más de 9 kg, ¿cuántos objetos de pesos diferentes se pueden pesar como máximo, utilizando una balanza de dos platillos, si los objetos y pesas se pueden colocar en cualquier platillo?",
  ops("3", "6", "9", "13", "12"), "d",
  r"""Cada pesa puede ir en el platillo opuesto (+), en el mismo del objeto (−) o no usarse (0): sistema ternario balanceado.
Con 1, 3 y 9 se pesan todos los enteros de 1 a $1+3+9=13$ kg → **13** pesos distintos.""", "q04"),
q(5, ALM, r"En el rectángulo ABCD, $\overline{BC}=3u$ y $\overline{BF}=1u$, halle el área sombreada.",
  ops(r"12 u²", r"15 u²", r"14 u²", r"12,5 u²", r"13,5 u²"), "e",
  r"""En la figura $\angle DFC=90^\circ$. Sea $AF=x$; los triángulos rectángulos DAF y FBC son semejantes:
$$\frac{AF}{AD}=\frac{BC}{BF}\Rightarrow\frac{x}{3}=\frac31\Rightarrow x=9$$
Área sombreada (triángulo AFD) $=\frac{9\cdot3}{2}=13{,}5\,u^2$.""", "q05"),
q(6, ALM, r"Si: $15^2=225$; $35^2=1225$; $55^2=3025$, calcule: $9875^2$.",
  ops(r"$\overline{(988\times989)25}$", r"$\overline{(984\times985)25}$", r"$\overline{(987\times988)25}$", r"$\overline{(987\times985)75}$", r"$\overline{(875\times876)25}$"), "c",
  r"""$(\overline{n5})^2=\overline{n(n+1)\,25}$. Con $n=987$:
$$9875^2=\overline{(987\times988)25}$$"""),
q(7, AC, "¿Qué relación semántica existe entre las palabras subrayadas? – El dolor de mi *columna* es insoportable. – La *columna* de ese edificio debe reforzarse.",
  ops("sinonimia", "homonimia", "paronimia", "polisemia", "antonimia"), "d",
  "Es la misma palabra con significados relacionados (soporte del cuerpo / soporte del edificio): **polisemia**."),
q(8, AC, "Señale el par de antónimos gramaticales.", ops("padre - hijo", "varón - mujer", "frío - caliente", "mesa - silla", "normal - anormal"), "e",
  "El antónimo **gramatical** se forma con prefijo: a- + normal = **anormal**. (frío-caliente es antónimo léxico.)"),
q(9, AC, "CORROSIÓN : METAL ::", ops("erosión : roca", "agua : humedad", "distracción : fiesta", "desgaste : uso", "fatiga : trabajo"), "a",
  "Relación **proceso de deterioro : material que se desgasta**. La corrosión desgasta el metal y la **erosión desgasta la roca**."),
q(10, AC, "El motivo ________ faltó es incierto. ________ presenta su descargo, su ________ será trágico.",
  ops("porque – Sino - sino", "porque – Si no - sino", "por que – Sino – si no", "por que – Si no - sino", "por que – Si no – si no"), "d",
  "«El motivo **por que** (por el cual) faltó…»; «**Si no** (condicional) presenta su descargo, su **sino** (destino) será trágico»."),
q(11, AC, "Señala a qué tipo de referencia textual corresponde la palabra subrayada: «*Le* diré hoy mismo a Luisa todas estas cosas».",
  ops("catáfora", "anáfora", "elipsis", "diexis de persona", "sustitución léxica"), "a",
  "«Le» **anticipa** a un referente que aparece después (Luisa): es **catáfora**."),
q(12, AC, "Eliminación de oraciones: (I) Martín Chambi representa a uno de los más altos exponentes de la fotografía peruana. (II) Sus fotos son de una rara belleza y nos demuestran una vez más el arte mágico del lente. (III) Supo captar con mucha sensibilidad la riqueza de los paisajes y monumentos. (IV) Asimismo las vivencias del pueblo en sus diversas manifestaciones. (V) Chambi es natural de Coata, Puno.",
  ops("II", "IV", "III", "V", "I"), "d",
  "El tema es la **obra fotográfica** de Chambi. La oración V es un dato biográfico que no habla de su fotografía: se elimina."),
q(13, TC, "Es una sigla que se refiere a un curso masivo abierto en línea.", ops("MOOC", "Chamilo", "YouTube", "Classroom", "Moodle"), "a",
  "**MOOC** = *Massive Open Online Course* (curso en línea masivo y abierto)."),
q(14, TC, "El origen de las redes sociales en internet se remonta al año 1995, cuando Randy Conrads crea el sitio web classmates.com (social networking service) para mantener y asistir a sus antiguos compañeros de clases. Luego, dos años más tarde en 1997, cuando aparece sixdegrees.com (seis grados.com) se genera en realidad el primer sitio de redes sociales, tal y como lo conocemos hoy. No es una de las principales redes sociales que tiene mayor presencia en la web actual.",
  ops("Facebook", "WhatsApp", "Instagram", "Twitter", "Google"), "e",
  "**Google** es un buscador (motor de búsqueda), no una red social."),
q(15, SIC, r"¿Qué número continúa? $\frac{\sqrt2}{2};\frac23;\frac{\sqrt6}{5};\frac{2\sqrt2}{7};\dots$",
  ops(r"$\frac{\sqrt{13}}{11}$", r"$\frac{\sqrt{11}}{9}$", r"$\frac{\sqrt{10}}{11}$", r"$\frac{\sqrt{10}}{9}$", r"$\frac{\sqrt{11}}{11}$"), "c",
  r"""Se reescribe: $\frac{\sqrt2}{2},\frac{\sqrt4}{3},\frac{\sqrt6}{5},\frac{\sqrt8}{7},\dots$
Los numeradores son $\sqrt{\text{pares}}$ y los denominadores, números primos. El siguiente término es $\frac{\sqrt{10}}{11}$."""),
q(16, SIC, "Halle el valor de «x». 285 (49) 125 · 926 (4) 357 · 763 (x) 231",
  ops("25", "121", "64", "81", "100"), "e",
  r"""(suma de cifras de la izquierda − suma de cifras de la derecha)²:
$(15-8)^2=49$ ✓, $(17-15)^2=4$ ✓.
$$x=(16-6)^2=100$$"""),
q(17, SIC, "¿Qué número falta?", ops("16", "17", "15", "18", "20"), "b",
  r"""Centro = (suma de esquinas inferiores) − (suma de esquinas superiores):
$(13+8)-(6+5)=10$ ✓; $(12+6)-(4+3)=11$ ✓.
$$x=(25+11)-(16+3)=17$$""", "q17"),
q(18, SIC, "¿Cuántos triángulos hay en la siguiente figura?", ops("15", "12", "13", "14", "11"), "c",
  r"""Dentro del triángulo grande:
- Con los dos lados mayores y una horizontal o la base: 3.
- Con un lado mayor, una diagonal interior y una horizontal o la base: 4.
- Con las dos diagonales interiores (vértice abajo) y una horizontal: 2.
- Triángulo pequeño central (vértice arriba): 1.
- Con una diagonal, un trazo pequeño y la horizontal superior: 2.

Son 12, más el triángulo de la derecha (dentro del paralelogramo): **13**. *(Conteo por verificar con la figura original.)*""", "q18"),
q(19, SIC, "Un joven postulante al examen de admisión 2024-I se encuentra en la excasa rosada y quiere ir a rendir su examen que se realizará en la ciudad universitaria de Paturpampa, ¿de cuántas maneras podrá llegar a su destino según la figura dada (sin retroceder)?",
  ops("10", "13", "9", "15", "12"), "d",
  r"""- De la excasa al cruce hay **3** caminos.
- Del cruce a la salida del bloque: 1 camino por la parte inferior; por arriba, en cada uno de los 2 tramos superiores se elige la línea media o la superior: $2\times2=4$. En total **5**.
Por el principio de multiplicación: $3\times5=15$.""", "q19"),
q(20, SIC, "Margarita, Rosa, Azucena y Violeta son cuatro chicas que reciben de sus enamorados un ramo de flores cada una, y que de casualidad concuerdan con sus nombres, aunque ninguna recibió de acuerdo al suyo. Se sabe, que el ramo de rosas lo recibió Azucena; pero ni Rosa ni Violeta recibieron las azucenas, entonces Violeta recibió ________.",
  ops("rosas", "azucenas", "violetas", "margaritas", "claveles"), "d",
  r"""Azucena → rosas. Las azucenas no son para Rosa ni Violeta (ni para Azucena), así que van a **Margarita**.
Quedan violetas y margaritas para Rosa y Violeta. Violeta no puede recibir violetas → **margaritas**."""),
q(21, "Aritmética", r"Calcule el valor de «M»: $M=(0{,}5)^{-(0{,}25)^{(4^{-0{,}5}-1)}}$",
  ops("4", r"$\sqrt2$", r"$\frac12$", "2", r"$\frac1{\sqrt2}$"), "a",
  r"""$4^{-0{,}5}=\frac12\Rightarrow \frac12-1=-\frac12$.
$(0{,}25)^{-1/2}=\left(\frac14\right)^{-1/2}=2$.
$$M=(0{,}5)^{-2}=\left(\tfrac12\right)^{-2}=4$$"""),
q(22, "Aritmética", "Dado los conjuntos U, A, B y C, ¿cuál de las operaciones representa la región sombreada?",
  ops("[A − (B ∪ C)] − (B ∩ C)", "[(B ∪ C) − A] ∪ (B ∩ C)", "[(B ∪ C) − B] ∪ (A ∩ B)", "[A − (B ∪ C)] ∪ [(B ∩ C) − A]", "[A − (B ∩ C)] ∪ [A − (B ∪ C)]"), "d",
  "Están sombreadas dos zonas: la parte de A que no está en B ni en C, $A-(B\\cup C)$, y la parte común de B y C que no está en A, $(B\\cap C)-A$. Su unión es la alternativa **d**.", "q22"),
q(23, "Álgebra", r"Calcule el conjunto solución de la siguiente inecuación: $\dfrac{(x^2+x-2)(x^2+x+1)}{x+1}\ge0$",
  ops(r"$]-2,-1[\,\cup\,]1,+\infty[$", r"$]-2,1[\,\cup\,[2,+\infty[$", r"$[-2,-1[\,\cup\,[1,+\infty[$", r"$[-2,1[\,\cup\,[2,+\infty[$", r"$[-2,1]\cup[2;+\infty[$"), "c",
  r"""$x^2+x+1>0$ siempre (discriminante negativo), así que se puede simplificar:
$$\frac{(x+2)(x-1)}{x+1}\ge0,\quad x\ne-1$$
Puntos críticos $-2,-1,1$; signos: $(-)\,[-2]\,(+)\,(-1)\,(-)\,[1]\,(+)$.
$$C.S.=[-2,-1[\;\cup\;[1,+\infty[$$"""),
q(24, "Álgebra", r"Dados los polinomios $p(x)=x^2+x-3$, $q(x)=-x-2$ y $r(x)=x^3-x^2-x-1$, calcule la suma de los coeficientes del polinomio que resulta al multiplicar los tres polinomios $p(x)q(x)r(x)$.",
  ops("−5", "5", "−4", "−6", "0"), "d",
  r"""Suma de coeficientes $=P(1)$:
$$p(1)\,q(1)\,r(1)=(-1)(-3)(-2)=-6$$"""),
q(25, "Geometría", r"En la figura dada: $\overline{BC}\parallel\overline{AD}$; calcule «α» y «β» respectivamente. (Ángulos: A = 70°, B = β, C = 2α − 5°, D = α + 5°)",
  ops("90° y 60°", "100° y 60°", "110° y 60°", "120° y 60°", "130° y 60°"), "c",
  r"""En un trapecio, los ángulos de un mismo lado no paralelo suman $180^\circ$:
$\beta+70^\circ=180^\circ\Rightarrow\beta=110^\circ$; $(2\alpha-5^\circ)+(\alpha+5^\circ)=180^\circ\Rightarrow\alpha=60^\circ$.
Las alternativas escriben «110° y 60°» (β y α) → **c**.""", "q25"),
q(26, "Trigonometría", r"Calcule el valor de «M»: $M=\left[\dfrac{\tan225^\circ-\cot315^\circ}{\csc450^\circ+\cos720^\circ}\right]^{\sec442^\circ}$",
  ops("2", "0", "1/2", "1", "−2"), "d",
  r"""$\tan225^\circ=1$, $\cot315^\circ=-1$ → numerador $=2$.
$\csc450^\circ=\csc90^\circ=1$, $\cos720^\circ=1$ → denominador $=2$.
$$M=1^{\sec442^\circ}=1$$"""),
q(27, "Estadística y Probabilidades", "En relación al experimento aleatorio de lanzar un dado y observar el lado superior, se define los siguientes eventos: I. A: sale un número 6, A = {6}; II. B: se obtiene un número par, B = {2, 4, 6}; III. C: se obtiene un número mayor que 3, C = {4, 5, 6}; IV. D: se obtiene un número mayor que 7, D = ∅; V. E: se obtiene un número menor que 7, E = {1, 2, 3, 4, 5, 6}. Determine, cuáles son verdaderos (V) y falsos (F).",
  ops("FFFFF", "VVVVV", "VVFVV", "VVVFF", "VVVVF"), "b",
  "Todos los conjuntos están bien escritos: D es imposible (∅) y E es el evento seguro. **VVVVV**."),
q(28, "Lenguaje", "Señale la alternativa en donde el monosílabo *si* debe llevar tilde.",
  ops("Te llamaré si tengo buenas noticias.", "Solo pensaba en si y en nadie más.", "Si me ayudas en todo, te pagaré.", "Nadie sabe si hizo la tarea.", "La canción se toca en si menor."), "b",
  "«En **sí**» es pronombre personal reflexivo y lleva tilde diacrítica. En las otras es conjunción o nota musical."),
q(29, "Lenguaje", "Marque la opción que presenta verbo impersonal.",
  ops("Se alquila cabinas toda la noche.", "Ha salido tarde del hogar.", "No están diciendo la verdad.", "Él vendió todas sus pertenencias.", "Atendimos a todos los invitados."), "a",
  "Oración impersonal con «**se**»: no tiene sujeto y el verbo va en singular."),
q(30, "Lenguaje", "Identifique la oración que presenta objeto directo.",
  ops("Los albañiles descansan en el patio de la casa.", "Ruth golpeó la puerta de tu habitación.", "Los borrachitos caminan por toda la plaza.",
      "Noelia está feliz en su nuevo hogar.", "La lluvia caía incesantemente."), "b",
  "«Golpeó» es transitivo: ¿qué golpeó? → **la puerta de tu habitación** (OD; se puede cambiar por «la golpeó»)."),
q(31, "Literatura", "Identifique la figura literaria que se ha empleado en los siguientes versos: «Para que los leas con tus ojos grises, / para que los cantes con tu clara voz, / para que llenen de emoción tu pecho, / hice mis versos yo».",
  ops("epífora", "antítesis", "metáfora", "anáfora", "epíteto"), "d",
  "Se repite «**para que**» al inicio de varios versos: **anáfora** (Bécquer)."),
q(32, "Literatura", "Jean Valjean, condenado por haber robado un pan para sus sobrinos, estuvo en la cárcel muchos años, había quedado libre y buscaba un albergue. Nadie le abría las puertas por sus antecedentes, hasta que alguien le indicó la casa del padre Myriel. Lo narrado anteriormente se encuentra en la obra ________.",
  ops("Cartas desde mi celda", "El conde de Montecristo", "Los miserables", "Fausto", "Ivanhoe"), "c",
  "Jean Valjean y monseñor Myriel son personajes de ***Los miserables*** de Victor Hugo."),
q(33, "Física", "Una máquina térmica, trabajando con un rendimiento de 50%, absorbe 300 cal de una fuente de calor en cada ciclo y desprende una cantidad Q de calor hacia un sumidero a la temperatura de 250 K. Halle Q y la temperatura de la fuente de calor.",
  ops("130 cal; 300 K", "140 cal; 400 K", "150 cal; 500 K", "160 cal; 500 K", "170 cal; 500 K"), "c",
  r"""$W=\eta Q_1=0{,}5(300)=150$ cal $\Rightarrow Q_2=300-150=150$ cal.
Máquina ideal: $\eta=1-\frac{T_2}{T_1}\Rightarrow0{,}5=1-\frac{250}{T_1}\Rightarrow T_1=500$ K.""", "q33"),
q(34, "Química", r"Balancee la siguiente reacción química y sume los coeficientes: $HNO_3+Cl_2\rightarrow HClO_3+NO_2+H_2O$",
  ops("20", "27", "25", "26", "24"), "b",
  r"""Redox: $N^{+5}\to N^{+4}$ (gana 1 e⁻); $Cl_2^{0}\to 2Cl^{+5}$ (pierde 10 e⁻).
$$10\,HNO_3+1\,Cl_2\rightarrow 2\,HClO_3+10\,NO_2+4\,H_2O$$
Comprobación: H: $10=2+8$ ✓; O: $30=6+20+4$ ✓. Suma $=10+1+2+10+4=27$."""),
q(35, "Biología", "Es una clase de gusano que pertenece a Filum platelmintos, así mismo es carente del sistema digestivo. ¿A cuál de las alternativas corresponde el enunciado anterior?",
  ops("céstodes", "turbelaria", "trematodos", "hidrozoos", "antozoos"), "a",
  "Los **céstodos** (tenias) no tienen sistema digestivo: absorben los nutrientes a través del tegumento."),
q(36, "Biología", "Sus hifas presentan tabiques perforados que permiten la circulación del citoplasma, ¿a cuál de los hongos corresponde?",
  ops("quitridiomicetos", "basidiomicetos", "ascomicetos", "deutromicetos", "zigomicetos"), "c",
  "Los **ascomicetos** tienen hifas tabicadas con poros simples por donde fluye el citoplasma. *(Los basidiomicetos tienen doliporo.)*"),
q(37, "Ecología", "¿Cuáles son los gases que, en contacto con el vapor de agua, al ocurrir la reacción química, produce la lluvia ácida?",
  ops("cloro molecular y flúor", "óxido de carbono y cloro molecular", "metano y propano", "propano y butano", "óxido de azufre y nitrógeno"), "e",
  r"$SO_x$ y $NO_x$ + agua → ácidos sulfúrico y nítrico (**lluvia ácida**)."),
q(38, "Cívica", "La violación de los derechos humanos se produce cuando el Estado, a través de sus funcionarios o representantes realizan acción o cometen omisión que vulnera los derechos fundamentales de los ciudadanos. Entonces, ________.",
  ops("si es agente estatal, comete delito y violación de los derechos", "si no es agente del Estado, comete corrupción", "si es agente del Estado, es un acto no ético",
      "si es agente del Estado, es infracción", "si no es agente estatal, es violación de los derechos"), "a",
  "Solo un **agente del Estado** viola derechos humanos (además de cometer delito). Si lo hace un particular, es un delito común."),
q(39, "Cívica", "Para preservar, garantizar el ejercicio pleno y la vigilancia de los derechos humanos se establecieron los (las) ________.",
  ops("mecanismos de participación ciudadana", "elecciones libres", "garantías constitucionales", "golpes de Estado", "dictaduras"), "c",
  "Las **garantías constitucionales** (hábeas corpus, amparo, etc., art. 200) protegen los derechos."),
q(40, "Sicología", "Cuando el sicólogo registra las conductas de un estudiante, está haciendo uso del método ________ porque permite ________.",
  ops("introspectivo – una mayor comprensión de la conducta", "sicométrico – observar indirectamente la conducta", "experimental – establecer relaciones de causa – efecto",
      "extrospectivo – recolectar datos directos sobre la conducta", "subjetivo – realizar un análisis profundo de la conducta"), "d",
  "Observar y registrar la conducta de otro es el método **extrospectivo** (observación), que recoge datos directos."),
q(41, "Sicología", "En el momento de desarrollar el examen, haces uso de la memoria ________ porque permite ________.",
  ops("sensorial – encontrar la respuesta", "semántica – almacenar información para luego resolver", "a largo plazo – evocar conocimientos",
      "a corto plazo – operar los problemas matemáticos", "episódica – dilucidar el sentido de las preguntas"), "c",
  "En el examen se **evocan** (recuperan) conocimientos guardados en la **memoria a largo plazo**."),
q(42, "Filosofía", "Para Inmanuel Kant «la racionalidad es exclusiva del hombre». Una pregunta que responde a esta concepción racionalista es, ________.",
  ops("¿qué me cabe esperar?", "¿qué es el hombre?", "¿cómo debo obrar?", "¿qué puedo conocer?", "¿qué es la belleza?"), "b",
  "Las tres preguntas de Kant (¿qué puedo conocer?, ¿qué debo hacer?, ¿qué me cabe esperar?) se resumen en la pregunta antropológica **¿qué es el hombre?**, que define al hombre como ser racional."),
q(43, "Filosofía", "Sobre la cuestión del origen el hombre, se plantea «que es producto de los cambios permanentes que ocurren en su entorno y en él mismo»; esto significa que el hombre es un(a) ________.",
  ops("producto de la evolución de la materia", "realidad espiritual", "signo indescifrable", "ser sui generis", "ser histórico"), "a",
  "Explicar el **origen** del hombre por cambios permanentes en él y en su entorno es la tesis evolucionista y materialista: el hombre es **producto de la evolución de la materia**."),
q(44, "Geografía", "El gráfico representa el campo magnético de la Tierra que protege del plasma solar (viento solar); se activa por ________ y es más intenso en los planetas de mayor rotación.",
  ops("efecto rotacional", "efecto Coriolis", "efecto Foucault", "efecto traslacional", "distribución de energía solar"), "a",
  "El campo magnético se genera por el **efecto dínamo** del núcleo, ligado a la **rotación** del planeta (efecto rotacional).", "q44"),
q(45, "Geografía", "Si en Oslo (30° E) son las 3 horas (3 a.m.) del día lunes, ¿qué hora y día se registrará en Huancavelica (75° W)?",
  ops("18 h - lunes", "20 h - lunes", "7 h - domingo", "20 h - domingo", "18 h - domingo"), "d",
  r"""Diferencia de longitud: $30^\circ+75^\circ=105^\circ\Rightarrow \frac{105}{15}=7$ h.
Huancavelica está al oeste, así que tiene **menos** hora: 3 h (lunes) − 7 h = **20 h del domingo**.""", "q45"),
q(46, "Geografía", "Dentro de las principales geoformas de la costa, tenemos a ________ que son depresiones donde afloran aguas subterráneas y se desarrolla flora y fauna típica de humedales.",
  ops("las salinas", "las albúferas", "las pampas", "los tablazos", "los valles costeños"), "b",
  "Las **albúferas** (p. ej., Medio Mundo, Villa) son lagunas costeras alimentadas por filtraciones, con fauna de humedal. Los tablazos son terrazas marinas elevadas."),
q(47, "Economía", "El gráfico representa el instrumento que muestra la distribución desigual de los ingresos de una sociedad, a esto se denomina ________.",
  ops("curva de Lafter", "Ley de Say", "índice de Gini", "curva de Engel", "curva de Lorenz"), "e",
  "El gráfico de % acumulado de población vs. % de ingresos, junto a la línea de igualdad, es la **curva de Lorenz**. (El índice de Gini es un número que se calcula a partir de ella.)", "q47"),
q(48, "Economía", "Es aquella fase del ciclo económico, en donde se manifiesta la existencia de sobreproducción, quiebra masiva de empresas, paro forzoso, etc.",
  ops("recesión", "recuperación", "depresión", "crisis", "apogeo"), "d",
  "La **crisis** es el punto de quiebre: hay sobreproducción, quiebras y desempleo."),
q(49, "Historia", "Señale la fuente histórica antropológica de la cultura popular.",
  ops("Himno Nacional", "Sacsayhuaman", "danza de las tijeras", "crónicas", "restos del hombre de Lauricocha"), "c",
  "Las danzas y costumbres vivas son fuentes **etnográficas** (antropológicas) de la cultura popular. Sacsayhuamán y Lauricocha son fuentes arqueológicas; las crónicas, escritas."),
q(50, "Historia", "En el siglo XVII se visualiza los potentes estados monárquicos de: I Francia, II Gran Bretaña, III Portugal, IV Sacro Imperio, ¿cuál es la relación correcta?",
  ops("I D - II A - III D - IV B", "I C - II A - III E - IV B", "I C - II A - III B - IV D", "I D - II A - III B - IV E", "I D - II A - III C - IV B"), "b",
  "En el mapa: A = Gran Bretaña, B = Sacro Imperio, C = Francia, D = España, E = Portugal. → **IC - IIA - IIIE - IVB**.", "q50"),
q(51, "Arte y Cultura", "¿Es considerada por la UNESCO, patrimonio cultural inmaterial de la humanidad?",
  ops("el baile de los negritos", "la trilla", "la danza de las tijeras", "el carnaval lirqueño", "el toril"), "c", "La **danza de las tijeras** fue inscrita por la UNESCO en 2010."),
q(52, "Inglés", "La traducción correcta de la frase «I usually play with my sister and some friends».",
  ops("Yo usualmente juego con mi hermana y muchos amigos.", "Yo usualmente juego con mi hermana y algunos amigos.", "Yo siempre juego con mi prima y algunos amigos.",
      "Yo normalmente juego con mi hermana y pocos amigos.", "Yo usualmente juego con mi sobrina y algunos amigos."), "b",
  "*usually* = usualmente; *sister* = hermana; *some friends* = **algunos** amigos."),
q(53, "Quechua", "La traducción correcta de la oración «*Kay ayas ukupachapi sapa tuta qaparin*».",
  ops("Esta difunta llora todos los días.", "Este alma implora sus gritos todos los días.", "Este cadáver grita bajo tierra todas las noches.",
      "El esqueleto baila todas las noches.", "Los espíritus bailan todas las noches."), "c",
  "*Kay* = este; *aya* = cadáver; *ukupachapi* = bajo tierra; *sapa tuta* = cada noche; *qaparin* = grita."),
q(54, "Educación Física", "La altura de la red de voleibol en los juegos masculino y femenino son ________.",
  ops("2,43 m y 2,24 m", "2,4 m para ambos", "2,5 m y 2,0 m", "1,8 m y 1,5 m", "2,45 m y 2,15 m"), "a",
  "Reglamento FIVB: varones **2,43 m**, mujeres **2,24 m**."),
q(55, "Educación para el Trabajo", "Considerando el análisis FODA de un proyecto que consiste en brindar servicios de gimnasio, ¿cuál de las siguientes alternativas corresponde a una fortaleza?",
  ops("Ausencia de gimnasios con infraestructura moderna en la zona.", "Personal capacitado y con experiencia para brindar entrenamiento físico y asesoría nutricional.",
      "Ingreso de competidores que ofrecen servicios similares y que cuenten con una fuerte presencia de su marca en el mercado.",
      "Flexibilidad temporal para contratar temporalmente operarios.", "Demanda de gimnasios en la localidad."), "b",
  "Una fortaleza es **interna y positiva**: personal capacitado. (a y e son oportunidades; c es una amenaza.)"),
enc(56, "Vocación Profesional", "Cuando elegiste la carrera a la cual postulas, visualizaste el ámbito laboral donde te desempeñarás, sobre todo algo muy necesario e importante, te dará la satisfacción que buscas y por último analizaste, ¿cómo será un antes, durante y después de terminar la carrera?"),
]
EXAM["preguntas"] = P
