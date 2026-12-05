import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

ALM, AC, TC, SIC = "Aptitud Lógico Matemática", "Aptitud Comunicativa", "Tecnologías Computacionales", "Sicotécnico"

EXAM = dict(id="ordinario-2023-II", titulo="Examen Ordinario 2023-II", tipo="Ordinario",
            fecha="Domingo 12 de marzo", canal="B", fuente="Canal_B.pdf, págs. 19-24", orden=4)

CROPS = {
    "q05": (20, "L", (235, 1110, 465, 1302)),
    "q16": (21, "L", (130, 1222, 585, 1352)),
    "q18": (21, "R", (80, 192, 560, 338)),
    "q19": (21, "R", (220, 400, 472, 592)),
    "q20": (21, "R", (190, 708, 482, 818)),
    "q25": (22, "L", (205, 528, 425, 692)),
    "q27": (22, "L", (30, 1288, 575, 1392)),
    "q33": (22, "R", (40, 1178, 630, 1312)),
    "q44": (23, "R", (100, 990, 635, 1312)),
    "q46": (24, "L", (95, 248, 592, 642)),
}

TEXTO = ("El distrito de Yuraq Paqcha tiene una larga historia de conflicto sobre tierras con las haciendas que lo rodean por todos lados. "
         "La postura defensiva con que resiste la presencia de forasteros es conscientemente económica. Los paqchanos suponen que todo el mundo está buscando "
         "constantemente más tierras, animales y bienes (en ese orden de importancia). Los hombres hablan con romántica imaginación de «enamorarse» de una chacra o de una huerta. "
         "Muchos paqchanos han luchado con parientes o vecinos para obtener o defender sus propiedades. Los forasteros representan una amenaza desconocida pero evidente y poderosa "
         "para el bienestar de los paqchanos. Los abuelos de algunas familias ricas y poderosas compraron tierras en Yuraq Paqcha a comienzos del siglo XX, pero ahora las presiones "
         "demográficas han elevado los precios y han aumentado la presión social contra cualquier paqchano que quisiera vender tierras a un forastero. También existe la creencia de que "
         "los forasteros o sus descendientes están más dispuestos a robar, y en la gente con apellidos «foráneos» recae la mayor sospecha, aun cuando hayan nacido en la comunidad.")

