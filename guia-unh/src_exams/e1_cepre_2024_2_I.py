import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

ALM, AC, TC, SIC = "Aptitud Lógico Matemática", "Aptitud Comunicativa", "Tecnologías Computacionales", "Sicotécnico"

EXAM = dict(id="cepre-2024-II-1", titulo="Primer Examen CEPRE Ciclo Regular 2024-II", tipo="CEPRE",
            fecha="Domingo 22 de octubre", canal="B", fuente="Canal_B.pdf, págs. 1-6", orden=1)

CROPS = {
    "q01": (2, "L", (95, 300, 565, 440)),
    "q12": (2, "R", (60, 920, 625, 1100)),
    "q13": (2, "R", (60, 1130, 640, 1610)),
    "q14": (3, "L", (250, 250, 490, 418)),
    "q15": (3, "L", (160, 488, 585, 640)),
    "q16": (3, "L", (160, 718, 610, 845)),
    "q20": (3, "R", (60, 205, 605, 465)),
    "q26": (3, "R", (200, 1440, 625, 1598)),
}

P = [
q(1, ALM, "El dado común de la figura se voltea sobre sus caras a lo largo de la franja. Si lo volteamos 2025 veces, ¿qué cara del dado queda en la parte superior?",
  ops("1", "4", "3", "2", "5"), "c",
  r"""En la figura: cara superior $=2$, frontal $=1$, derecha $=4$ (su opuesta, la izquierda, es $7-4=3$).
Al voltear hacia la derecha, la cara izquierda pasa arriba; cada **4 volteos** el dado vuelve a su posición.
$$2025 = 4\cdot 506 + 1$$
Equivale a **1 volteo**: sube la cara izquierda $=3$.""", "q01"),
q(2, ALM, r"Se sabe que: $M(1)=1+100\times 50$; $M(2)=2+99\times 49$; $M(3)=3+98\times 48$; $M(4)=4+97\times 47$; … Calcule $M(47)$.",
  ops("243", "263", "273", "293", "253"), "b",
  r"""Ley de formación: $M(n)=n+(101-n)(51-n)$.
$$M(47)=47+54\times 4=47+216=263$$"""),
q(3, ALM, "Juan le dice a Pedro: yo peso 35 kg más la mitad de mi peso; Pedro responde: yo peso 90 kg menos la mitad de mi peso. Halle la suma de los pesos de Juan y Pedro.",
  ops("150 kg", "160 kg", "140 kg", "120 kg", "130 kg"), "e",
  r"""Juan: $J=35+\frac{J}{2}\Rightarrow J=70$. Pedro: $P=90-\frac{P}{2}\Rightarrow \frac{3P}{2}=90\Rightarrow P=60$.
$$J+P=130\text{ kg}$$"""),
q(4, ALM, "Si hace 8 años tenía la mitad de la edad que tendré dentro de 4 años, ¿hace cuántos años tuve la mitad de la edad que tengo ahora?",
  ops("10", "15", "20", "16", "12"), "a",
  r"""Edad actual $x$: $x-8=\frac{x+4}{2}\Rightarrow 2x-16=x+4\Rightarrow x=20$.
La mitad de 20 es 10, que tuve hace $20-10=$ **10 años**."""),
q(5, AC, "¿Cuál es el antónimo gramatical de TEMPORAL?", ops("tiempo", "temporalidad", "atemporal", "lapso", "periodo"), "c",
  "El antónimo **gramatical** se forma con un prefijo negativo: a- + temporal = **atemporal**."),
q(6, AC, "Son merónimos de LIBRO ________.",
  ops("introducción - referencias bibliográficas", "artículo científico - discusión", "mesa - tablero", "monografía - introducción", "página - libro"), "a",
  "Merónimo = parte de un todo. Partes de un libro: **introducción** y **referencias bibliográficas**. (En «página - libro» el segundo término es el todo, no una parte.)"),
q(7, AC, "En la oración «Las personas que viven en asentamientos *adolecen* de servicios básicos», sustituya la palabra subrayada para precisar el sentido léxico de la oración.",
  ops("padecen", "recortan", "carecen", "limitan", "necesitan"), "c",
  "La oración quiere decir que a esas personas les **faltan** servicios básicos: el término preciso es **carecen**."),
q(8, AC, "Identifique el término excluido del vocablo HOSPEDAR.", ops("cobijar", "auxiliar", "albergar", "alojar", "aposentar"), "b",
  "Cobijar, albergar, alojar y aposentar son sinónimos de hospedar (dar alojamiento). **Auxiliar** (ayudar) no lo es."),
q(9, AC, "Señale la oración que presente conjunción condicional.",
  ops("En mi salón, algunos compañeros requieren más atención que otros.", "Tiene quince años, es decir, la edad de las ilusiones.",
      "Estamos muy ocupados ya que nos mudaremos en breve.", "Estudiaré todo el fin de semana con tal de aprobar ese examen.",
      "Entiendo lo que dice, pero no me convence."), "d",
  "«**Con tal de**» expresa condición. (a: comparativa, b: explicativa, c: causal, e: adversativa.)"),
q(10, TC, "¿Cuál no representa un navegador?", ops("Mozilla Firefox", "Explorer", "Opera", "Microsoft Word", "Google Chrome"), "d",
  "**Microsoft Word** es un procesador de textos; los demás son navegadores web."),
q(11, SIC, "Se ha formado un pentágono, en un lado hay 8 personas, en el segundo 10, en el tercero 12, en el cuarto 14 y en el quinto 16, ¿cuántas personas hay en total, si en cada vértice hay dos personas?",
  ops("46", "52", "54", "48", "50"), "e",
  r"""Al sumar por lados, cada vértice se cuenta dos veces:
$$8+10+12+14+16=60$$
Se resta una vez lo de los 5 vértices: $60-5\times 2=50$."""),
q(12, SIC, "¿Qué ficha completa la secuencia?", FIG, "b",
  r"""Fichas: $(1|3),(3|5),(5|6),(6|2),(?|?),(4|5)$.
Cada ficha **empieza con el número con que termina la anterior** (como en el dominó):
el lado izquierdo debe ser 2 y el derecho 4 (porque la siguiente empieza con 4). Ficha $(2|4)$.""", "q12"),
q(13, SIC, "¿Qué ficha completa la secuencia?", FIG, "c",
  r"""Lado **interior** (hacia el centro), en sentido horario desde la ficha de arriba a la izquierda: $0,1,2,\boxed{3},4,5$.
Lado **exterior**, en el mismo sentido: $6,5,4,\boxed{3},2,1$.
La ficha que falta es $(3|3)$.""", "q13"),
q(14, SIC, "¿Cuántos fósforos debes mover como mínimo para formar cinco cuadrados iguales?", ops("5", "3", "4", "2", "6"), "d",
  r"""La figura tiene 15 fósforos (marco de $2\times 3$ con solo el palito horizontal central). Una cuadrícula $2\times 3$ sin una esquina usa exactamente 15 fósforos y forma 5 cuadrados.
Se retiran los 2 fósforos de la esquina superior derecha y se colocan como palitos horizontales centrales en las columnas izquierda y derecha: **2 movimientos**.""", "q14"),
q(15, SIC, "Halle «x».", ops("13", "11", "12", "10", "9"), "b",
  r"""Cabeza = (brazo izq. + brazo der.) − (pie izq. − pie der.):
$9+5-(3-1)=12$ ✓, $6+4-(8-5)=7$ ✓.
$$x=8+7-(6-2)=11$$""", "q15"),
q(16, SIC, "Halle «x».", ops("300", "145", "288", "280", "150"), "c",
  r"""Número de arriba $=\sqrt{\text{cuerpo}}\times(\text{suma de patas})\times 2$:
$\sqrt{25}\cdot 5\cdot 2=50$ ✓, $\sqrt{36}\cdot 6\cdot 2=72$ ✓.
$$x=\sqrt{144}\cdot(5+7)\cdot 2=12\cdot 12\cdot 2=288$$""", "q16"),
q(17, ALM, r"Se define en $\mathbb{R}$ la siguiente operación: ⓧ $=\sqrt{6+\sqrt{6+\sqrt{6+\dots}}}$. Calcule: ⑦ + ⑨ + ⑮.",
  ops("12", "−6", "15", "9", "18"), "d",
  r"""El radical infinito no depende de $x$: si $y=\sqrt{6+y}$, entonces $y^2-y-6=0\Rightarrow y=3$.
Cada operador vale 3: $3+3+3=9$."""),
q(18, ALM, r"Se define en $\mathbb{R}$ una operación mediante la tabla: filas $a=2,4,6,8$; columnas $b=2,4,6,8$. Fila 2: 30, 38, 46, 54 · Fila 4: 26, 34, 42, 50 · Fila 6: 22, 30, 38, 46 · Fila 8: 18, 26, 34, 42. Calcule: $10*10+14*14$.",
  ops("92", "96", "108", "104", "100"), "e",
  r"""Por columna aumenta 8 cada 2 unidades (+4 por unidad); por fila disminuye 4 cada 2 (−2 por unidad):
$$a*b=4b-2a+26$$
$10*10=40-20+26=46$, $\;14*14=56-28+26=54$. Total $=100$."""),
q(19, ALM, "Luana acostumbra descansar bajo la sombra de un inmenso manzano. Cierto día cayeron 28 manzanas, de las que recogió 1, al día siguiente cayeron 36 de las que recogió 4, al día siguiente cayeron 44 manzanas de las que recogió 9 y así sucesivamente, ¿qué fecha será cuando recoja todas las que cayeron ese día, si todo empezó el día de su cumpleaños que fue el 23 de octubre?",
  ops("03 nov.", "30 oct.", "01 nov.", "31 oct.", "02 nov."), "c",
  r"""Día $n$: caen $28+8(n-1)=8n+20$ y recoge $n^2$.
$$n^2=8n+20\Rightarrow (n-10)(n+2)=0\Rightarrow n=10$$
El día 1 es el 23 oct; el día 10 es el **1 de noviembre**."""),
q(20, SIC, "Halle la figura que continúa en la secuencia.", FIG, "b",
  "La región sombreada, la estrella y el punto giran un cuadrante en sentido horario en cada paso. Tras 4 giros se vuelve a la figura 1: estrella arriba-izquierda, sombreado arriba-derecha y punto abajo-izquierda → alternativa **b**.", "q20"),
q(21, "Aritmética", r"Si $(p\wedge\sim q)\rightarrow r$ es falsa, determine el valor de $p$, $q$ y $r$.", ops("VFV", "VVV", "FVV", "FFV", "VFF"), "e",
  r"""Un condicional es falso solo si V → F. Entonces $r=F$ y $p\wedge\sim q=V$, así que $p=V$, $q=F$.
Resultado: **VFF**."""),
q(22, "Aritmética", r"Al sumar tres números consecutivos se obtiene como resultado $\overline{A789A}$. Halle la suma de los posibles valores de A.",
  ops("12", "15", "18", "21", "24"), "c",
  r"""$(n-1)+n+(n+1)=3n$, así que $\overline{A789A}$ es múltiplo de 3:
$$2A+7+8+9=2A+24=\dot 3\Rightarrow A=\dot 3$$
$A\in\{3,6,9\}$ (no puede ser 0). Suma $=18$."""),
q(23, "Álgebra", r"Si $f(x)$ es un polinomio lineal, tal que $2f(2)-f(1)=5$, calcule el valor de $f(3)$.", ops("6", "5", "4", "3", "2"), "b",
  r"""$f(x)=ax+b$: $2(2a+b)-(a+b)=3a+b=5$.
Pero $f(3)=3a+b=5$."""),
q(24, "Álgebra", r"Si $5M$ es la edad de Rogelio, además $x=\sqrt{2}+1$ y $M=\dfrac{x^4+1}{x^2}$, calcule la edad de Rogelio.",
  ops("15", "20", "25", "30", "35"), "d",
  r"""$M=x^2+\frac{1}{x^2}$. Con $x^2=3+2\sqrt2$ y $\frac1{x^2}=3-2\sqrt2$:
$$M=6\Rightarrow 5M=30$$"""),
q(25, "Geometría", r"Sobre una línea recta se ubican los puntos consecutivos M, N, P y Q; tal que $\overline{MP}=18{,}5$ m y $\overline{NQ}=14{,}3$ m. A y B son puntos medios de $\overline{MN}$ y $\overline{PQ}$ respectivamente, calcule $\overline{AB}$.",
  ops("12,4 m", "13,4 m", "14,4 m", "15,4 m", "16,4 m"), "e",
  r"""$AB=\frac{MN}{2}+NP+\frac{PQ}{2}=\frac{(MN+NP)+(NP+PQ)}{2}=\frac{MP+NQ}{2}$
$$AB=\frac{18{,}5+14{,}3}{2}=16{,}4\text{ m}$$"""),
q(26, "Geometría", r"Del gráfico, si $m+n=140^\circ$, calcule $x+y$.", ops("140°", "150°", "160°", "170°", "180°"), "b",
  r"""El tercer ángulo del triángulo: $180^\circ-140^\circ=40^\circ$.
En el cuadrilátero formado por la quebrada y el vértice de $40^\circ$, los ángulos interiores en los extremos de la quebrada son $180^\circ-x$ y $180^\circ-y$:
$$(180^\circ-x)+(180^\circ-y)+110^\circ+40^\circ=360^\circ\Rightarrow x+y=150^\circ$$""", "q26"),
q(27, "Estadística y Probabilidades", "Luego del examen final de Aptitud Matemática, se obtiene el siguiente cuadro (N° de estudiantes – Nota): 10 – 4; 20 – 8; 25 – 12; 15 – 16; 5 – 20. ¿Qué porcentaje de estudiantes desaprobaron?",
  ops("10%", "20%", "30%", "40%", "50%"), "d",
  r"""Total: $10+20+25+15+5=75$. Desaprueban (nota menor que 11): $10+20=30$.
$$\frac{30}{75}\times100\%=40\%$$"""),
q(28, "Literatura", "El «autosacramental» corresponde al género ________.", ops("épico", "lírico", "égloga", "comedia", "dramático"), "e",
  "El auto sacramental es una pieza teatral religiosa (en un acto): pertenece al género **dramático**."),
q(29, "Literatura", "¿Qué figura literaria presentan los siguientes versos? «Se apagaron los faroles / y se encendieron los grillos».",
  ops("metáfora", "sinécdoque", "hipérbaton", "antítesis", "epíteto"), "d",
  "Se contraponen ideas opuestas (**apagaron / encendieron**) en estructuras paralelas: **antítesis** (García Lorca)."),
q(30, "Literatura", "«Me moriré en París con aguacero, / un día del cual tengo ya el recuerdo. / Me moriré en París y no me corro». Este fragmento pertenece a ________.",
  ops("Segura", "Vallejo", "Eguren", "Chocano", "Palma"), "b",
  "Es «Piedra negra sobre una piedra blanca» de **César Vallejo** (*Poemas humanos*)."),
q(31, "Lenguaje", "El tipo de comunicación bidireccional se da en el siguiente ejemplo:",
  ops("Juan estudió la lengua shipiba.", "La tía Marcelina oyó misa en TV Perú.", "Un estudiante lee a Vallejo en su salón.",
      "Luis busca entender el significado de ASIR.", "Yolanda chatea con un amigo coreano."), "e",
  "Es bidireccional cuando emisor y receptor intercambian roles: en un **chat** ambos envían y responden mensajes."),
q(32, "Lenguaje", "¿En qué aspecto, la lengua española varía cuando oímos decir «De la María su hija caprichosa había sido»?",
  ops("sintáctico", "léxico", "fonético", "semántico", "morfológico"), "a",
  "Las palabras son las mismas, pero cambia el **orden y la construcción** de la oración (posesivo duplicado, verbo al final): variación **sintáctica** (español andino)."),
q(33, "Lenguaje", "Identifique la palabra que contiene un hiato simple.", ops("picardía", "indigencia", "bahía", "cohetería", "pensamiento"), "d",
  "Hiato simple: dos vocales abiertas juntas. En **co-he-te-rí-a**, «o-e» forma hiato simple. (picardía y bahía tienen hiato acentual; indigencia y pensamiento, diptongo.)"),
q(34, "Cívica", "Es el vínculo jurídico que se establece entre las personas y el Estado a través del cual se respetan deberes y derechos de mutua reciprocidad, esta definición corresponde a la ________.",
  ops("nacionalidad", "patria", "nación", "ciudadanía", "cultura"), "d",
  "La **ciudadanía** es el vínculo jurídico-político entre la persona y el Estado, con derechos y deberes recíprocos."),
q(35, "Cívica", "Es una clase de Ley que regula la estructura y funcionamiento de las entidades previstas en la Constitución Política del Estado; su aprobación requiere mayoría absoluta.",
  ops("Ley de reforma constitucional", "Ley ordinaria", "Ley orgánica", "Ley congresal", "Decretos Ley"), "c",
  "Art. 106 de la Constitución: las **leyes orgánicas** regulan la estructura y funcionamiento de las entidades del Estado y requieren más de la mitad del número legal de congresistas."),
q(36, "Cívica", "Es la norma jurídica suprema que rige la organización de un Estado, estableciendo: la autoridad, la forma de ejercicio de esa autoridad, límites de los órganos públicos, defendiendo los derechos y deberes de los ciudadanos.",
  ops("Ley de reforma constitucional", "las garantías constitucionales", "normas con rango constitucional", "Constitución Política del Perú", "normas con rango de Ley"), "d",
  "La norma suprema del Estado es la **Constitución Política del Perú**."),
q(37, "Sicología", "Es un proceso mental, que nos permite almacenar, retener y recuperar información sobre acontecimientos pasados.",
  ops("la percepción", "la atención", "la memoria", "la ilusión", "la imaginación"), "c",
  "La **memoria** codifica, almacena y recupera información."),
q(38, "Sicología", "Es una alteración del proceso perceptivo que crea una percepción errónea: pueden ser objetivas (ilusión óptica) o subjetivos (agentes emocionales).",
  ops("ilusión", "alucinación", "agnosia", "estímulo", "olvido"), "a",
  "La **ilusión** es una percepción distorsionada de un estímulo real; puede ser objetiva (ilusión óptica) o subjetiva (emociones). La alucinación no tiene estímulo real."),
q(39, "Sicología", "Pertenece a la escuela sicológica estadounidense, cuyo representante es: William James, su postulado se basa en que la sicología debería preocuparse por descubrir cómo funciona la conciencia para adaptarse a las exigencias del continuo cambio.",
  ops("Estructuralismo", "Reflexología", "Conductista", "Funcionalismo", "Cognitivismo"), "d",
  "William James fundó el **funcionalismo**: estudia para qué sirve la conciencia en la adaptación al medio."),
q(40, "Filosofía", "Relacione las disciplinas filosóficas con su respectivo campo de estudio. A. Axiología, B. Epistemología, C. Noseología — I. Relación de realidad y la persona cognoscente. II. La jerarquía de valores de una determinada sociedad. III. El método científico, sus alcances y limitaciones.",
  ops("AI - BII - CIII", "AIII - BII - CI", "AIII - BI - CII", "AI - BIII - CII", "AII - BIII - CI"), "e",
  "Axiología → valores (II); Epistemología → conocimiento científico (III); Gnoseología → relación sujeto-objeto (I). **AII - BIII - CI**."),
q(41, "Filosofía", "Los grandes problemas de la filosofía lo constituyeron «Dios», «la relación entre la fe y razón» y «los universales», la siguiente afirmación corresponde a la ________.",
  ops("Edad Antigua", "Edad Contemporánea", "Edad Moderna", "Edad Media", "Edad de los Metales"), "d",
  "Dios, fe-razón y la querella de los universales son temas de la filosofía medieval (escolástica): **Edad Media**."),
q(42, "Filosofía", "Es llamada como *ciencias de las esencias*, fundada por Husserl.",
  ops("la fenomenología", "el existencialismo", "el pragmatismo", "el materialismo", "el positivismo"), "a",
  "Edmund Husserl fundó la **fenomenología**, «ciencia de las esencias» (reducción eidética)."),
q(43, "Geografía", "El profesor señala a los estudiantes que Huancavelica está ubicada a 74° oeste. De lo que se deduce que está haciendo referencia a la ________.",
  ops("longitud", "latitud", "altitud", "proyección", "escala"), "a",
  "Este/oeste respecto al meridiano de Greenwich indica la **longitud**. (La latitud se expresa en norte/sur.)"),
q(44, "Geografía", "Fomentar la libre competencia, libertad de precios; son principios del modelo de desarrollo ________.",
  ops("postextrativista", "sin crecimiento", "multifactorial", "neoliberal", "tecnológico"), "d",
  "Libre mercado, libre competencia y libertad de precios son principios del modelo **neoliberal**."),
q(45, "Economía", "Respecto a las escuelas económicas, marque lo correcto.",
  ops("La balanza comercial positiva es planteamiento de los clásicos.", "La tesis de los fisiócratas es la teoría del valor objetivo.",
      "Los neoclásicos plantean la teoría del valor subjetivo.", "El producto neto, es un planteamiento Keynesiano.",
      "Los mercantilistas plantean el concepto de demanda efectiva."), "c",
  "Neoclásicos → valor **subjetivo** (utilidad marginal). Balanza positiva: mercantilistas; producto neto: fisiócratas; demanda efectiva: Keynes; valor objetivo: clásicos."),
q(46, "Economía", "Las necesidades son ________ del ________ y se satisfacen con ________.",
  ops("motor - proceso económico - bienes y servicios", "concurrentes - ser humano - servicios", "ilimitadas - Estado - recursos económicos",
      "sustituible - mercado - bienes de capital", "complementarias - acto económico - bienes de consumo"), "a",
  "Las necesidades son el **motor del proceso económico** y se satisfacen con **bienes y servicios**."),
q(47, "Economía", "Cuando el precio es determinado unilateralmente por el ofertante, el modelo de mercado se denomina ________.",
  ops("oligopolio", "competencia monopolística", "monopsonio", "monopolio", "cartel"), "d",
  "Un solo ofertante fija el precio: **monopolio**. (El monopsonio es un solo comprador.)"),
q(48, "Historia", "La historia por sí misma no puede dar cuenta de la cultura humana, por ello; tiene que recurrir a las (los) ________.",
  ops("fuentes históricas", "teorías históricas", "hechos históricos", "tiempos históricos", "ciencias auxiliares"), "e",
  "La historia se apoya en las **ciencias auxiliares** (arqueología, paleografía, numismática, etc.)."),
q(49, "Historia", "Respecto a las civilizaciones clásicas: A = Egipto, B = Grecia, C = Esparta.",
  ops("B estaba organizado en: atenienses, metecos y esclavos.", "C fue un Estado monárquico - religioso.", "A estaba organizado en polis.",
      "B usó adecuadamente la cuenca de Nilo.", "A educaba para ser buenos soldados."), "a",
  "En Grecia (Atenas) la sociedad se dividía en **ciudadanos atenienses, metecos y esclavos**. Las polis son griegas, el Nilo es de Egipto y la educación militar es espartana."),
q(50, "Historia", "Una de las instituciones del virreynato en América que tuvo como función administrar las ciudades fue la (el) ________.",
  ops("audiencia", "cabildo", "intendencia", "corregimiento", "encomienda"), "b",
  "El **cabildo** era el gobierno municipal de las ciudades coloniales."),
q(51, "Arte y Cultura", "La danza de las tijeras fue declarada patrimonio cultural inmaterial de la humanidad por la UNESCO el ________.",
  ops("16 de noviembre de 2011", "15 de noviembre de 2010", "26 de noviembre de 2010", "16 de noviembre de 2010", "16 de diciembre de 2010"), "d",
  "La UNESCO inscribió la danza de tijeras el **16 de noviembre de 2010** (Nairobi)."),
q(52, "Inglés", "Marca la oración que está mal escrita gramaticalmente en inglés.",
  ops("You are my best friend.", "Carlos is work in Lima.", "She's your mother.", "Marco's father is in Huancavelica.", "They are in the garden."), "b",
  "«Carlos is work» mezcla *to be* con un verbo en forma base. Lo correcto: *Carlos **works** in Lima* o *Carlos **is working** in Lima*."),
q(53, "Quechua", "Traduce al castellano la siguiente frase: *Illay, llaqtaykita kallpaspa wistu qina*.",
  ops("Regresa, muy pronto a tu pueblo.", "Corre a tu pueblo con el caballo.", "Viaja, a tu pueblo corriendo como el caballo.",
      "Ve a tu pueblo a comprar una yegua.", "Camina lentamente a tu pueblo a comprar un burro."), "c",
  "*Illay* = viaja; *llaqtaykita* = a tu pueblo; *kallpaspa* = corriendo; *qina* = como. → «Viaja a tu pueblo corriendo como el caballo»."),
q(54, "Educación Física", "La sigla FIFA es comúnmente asociada a la ________.",
  ops("Federación Internacional de Fútbol Asociación", "Fundación para la Investigación de Fútbol Americano", "Federación Intergubernamental de Fanáticos Asociados",
      "Federación Internacional de Fútbol Asociados", "Federación Internacional de Fútbol Atlético"), "a",
  "FIFA = *Fédération Internationale de Football Association*: **Federación Internacional de Fútbol Asociación**."),
q(55, "Educación para el Trabajo", "¿Cuál es el paso inmediatamente anterior a la ejecución del proyecto productivo?",
  ops("evaluación del proyecto", "control del proyecto", "planificación del proyecto", "determinación del proyecto", "diagnóstico del proyecto"), "c",
  "Fases: diagnóstico → **planificación** → ejecución → evaluación."),
enc(56, "Vocación Profesional", "¿Te pusiste a pensar un poco, a visualizar el camino que recorrerás para terminar tus estudios universitarios?"),
enc(57, "Vocación Profesional", "¿Pediste algún consejo a tus familiares o amigos más cercanos para que puedas elegir la carrera a la cual postulas?"),
enc(58, "Vocación Profesional", "¿Tus intereses predominantes tienen alguna relación con la carrera a la cual postulas?"),
enc(59, "Vocación Profesional", "¿Estás conforme con las horas que dedicas a tus estudios?"),
enc(60, "Vocación Profesional", "¿Piensas que la carrera que elegiste te dará grandes satisfacciones a nivel personal y profesional?"),
enc(61, "Valores Ético Morales", "¿Crees que Vanessa actuó de manera correcta al apoyar como voluntariado en el hospital de «El niño» y no en los eventos sociales de su familia?"),
enc(62, "Valores Ético Morales", "¿Apropiarse de algo que no te pertenece es correcto?"),
enc(63, "Valores Ético Morales", "¿Sueles no respetar las reglas y normas establecidas para salirte con la tuya e ir a las actividades que quieres?", FREC),
enc(64, "Valores Ético Morales", "¿Eres capaz de realizar espontáneamente manifestaciones de cariño, respeto y amor?", FREC),
enc(65, "Valores Ético Morales", "¿Soy capaz de pedir ayuda a cualquier persona, sin sentir que estoy mostrándome débil o vulnerable?"),
]
EXAM["preguntas"] = P