P = [
q(1, ALM, "Se juega un triangular de fútbol entre los equipos «Unión San Cristóbal, Unión Deportivo Ascensión y Club Social Diablos Rojos». La tabla de goles a favor (GF) y en contra (GC) queda así: Unión San Cristóbal GF 3, GC 6; Unión Deportivo Ascensión GF 5, GC 1; Club Social Diablos Rojos GF 3, GC 4. ¿Cuántos goles se anotaron en el partido Unión San Cristóbal versus Club Social Diablos Rojos?",
  ops("1", "2", "5", "4", "6"), "c",
  r"""Partido USC–CSDR: USC anota $c$ y recibe $d$. Partido UDA–CSDR: CSDR anota $f$.
- Goles a favor de USC: $a+c=3$ ($a$ = goles de USC a UDA).
- Goles a favor de CSDR: $d+f=3$.
- Goles en contra de UDA: $a+f=1$.
$$c+d=(a+c)+(d+f)-(a+f)=3+3-1=5$$"""),
q(2, ALM, r"Calcule «M» en: $M=\sqrt[2^{2023}]{\underbrace{(3\times5\times17\times257\times\dots)}_{2023\text{ factores}}+1}$",
  ops("15", "2", "2023", "4", "8"), "b",
  r"""Los factores son $2^{2^k}+1$ para $k=0,1,\dots,2022$. Usando $(2-1)(2+1)(2^2+1)\cdots(2^{2^{n-1}}+1)=2^{2^n}-1$:
$$3\cdot5\cdot17\cdots=2^{2^{2023}}-1\Rightarrow M=\sqrt[2^{2023}]{2^{2^{2023}}}=2$$"""),
q(3, ALM, "Celso y Elizabeth tienen la misma cantidad de dinero. Para que Celso tenga S/ 2024 más, ¿cuánto tiene que darle Elizabeth a Celso?",
  ops("2024", "1000", "2000", "1012", "1020"), "d",
  r"""Si le da $x$: $(c+x)-(c-x)=2x=2024\Rightarrow x=1012$."""),
q(4, ALM, "Tengo el doble de tu edad; pero él tiene el triple de la mía, si dentro de 6 años tu edad sumada a la mía será 30 años menos que la edad de él, ¿qué edad tengo?",
  ops("18", "24", "20", "10", "12"), "b",
  r"""Tú $=t$, yo $=2t$, él $=6t$.
$$(t+6)+(2t+6)=(6t+6)-30\Rightarrow 3t+12=6t-24\Rightarrow t=12$$
Yo tengo $2t=24$."""),
q(5, ALM, r"En el gráfico, los segmentos internos del triángulo ABC son medianas. Si el área del triángulo ABC es 168 m², halle el área de la región sombreada.",
  ops("15 m²", "10 m²", "22 m²", "21 m²", "20 m²"), "d",
  r"""Cada mediana divide un triángulo en dos de igual área:
$168\xrightarrow{\;CM\;}84\xrightarrow{\;MN\;}42\xrightarrow{\;NP\;}21$ m².""", "q05"),
q(6, ALM, "La familia Maldini, compuesta por la madre Liz y el padre Tito y sus 7 hijos van al cine, ¿de cuántas maneras diferentes se puede colocar en una fila los 9 miembros de la familia, si Liz y Tito en particular siempre van a estar juntos?",
  ops("80640", "80030", "88460", "86660", "70740"), "a",
  r"""Liz y Tito forman un bloque, así que se ordenan 8 elementos y el bloque puede ir en 2 órdenes:
$$8!\times2!=40320\times2=80640$$"""),
q(7, AC, "Añade los conectores que precisen el contenido de la siguiente oración: Cuando me lo contaron, no lo creí ________ me parecía algo del todo inverosímil. Hoy estoy seguro de que es verdad, ________ no quisiera saberlo.",
  ops("si - entonces", "ni - porque", "porque - pero", "pues - ya que", "dado que - si"), "c",
  "No lo creí **porque** (causa) me parecía inverosímil… es verdad, **pero** (contraste) no quisiera saberlo."),
q(8, AC, "Complete la oración siguiente: Ayer me sucedió algo que no ________; lo que confirma que la vida puede darte muchas ________.",
  ops("deseaba - aventuras", "creí - amarguras", "previa - miserias", "esperaba - sorpresas", "creía - insidias"), "d",
  "Algo que no se **esperaba** es, justamente, una **sorpresa**."),
q(9, AC, "Identifique la oración que debes eliminar. (I) La respiración aporta a las células el oxígeno que necesitan. (II) Las libera también del dióxido de carbono producido en el curso de las «combustiones viales». (III) La respiración es vital para que el organismo pueda cumplir con sus funciones. (IV) En la respiración intervienen diversos órganos del cuerpo. (V) Existe relación entre las células y la respiración.",
  ops("I", "IV", "II", "III", "V"), "e",
  "La oración V es **redundante**: la relación entre células y respiración ya está dicha en I y II."),
q(10, AC, "Lea el texto: " + TEXTO + " — Los paqchanos rechazan a los foráneos fundamentalmente porque ________.",
  ops("su presencia afecta las creencias de los comuneros", "los foráneos atentan contra la identidad cultural", "suponen que todos están buscando tierras y otros bienes",
      "los forasteros representan a los invasores de tierras", "los paqchanos son hostiles con los invasores"), "c",
  "El texto dice que la postura defensiva es **económica**: los paqchanos suponen que todos buscan tierras, animales y bienes."),
q(11, AC, "(Texto de Yuraq Paqcha) Si hubiera robo en la comunidad, el paqchano lo atribuiría a ________.",
  ops("un paqchano pobre", "un hijo de forastero", "un ser desconocido", "un error involuntario", "una costumbre ancestral"), "b",
  "Según el texto, los forasteros **o sus descendientes** son vistos como más dispuestos a robar."),
q(12, AC, "(Texto de Yuraq Paqcha) Para los paqchanos, la amenaza de los forasteros es fundamentalmente de índole ________.",
  ops("económico", "cultural", "religioso", "artística", "político"), "a", "«La postura defensiva… es conscientemente **económica**»."),
q(13, TC, "El software libre, se utiliza para elaborar con rapidez y facilidad entornos modulares personalizados y abiertos, a diferencia de las plataformas comerciales. Indique lo que no corresponde a la plataforma virtual de software libre.",
  ops("Claro line", "Moodle", "Dokeos", "GNU/Linux", "Chamilo"), "d",
  "Claroline, Moodle, Dokeos y Chamilo son **plataformas virtuales de aprendizaje** libres. **GNU/Linux** es un sistema operativo, no una plataforma virtual."),
q(14, TC, "Las redes sociales ofrecen un amplio abanico de posibilidades para la interacción entre docentes, estudiantes, padres de familia y autoridades de una institución educativa. Indique lo que no corresponde a una red social en el uso de la educación.",
  ops("Twitter", "Classroom", "Global Education Collaborative", "Edutac", "Comenius Programme Network"), "b",
  "Google **Classroom** es una plataforma de gestión del aprendizaje (LMS), no una red social. *(Clave por verificar.)*"),
q(15, SIC, r"Halle el término que continúa en: $\frac{\sqrt2}{O};\frac{2}{S};\frac{\sqrt6}{E};\frac{2\sqrt2}{R};\frac{\sqrt{10}}{G};\frac{2\sqrt3}{N};\dots$",
  ops(r"$\frac{\sqrt{14}}{I}$", r"$\frac{\sqrt{12}}{Y}$", r"$\frac{\sqrt{15}}{M}$", r"$\frac{\sqrt{14}}{N}$", r"$\frac{\sqrt{12}}{I}$"), "a",
  r"""Numeradores: $\sqrt2,\sqrt4,\sqrt6,\sqrt8,\sqrt{10},\sqrt{12}\Rightarrow\sqrt{14}$.
Para las letras se toma la clave del examen: **I**. *(La regla de las letras no es clara; clave por verificar.)*"""),
q(16, SIC, "¿Cuántos palitos hay que mover como mínimo para que la igualdad incorrecta que se da a continuación (8 + 6 = 10), se convierta en una igualdad verdadera?",
  ops("5", "4", "1", "3", "2"), "e",
  r"""- **Movimiento 1:** el palito inferior izquierdo del **8** se pasa al medio del **0**: el 8 queda como **9** y el 0 como **8**.
- **Movimiento 2:** en el **6** el palito inferior izquierdo se pasa arriba a la derecha: queda **9**.
$$9+9=18$$
Bastan **2 movimientos**."""),
q(17, SIC, "¿Qué número falta? Fila superior: 3, 12, 60, 60, ? · Fila inferior: 4, 5, 1, 3, 2",
  ops("150", "152", "180", "120", "160"), "c",
  r"""Cada número de arriba es el anterior por el número de abajo:
$3\cdot4=12$, $12\cdot5=60$, $60\cdot1=60$, $60\cdot3=180$."""),
q(18, SIC, "Determine el número que falta.", ops("60", "44", "40", "50", "36"), "e",
  r"""Centro $=$ (suma de las esquinas superiores) × (diferencia de las inferiores):
$(3+2)(13-8)=25$ ✓; $(5+6)(9-5)=44$ ✓.
$$x=(2+7)(8-4)=36$$""", "q18"),
q(19, SIC, "¿Cuántos cuadriláteros hay en la siguiente figura?", ops("35", "32", "33", "36", "37"), "a",
  r"""- Cabeza: columnas laterales $3+3$, fila inferior $4$ más, ojos y boca $3$ → 13.
- Cuello: 1. Cuerpo (3 partes en fila): $6$.
- Brazos: barra + franja inclinada $2+2=4$.
- Piernas: cada una con su pie da $5$ (pierna, 2 celdas del pie, pie completo, pierna + celda), más el travesaño: $5+5+1=11$.
$$13+1+6+4+11=35$$
*(Conteo por verificar con la figura original.)*""", "q19"),
q(20, SIC, "¿Con cuántos colores como mínimo se puede pintar la siguiente figura de modo que los cuadraditos vecinos tengan colores diferentes?",
  ops("5", "4", "1", "3", "2"), "d",
  "Las filas están desfasadas (como ladrillos): cada cuadradito toca a dos de la fila de arriba que también se tocan entre sí. Se forman tríos de vecinos mutuos, así que se necesitan **3 colores**, y con 3 alcanza.", "q20"),
q(21, "Aritmética", "Tres hermanos se reparten una herencia, dos de ellos de 18 años y 32 años, discuten si hacerlo en forma DP o IP a sus edades, consultan con el tercero, este responde me da igual. Calcule la novena parte de la suma de cifras de dicha herencia, si el tercer hermano recibió S/ 4320.",
  ops("2", "1", "3", "6", "5"), "b",
  r"""Al tercero le da igual si su edad es la media geométrica: $x=\sqrt{18\cdot32}=24$.
DP: $\frac{24}{18+32+24}H=\frac{24}{74}H=4320\Rightarrow H=13\,320$.
Suma de cifras $=9\Rightarrow \frac99=1$."""),
q(22, "Aritmética", r"En un sistema de base «x» se tiene: $63-27=35$, calcule el valor de $\frac29x$.",
  ops("2", "3", "4", "5", "6"), "a",
  r"""$(6x+3)-(2x+7)=3x+5\Rightarrow 4x-4=3x+5\Rightarrow x=9$.
$$\tfrac29\cdot9=2$$"""),
q(23, "Álgebra", r"Determine el valor de «M» en: $M=\dfrac{\frac{2023}{2022}\div\frac{2021}{2020}\div\frac{2019}{2018}}{\frac{2023}{2022}\times\frac{2020}{2021}\times\frac{2018}{2019}}$",
  ops("½", "4", "3", "2", "1"), "e",
  r"""Dividir es multiplicar por el inverso: el numerador es $\frac{2023}{2022}\cdot\frac{2020}{2021}\cdot\frac{2018}{2019}$, igual al denominador → $M=1$."""),
q(24, "Álgebra", r"Calcule $M=-\begin{vmatrix}1&2\\3&4\end{vmatrix}-\begin{vmatrix}4&5\\6&7\end{vmatrix}-\begin{vmatrix}8&9\\10&11\end{vmatrix}-\begin{vmatrix}11&12\\13&14\end{vmatrix}$",
  ops("6", "8", "10", "12", "14"), "b",
  r"""Cada determinante de la forma $\begin{vmatrix}a&a+1\\a+2&a+3\end{vmatrix}=a(a+3)-(a+1)(a+2)=-2$.
$$M=-(-2)\cdot4=8$$"""),
q(25, "Geometría", r"Un postulante de la «UNH» está practicando problemas del tema de cuadriláteros inscritos en una circunferencia y se encuentra frente al gráfico mostrado, donde $\alpha=2\theta$ y la medida de su radio es de $\frac{2\sqrt3}{3}$ cm, «o» centro de la circunferencia, ¿cuál será la longitud de la cuerda BD?",
  ops(r"$\sqrt2$ cm", r"$\sqrt3$ cm", "3 cm", "1 cm", "2 cm"), "e",
  r"""En un cuadrilátero inscrito, los ángulos opuestos suman $180^\circ$: $\alpha+\theta=3\theta=180^\circ\Rightarrow\theta=60^\circ$.
Ley de senos (cuerda $=2R\sin\theta$):
$$BD=2\cdot\tfrac{2\sqrt3}{3}\cdot\tfrac{\sqrt3}{2}=2\text{ cm}$$""", "q25"),
q(26, "Trigonometría", r"Si $a\sin x+\dfrac{\cos x}{b}=a$, determine $a\cos x-\dfrac{\sin x}{b}$.",
  ops("b", "1/b", "2/b", "b/2", "2b"), "b",
  r"""Sean $P=a\sin x+\frac{\cos x}{b}$ y $Q=a\cos x-\frac{\sin x}{b}$. Los términos cruzados se cancelan:
$$P^2+Q^2=a^2+\tfrac1{b^2}$$
Con $P=a$: $Q^2=\frac1{b^2}\Rightarrow Q=\frac1b$ (tomando el valor positivo)."""),
q(27, "Estadística y Probabilidades", "Con el propósito de conocer las causas por las que los estudiantes no consumen productos naturales enlatados, la consultora PATA MINING TODAY aplicó una encuesta a 400 estudiantes de diferentes instituciones educativas del nivel superior de la ciudad de Arequipa. Los resultados obtenidos en relación al género se muestran en la tabla de contingencia. Si se selecciona un estudiante al azar, ¿cuál es la probabilidad, que sea hombre o afirme que el motivo del no consumo de productos naturales sea frescura?",
  ops("0,255", "0,505", "0,725", "0,705", "0,815"), "c",
  r"""$$P(H\cup F)=P(H)+P(F)-P(H\cap F)=\frac{223+140-73}{400}=\frac{290}{400}=0{,}725$$""", "q27"),
q(28, "Lenguaje", "¿Cuántos sustantivos contiene la oración «La flor de retama florece amarillita en la plazuela de Huanta»?", ops("2", "3", "4", "5", "6"), "c",
  "Sustantivos: **flor, retama, plazuela, Huanta** = 4. (Amarillita es adjetivo.)"),
q(29, "Lenguaje", "¿Cuál de las oraciones presenta un verbo transitivo?",
  ops("Pedro llegó tarde a su casa.", "Elías escribe una carta a su madre.", "Llueve mucho en Huancavelica.", "Tu casa parece un palacio.", "Las estrellas tiritan allá, en la bóveda celeste."), "b",
  "«Escribe» lleva objeto directo (**una carta**): es transitivo."),
q(30, "Lenguaje", "Señale la palabra donde una sílaba merece acento gráfico.",
  ops("corrector", "craneofacial", "crepusculo", "deshumanizante", "quebrantamiento"), "c", "**Cre-pús-cu-lo** es esdrújula: siempre lleva tilde."),
q(31, "Literatura", "En la Odisea, ¿en qué aventura Ulises se encuentra con el adivino Tiresias?",
  ops("en el descenso al Hades", "en su retorno al palacio", "en su encuentro con el cíclope Polifemo", "en el país de los feacios", "en la isla de la hechicera Circe"), "a",
  "Por consejo de Circe, Ulises **desciende al Hades** (canto XI) para consultar al adivino Tiresias."),
q(32, "Literatura", "Lazarillo de Tormes es ________ que presenta ________.",
  ops("una novela - narración en tercera persona", "una epopeya - narrador autofiográfico", "una novela - narrador en primera persona",
      "un relato - narraciones intercoladas", "un cuento - diversos tipos de narrados"), "c",
  "Es una **novela** picaresca narrada por Lázaro en **primera persona** (autobiografía ficticia)."),
q(33, "Física", "Un auto de 2,5 m de longitud que experimenta un MRU demora 6 s en pasar completamente por el puente (48,5 m). Determine su rapidez.",
  ops("13,0 m/s", "12,4 m/s", "10,4 m/s", "8,5 m/s", "6,5 m/s"), "d",
  r"""Para pasar **completamente** recorre el puente más su propia longitud:
$$v=\frac{48{,}5+2{,}5}{6}=\frac{51}{6}=8{,}5\text{ m/s}$$""", "q33"),
q(34, "Química", "En un recipiente se almacena 2 mol de hidrógeno gaseoso en condiciones normales, ¿cuál es el volumen o capacidad del recipiente?",
  ops("22,4 L", "44,8 L", "36,2 L", "12,0 L", "2,0 L"), "b",
  r"""En condiciones normales, 1 mol de gas ocupa 22,4 L: $V=2\times22{,}4=44{,}8$ L."""),
q(35, "Biología", "Con respeto al núcleo, determine la verdad (V) o falsedad (F): I. El nucléolo forma las proteínas histonas. II. El carioplasma es la matriz del núcleo. III. La cromatina está formada por ADN e histonas. IV. La heterocromatina de una célula generalmente está inactiva.",
  ops("VVFF", "VVFV", "FVFF", "FFFF", "FVVV"), "e",
  "I es falsa: el nucléolo forma **ribosomas** (ARNr); las histonas se sintetizan en el citoplasma. II, III y IV son verdaderas → **FVVV**."),
q(36, "Biología", "La no disyunción del cromosoma sexual «X» en los humanos puede ocasionar el nacimiento de ________.",
  ops("una superhembra", "una niña con síndrome de Cri Du Chat", "un niño con cariotipo XYY", "un niño con síndrome de Down", "una niña con síndrome de Patau"), "a",
  "La no disyunción del X puede producir **XXX (superhembra)**, XXY (Klinefelter) o X0 (Turner). Down (21) y Patau (13) son autosómicos; XYY viene del Y; Cri du Chat es una deleción."),
q(37, "Ecología", "El más grande ecosistema del mundo es ________.",
  ops("la biósfera más la atmósfera", "la biósfera más la litósfera", "la comunidad y su ambiente", "la ecósfera", "un bioma"), "d",
  "La **ecósfera** (biósfera + todos los factores abióticos del planeta) es el ecosistema más grande."),
q(38, "Cívica", "Ante la inminente situación ocasionada por el ciclón «Yaku» en el norte del Perú, la institución que coordina la respuesta para enfrentar el desastre es el ________ desarrollando así la gestión ________.",
  ops("Instituto Nacional de Economía - prospectiva", "Instituto Nacional de Meteorología - prospectiva", "Instituto Geofísico del Perú - correctiva",
      "Instituto de Gestión de Riesgos y Desastres - activa", "Instituto Nacional de Defensa Civil - reactiva"), "e",
  "La respuesta ante la emergencia la coordina el **INDECI**: es gestión **reactiva**."),
q(39, "Cívica", "Cuando el congreso de la república del Perú, interpela la actuación de un ministro, está cumpliendo su función ________.",
  ops("legislativa", "política", "administrativa", "económica", "ejecutiva"), "b",
  "La interpelación es un mecanismo de **control político** (fiscalización) del Congreso, no de su función legislativa."),
q(40, "Sicología", "No es un planteamiento de la teoría del aprendizaje sociocultural de Lev Vigotsky.",
  ops("El hombre se apropia de la cultura de manera activa", "El lenguaje es un mediador de la cultura.", "El mediador interviene en la zona de desarrollo próximo.",
      "La zona de desarrollo próximo es la distancia entre la zona de desarrollo real y potencial.", "El nivel de desarrollo potencial es cuando el sujeto realiza una tarea sin ayuda."), "e",
  "Hacer la tarea **sin ayuda** corresponde al nivel de desarrollo **real**. El potencial es lo que logra **con ayuda**."),
q(41, "Sicología", "Según Maslow, cuando una persona aporta dinero para su jubilación está motivado por necesidades de ________; mientras si busca prestigio y reconocimiento lo hace por necesidades de ________.",
  ops("seguridad - estimación", "pertenencia - seguridad", "autorrealización - pertenencia", "seguridad - autorrealización", "estimación - seguridad"), "a",
  "Jubilación → **seguridad**; prestigio y reconocimiento → **estima**."),
q(42, "Filosofía", "Si pensáramos que el mundo produce angustia, miedo, sufrimiento y el hombre es un ser para la muerte, estamos asumiendo una postura ________.",
  ops("voluntarista", "intuicionista", "pragmática", "existencialista", "realista"), "d", "Angustia y «ser para la muerte» (Heidegger) son ideas del **existencialismo**."),
q(43, "Filosofía", "Ante la pregunta, ¿existe Dios?",
  ops("El crítico considera que es posible dar respuesta solo por intelectuales.", "El racionalista asume que solo se puede responder cotejando con la realidad.",
      "El agnóstico no da respuesta alguna porque es un ente metafísico.", "El relativista afirma que es posible conocer a Dios por todos los hombres.",
      "El escéptico afirma la posibilidad de conocer solo una parte de la respuesta."), "c",
  "El **agnóstico** suspende el juicio: Dios, como realidad metafísica, está más allá de lo que se puede conocer."),
q(44, "Geografía", "Relacione, según corresponda: I. Luna nueva · II. Luna llena · III. Cuarto creciente · IV. Cuarto decreciente (ver figuras A, B, C, D).",
  ops("ID, IIB, IIIC, IVA", "IB, IID, IIIA, IVC", "ID, IIB, IIIA, IVC", "IB, IID, IIIC, IVA", "IA, IIB, IIIC, IVD"), "c",
  "Luna entre el Sol y la Tierra → **nueva (D)**; Luna al lado opuesto del Sol → **llena (B)**. La Luna gira en sentido antihorario: desde la nueva pasa primero a A (**creciente**) y después de la llena a C (**menguante**).", "q44"),
q(45, "Geografía", "Son áreas creadas con el objeto de proteger una especie o comunidad específica de flora y fauna, así como las formaciones naturales de interés científico o paisajístico. A ellos se les conoce como:",
  ops("santuario histórico", "reservas comunales", "bosques de protección", "reservas nacionales", "santuarios nacionales"), "e",
  "Esa es la definición del SERNANP de **santuario nacional** (p. ej., Ampay, Huayllay). Las reservas nacionales permiten el aprovechamiento sostenible."),
q(46, "Geografía", "El Perú forma parte del tratado Antártico desde 1981 tal como se muestra en el gráfico. Producto de ello, ha instalado una base permanente de investigación llamada:",
  ops("Tordesillas", "Miguel Grau", "Machu Picchu", "Drake", "Base polo sur"), "c", "La Estación Científica Antártica **Machu Picchu** está en la isla Rey Jorge (1989).", "q46"),
q(47, "Economía", "Es aquel documento de crédito, de emisión en serie y que representa una deuda para quien lo emita.",
  ops("bono", "cheque", "pagaré", "warrant", "certificado de depósito"), "a",
  "El **bono** es un título de deuda que se emite **en serie** (muchos títulos iguales). El cheque y el pagaré son documentos individuales."),
q(48, "Economía", "Son actividades del sector secundario: I. la textilería · II. la metalurgia · III. la avicultura · IV. la ganadería · V. la agricultura",
  ops("IV y V", "I y II", "II y III", "I y V", "II y V"), "b", "El sector secundario **transforma** materias primas: textilería y metalurgia."),
q(49, "Historia", "A inicios de los años 90 (siglo XX), las primeras repúblicas que se declararon independientes de Yugoslavia fueron:",
  ops("Eslovenia y Montenegro", "Montenegro y Macedonia", "Croacia y Eslovenia", "Croacia y Serbia", "Kosovo y Serbia"), "c",
  "**Eslovenia y Croacia** declararon su independencia el 25 de junio de 1991. Montenegro se independizó en 2006."),
q(50, "Historia", "La captura de Vladimiro Montesinos se realizó durante el Gobierno de transición democrática (2000 – 2001) de:",
  ops("Valentín Paniagua", "Ollanta Humala", "Alan García", "Alejandro Toledo", "Pedro Pablo Kuczynski"), "a",
  "Montesinos fue capturado en Venezuela en junio de 2001, durante el gobierno de transición de **Valentín Paniagua**."),
q(51, "Arte y Cultura", "Es una danza ritual que proviene del pueblo Chanka, los bailarines llevan en sus manos dos hojas de acero sueltas en sí, hacen sonar mientras realizan los pasos y acrobacias que requiere de fuerza y precisión, se denomina ________.",
  ops("danza de tipaki tipaki", "danza de las tijeras", "danza de los negritos de Huancavelica", "danza de cabra kintuy", "danza de chuñu saruy"), "b",
  "Las dos hojas de acero son las «tijeras»: **danza de las tijeras** (*dansaq*)."),
q(52, "Inglés", "Match the question parts: 1. Where are · 2. Whinch · 3. Are you · 4. Where — a. exactly? · b. you from? · c. form Perú? · d. city?",
  ops("1c, 2b, 3a, 4d", "1a, 2c, 3b, 4d", "1b, 2d, 3c, 4a", "1d, 2a, 3c, 4b", "1c, 2b, 3d, 4a"), "c",
  "*Where are you from?* · *Which city?* · *Are you from Perú?* · *Where exactly?* → **1b, 2d, 3c, 4a**."),
q(53, "Quechua", "Kay rimayta «Mamay chakrapi llamkan». Hamuq pachaman (tiempo futuro nisqanman) tikray.",
  ops("Mamay chakrapi llamkarqa.", "Mamay chakrapi llamkachkan.", "Mamay chakrapi llamkaniku.", "Mamay chakrapi llamkanqa.", "Mamay chakrapi llamkan."), "d",
  "El futuro de 3.ª persona lleva el sufijo **-nqa**: *llamkanqa* = trabajará. (-rqa es pasado; -chka, progresivo.)"),
q(54, "Educación Física", "¿Cuál de las afirmaciones es correcta a la carrera de relevos?",
  ops("El testigo se pasa lanzándole al participante.", "Se pasa en una determinada zona.", "Cada corredor lleva su propio testigo.", "Se pasa el testigo de manera intercalada.", "El testigo se entrega a la mitad de carrera."), "b",
  "El testigo se entrega en la **zona de transferencia** (30 m)."),
q(55, "Educación para el Trabajo", "Es un conjunto de estrategias y métodos que se elaboran entorno a la promoción y cuenta de un producto o servicio, este enunciado corresponde a ________.",
  ops("redes de trabajo", "economía", "consumo", "venta", "marketing"), "e",
  "Las estrategias para **promocionar y vender** un producto son el **marketing**."),
]
EXAM["preguntas"] = P
