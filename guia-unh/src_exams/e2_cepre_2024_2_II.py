import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import *

ALM, AC, TC, SIC = "Aptitud Lógico Matemática", "Aptitud Comunicativa", "Tecnologías Computacionales", "Sicotécnico"

EXAM = dict(id="cepre-2024-II-2", titulo="II Examen CEPRE Ciclo Regular 2024-II", tipo="CEPRE",
            fecha="Domingo 26 de noviembre", canal="B", fuente="Canal_B.pdf, págs. 7-12", orden=2)

CROPS = {
    "q11": (8, "R", (110, 1215, 640, 1500)),
    "q12": (9, "L", (130, 190, 600, 450)),
    "q13": (9, "L", (265, 490, 455, 630)),
    "q14": (9, "L", (140, 745, 600, 860)),
    "q15": (9, "L", (210, 985, 490, 1175)),
    "q16": (9, "L", (225, 1305, 425, 1515)),
    "q17": (9, "R", (220, 210, 480, 350)),
    "q18": (9, "R", (80, 465, 565, 560)),
    "q19": (9, "R", (90, 625, 600, 1015)),
    "q20": (9, "R", (90, 1045, 645, 1545)),
    "q25": (10, "L", (200, 1325, 480, 1500)),
    "q26": (10, "R", (160, 250, 540, 400)),
    "q45": (11, "R", (180, 1290, 500, 1505)),
    "q54": (12, "R", (260, 1040, 460, 1210)),
}

P = [
q(1, ALM, r"Liz y Ely van a comprar libros, Ely lleva S/ 210 más que Liz y gasta los $\frac23$ de su dinero, lo que es igual a los $\frac54$ del dinero que Liz llevó, ¿con cuánto dinero fue Ely?",
  ops("S/ 700", "S/ 480", "S/ 600", "S/ 500", "S/ 450"), "e",
  r"""Liz $=L$, Ely $=L+210$:
$$\tfrac23(L+210)=\tfrac54L\Rightarrow 8(L+210)=15L\Rightarrow L=240$$
Ely $=240+210=$ **S/ 450**."""),
q(2, ALM, "Si el largo de un rectángulo aumenta en 20% y el ancho disminuye en 20%, ¿cómo varía su área?",
  ops("disminuye en 3%", "aumenta en 6%", "aumenta en 5%", "disminuye en 4%", "disminuye en 8%"), "d",
  r"$A_f=(1{,}2)(0{,}8)A=0{,}96A$ → el área **disminuye en 4%**."),
q(3, ALM, "Se mezclan 56 kg de café de S/ 90 el kilogramo con café de S/ 72 y se obtiene café de S/ 80 el kilogramo, ¿cuántos kilogramos de café de S/ 72 se ha mezclado?",
  ops("70 kg", "60 kg", "50 kg", "77 kg", "74 kg"), "a",
  r"""Ganancia = pérdida respecto al precio medio:
$$56(90-80)=x(80-72)\Rightarrow 560=8x\Rightarrow x=70\text{ kg}$$"""),
q(4, ALM, "Determine, cuántas cifras se han utilizado en la enumeración de un libro de 2024 páginas.",
  ops("8980", "7980", "7000", "6989", "6000"), "d",
  r"""$1$–$9$: $9$ cifras; $10$–$99$: $90\cdot2=180$; $100$–$999$: $900\cdot3=2700$; $1000$–$2024$: $1025\cdot4=4100$.
$$9+180+2700+4100=6989$$
(Atajo: $(N+1)\cdot k-\underbrace{11\dots1}_{k}=2025\cdot4-1111=6989$.)"""),
q(5, AC, "Elija la alternativa cuya información no forma parte del tema desarrollado.",
  ops("Pero el estrés no es nada peligroso.", "Muchas personas actualmente sufren de estrés.", "La exposición de dicha reacción puede originar enfermedades, muchas veces crónicas y terminales.",
      "Las causas del estrés son factores principalmente emocionales.", "Se puede combatir el estrés realizando actividad física y síquica."), "a",
  "El texto trata del estrés como problema: quién lo sufre, sus consecuencias, causas y cómo combatirlo. La oración **a** contradice esa idea (dice que no es peligroso), así que se elimina."),
q(6, AC, "Las imágenes que se caracterizan de hacer uso de modelos, repeticiones y aclaraciones innecesarias se denominan ________.",
  ops("sencillez", "iconicidad", "simbólica", "polisemia", "redundancia"), "e",
  "Repetir o aclarar lo que ya se entiende es **redundancia**."),
q(7, AC, "Identifique la alternativa que presenta elipsis verbal.",
  ops("Carmen sabe cocinar, en cambio, María no.", "Es un médico sobresaliente.", "Luis tiene diez libros; Mario, cinco revistas.",
      "Liliana estuvo enferma, no pudo asistir.", "Ayer llegué tarde, tú también."), "c",
  "En «Mario, cinco revistas» se omite el verbo **tiene**, y la coma elíptica marca esa omisión."),
q(8, AC, "Texto: «La diferencia esencial entre la obra literaria y la obra informativa reside, no en su belleza formal, sino en su finalidad. La primera tiene un valor por sí misma; la segunda vale por su mayor o menor aproximación a la verdad objetiva. Leemos la obra literaria sabiendo que es un ente de fantasía, aunque su tema sea rigurosamente histórico, o corresponda a cosas de la realidad. Una novela como Átomo es, esencialmente, novela y no un tratado de física». Sobre el fragmento leído, señale el propósito del autor.",
  ops("Conocer la literatura como obra de arte.", "Destacar la belleza de la obra literaria.", "Mencionar el carácter fantástico de la obra literaria.",
      "Establecer una distinción entre la obra literaria y la obra informativa.", "Determinar la característica principal de la obra informativa."), "d",
  "Desde la primera oración el autor busca **diferenciar** la obra literaria de la informativa por su finalidad."),
q(9, AC, "En el texto leído (pregunta anterior) se afirma que ________.",
  ops("un texto literario puede referirse a hechos de la realidad concreta", "la belleza formal de un texto informativo se puede convertir en una obra de arte",
      "la mejor forma de enseñar es a través de la obra literaria", "las obras literarias poseen todo el mismo valor estético",
      "una obra literaria será mejor mientras más se aproxima a la verdad histórica"), "a",
  "El texto dice que la obra literaria puede tener un tema «rigurosamente histórico» o «corresponder a cosas de la realidad»."),
q(10, TC, "¿Qué significa el término Mbps?", ops("mega bits por sensor", "milibits por segundo", "megabits por sector", "megabits por segundo", "megabits por almacenaje"), "d",
  "Mbps = **megabits por segundo**: es la unidad de velocidad de transmisión de datos."),
q(11, SIC, "¿A qué cubo corresponde la siguiente figura?", FIG, "c",
  r"""En el desarrollo, las caras opuestas son: estrella–estrella (columna central), estrella–estrella (fila: 2.ª y 4.ª) y triángulo–triángulo.
Un cubo armado muestra 3 caras, una de cada par opuesto: **un triángulo y dos estrellas**.
- a) tres estrellas ✗ (dos tendrían que ser opuestas). - b) y d) muestran dos triángulos o una disposición imposible ✗.
- e) muestra una cara vacía ✗. La única posible es **c**.""", "q11"),
q(12, SIC, "¿A qué cubo corresponde la siguiente figura?", FIG, "a",
  r"""Pares opuestos del desarrollo: ○ fino–△, ○ grueso–●, □–◎.
c) muestra ○grueso y ● (son opuestas) ✗; e) muestra △ y ○ fino (son opuestas) ✗.
Al armar el cubo con ○ fino al frente: arriba □, abajo ◎, derecha ○ grueso, atrás △, izquierda ●.
- b) con □ al frente, a su derecha queda △, no ○ ✗.
- d) con ○ grueso al frente, a su derecha queda □, no ◎ ✗.
- a) con ◎ arriba y ● al frente, a la derecha queda △ ✓.""", "q12"),
q(13, SIC, "En el siguiente gráfico, ¿cuántos cuadriláteros existen?", ops("38", "42", "40", "41", "39"), "e",
  r"""- Rectángulos solo en la fila 1: $\binom52=10$; solo en la fila 3: $10$.
- Rectángulos que tocan la fila central (solo con las 3 verticales interiores): $3\times 4=12$ (fila 2; filas 1-2; 2-3; 1-3).
- Trapecios con una diagonal: $2+2$, más el trapecio grande con ambas diagonales: $1$.
- Cuadriláteros formados por un cuadrado de la fila 1 con el triángulo de abajo: $2$.
$$10+10+12+5+2=39$$""", "q13"),
q(14, SIC, "La menor longitud que debe recorrer la punta de un lápiz, sin levantar el lápiz del papel para realizar el dibujo es:",
  ops("74 cm", "72 cm", "75 cm", "61 cm", "78 cm"), "c",
  r"""Longitud del dibujo: horizontales $2\cdot12=24$; verticales $4\cdot3=12$; diagonales $6\cdot5=30$ (porque $\sqrt{3^2+4^2}=5$). Total $66$ cm.
Vértices impares: las 4 esquinas y los 4 puntos intermedios de arriba y abajo → 8 impares.
Hay que repetir $\frac{8-2}{2}=3$ trazos mínimos de $3$ cm: $66+9=75$ cm.""", "q14"),
q(15, SIC, "En la figura, ¿cuántos cubitos como mínimo se deben agregar para completar un cubo compacto?",
  ops("108", "100", "115", "112", "110"), "d",
  r"""Cubitos existentes: fila delantera $2+1+3+1+1=8$; columna del medio a la derecha $2$; columna del fondo a la derecha $3$. Total $13$.
La mayor dimensión es 5 (el largo), así que el cubo compacto es $5^3=125$.
$$125-13=112$$""", "q15"),
q(16, SIC, "En la figura, se tiene una sucesión de cubos iguales, ¿cuántas caras del cubo 4 están en contacto con las demás?",
  ops("4", "3", "2", "1", "5"), "a",
  r"""La numeración va por pares (adelante y atrás): 1-2 arriba; 3-4 en el 2.º nivel izquierdo; 5-6 abajo a la izquierda; 7-8 en el 2.º nivel derecho; 9-10 abajo a la derecha; 11.
El cubo 4 está detrás del 3: toca al **3** (adelante), al **1** (arriba), al **6** (abajo) y al **8** (derecha). Son **4 caras**.""", "q16"),
q(17, SIC, "Halle el número total de segmentos en la figura.", ops("90", "96", "100", "60", "120"), "b",
  r"""Son 12 rectas. Cada lado de la estrella grande tiene 5 puntos → $\binom52=10$ segmentos; $6\times10=60$.
Cada lado de la estrella interior tiene 4 puntos → $\binom42=6$; $6\times 6=36$.
$$60+36=96$$""", "q17"),
q(18, SIC, "Si a la rueda 1 se le mueve como indica la flecha, ¿cuántas ruedas se mueven en sentido horario?", ops("15", "16", "17", "18", "14"), "b",
  r"""Fajas cruzadas y engranajes en contacto **invierten** el sentido de giro. Como cada conexión invierte el giro, las ruedas impares giran como la 1 (horario).
Impares de 1 a 31: $\frac{31+1}{2}=16$.""", "q18"),
q(19, SIC, "Según el diagrama, calcule el resultado de aplicar L y luego R a la figura dada.", FIG, "e",
  r"""- **R** reduce el tamaño (○ grande → ○ pequeño).
- **J** junta la forma de una figura con el relleno de la otra (△ grande sin relleno), y luego R la reduce (△ pequeño).
- **L** convierte la figura en un cuadrado sombreado más pequeño.
Círculo sombreado → L → cuadrado sombreado pequeño → R → cuadrado sombreado **más pequeño**: alternativa e.""", "q19"),
q(20, SIC, "Según el esquema lógico, calcule el resultado.", FIG, "b",
  r"""- **#** agranda la figura de arriba (▲ pequeño → ▲ grande sombreado).
- **S** (zigzag) quita el sombreado (■ → □ ; ▲ → △).
■ pequeño → # → ■ grande → S → **□ grande sin sombrear** (alternativa b).""", "q20"),
q(21, "Aritmética", "En una fiesta se observa que el número de varones y el número de mujeres están en relación de 7 a 6. Además, los varones que bailan y las mujeres que no bailan son entre sí como 3 es a 5. Si 76 varones no bailan, ¿cuántas personas están bailando?",
  ops("81", "48", "64", "52", "72"), "e",
  r"""$V=7k$, $M=6k$. Si $b$ parejas bailan, las mujeres que no bailan son $\frac53b$:
$$b+\tfrac53b=6k\Rightarrow b=\tfrac94k$$
Varones que no bailan: $7k-\frac94k=\frac{19}{4}k=76\Rightarrow k=16$, $b=36$ parejas → **72 personas**."""),
q(22, "Aritmética", r"Si: $\mathrm{MCD}(\overline{a(2a)};\overline{(a-1)0})=6$ y $\mathrm{MCM}(\overline{a(2a)};\overline{(a-1)0})=240$, determine $a^2$.",
  ops("16", "25", "36", "49", "64"), "a",
  r"""$\text{MCD}\cdot\text{MCM}=A\cdot B$:
$$6\cdot240=(12a)\cdot10(a-1)\Rightarrow a(a-1)=12\Rightarrow a=4$$
Comprobación: 48 y 30 → MCD 6, MCM 240 ✓. Entonces $a^2=16$."""),
q(23, "Álgebra", r"Dada las matrices $U=\begin{bmatrix}1&4\\0&3\end{bmatrix}$; $N=\begin{bmatrix}-1&0\\1&2\end{bmatrix}$; $H=\begin{bmatrix}2&1\\-1&0\end{bmatrix}$, calcule: $3U-2N+H$.",
  ops(r"$\begin{bmatrix}7&14\\-2&5\end{bmatrix}$", r"$\begin{bmatrix}6&13\\-3&5\end{bmatrix}$", r"$\begin{bmatrix}8&12\\-4&6\end{bmatrix}$",
      r"$\begin{bmatrix}7&13\\-3&5\end{bmatrix}$", r"$\begin{bmatrix}5&12\\-3&5\end{bmatrix}$"), "d",
  r"""$$3U=\begin{bmatrix}3&12\\0&9\end{bmatrix},\;-2N=\begin{bmatrix}2&0\\-2&-4\end{bmatrix}$$
$$3U-2N+H=\begin{bmatrix}3+2+2&12+0+1\\0-2-1&9-4+0\end{bmatrix}=\begin{bmatrix}7&13\\-3&5\end{bmatrix}$$"""),
q(24, "Álgebra", r"Si: $\log_{12}3=b$, halle $\log_{12}8$ en términos de $b$.",
  ops(r"$\frac23(b-1)$", r"$\frac{1+b}{2}$", r"$\frac32(1-b)$", r"$5b+1$", r"$\frac23b+1$"), "c",
  r"""$\log_{12}4=1-\log_{12}3=1-b\Rightarrow \log_{12}2=\frac{1-b}{2}$
$$\log_{12}8=3\log_{12}2=\tfrac32(1-b)$$"""),
q(25, "Geometría", r"En la figura, $\overline{AE}\parallel\overline{BF}\parallel\overline{CG}\parallel\overline{DH}$ y $\overline{CD}=\overline{EF}$, además $AB=3$, $BC=5$, $FG=10$ y $GH=x$, halle el valor de «x».",
  ops("12", "14", "16", "18", "20"), "a",
  r"""Teorema de Thales: $\frac{AB}{BC}=\frac{EF}{FG}\Rightarrow\frac35=\frac{EF}{10}\Rightarrow EF=6=CD$.
$$\frac{BC}{CD}=\frac{FG}{GH}\Rightarrow \frac56=\frac{10}{x}\Rightarrow x=12$$""", "q25"),
q(26, "Geometría", r"En el gráfico mostrado, calcule el valor de $\overline{PB}=x$ si se sabe que: $AB=5$, $BC=7$ y $AC=8$.",
  ops(r"$\frac54\sqrt2$", r"$\frac52\sqrt2$", r"$\frac52\sqrt3$", r"$\frac53\sqrt3$", r"$\frac56\sqrt3$"), "c",
  r"""Ley de cosenos en A: $\cos A=\dfrac{5^2+8^2-7^2}{2\cdot5\cdot8}=\dfrac{40}{80}=\dfrac12\Rightarrow A=60^\circ$.
$$x=PB=5\sin60^\circ=\tfrac52\sqrt3$$""", "q26"),
q(27, "Estadística y Probabilidades", "¿Cuál es la probabilidad de que gane un atleta los 200 m planos, si en el primer grupo corren 15 y en el segundo grupo corren 20?",
  ops("0,22%", "0,33%", "0,44%", "0,55%", "0,66%"), "b",
  r"""Para ganar debe vencer en ambos grupos (sucesos independientes):
$$P=\frac1{15}\cdot\frac1{20}=\frac1{300}\approx0{,}33\%$$"""),
q(28, "Literatura", "¿En qué corriente literaria se ubica José María Eguren?", ops("Expresionismo", "Impresionismo", "Realismo", "Idealismo", "Simbolismo"), "e",
  "Eguren (*Simbólicas*, 1911) es el gran poeta del **simbolismo** peruano."),
q(29, "Literatura", "Identifique el tema central de Fuenteovejuna de Lope de Vega.",
  ops("el poder monárquico", "la guerra santa", "el honor villano", "el nacionalismo español", "el amor pastoril"), "c",
  "El pueblo de Fuenteovejuna se rebela contra el Comendador que ultraja su dignidad: el tema es el **honor villano** (la honra de los campesinos)."),
q(30, "Literatura", "El poema del Mio Cid constituye ________ cuyo estilo presenta un carácter ________.",
  ops("una hagiografía - histórico", "un poema épico - nacionalista", "un cantar de gesta - fantástico", "una crónica - fantasioso", "una epopeya - mitológico"), "b",
  "El *Cantar de Mio Cid* es un poema **épico** (cantar de gesta) realista que exalta al héroe castellano: carácter **nacionalista**. No es fantástico."),
q(31, "Lenguaje", "Las palabras se derivan con la adición de morfemas gramaticales derivativos al lexema a fin de mantener o cambiar de clase a la palabra base. Marque la alternativa que presenta solo derivaciones. I. ciempiés, mesero, ojinegro, sacacorchos · II. casita, papelera, carcelero, niñez · III. ropavejero, frialdad, bellísimo, babero · IV. rompeolas, cortaúñas, lavaplatos, pelirroja",
  ops("I y IV", "I y III", "II y IV", "III y IV", "II y III"), "e",
  "I y IV tienen compuestos (ciempiés, ojinegro, rompeolas, pelirroja…). II son todas derivadas; en III, frialdad, bellísimo y babero son derivadas y ropavejero es parasintética (también lleva sufijo derivativo). Respuesta: **II y III**."),
q(32, "Lenguaje", "Identifique el sustantivo.", ops("amabilidad", "insondable", "hazmerreír", "universal", "claroscuro"), "c",
  "**Hazmerreír** es un sustantivo compuesto («el hazmerreír»). Insondable y universal son adjetivos. *Nota: amabilidad y claroscuro también son sustantivos; la clave original apunta a hazmerreír como sustantivo compuesto por oración.*"),
q(33, "Lenguaje", "Señale la estructura correcta de la siguiente oración: «La tarde otorga un bello crepúsculo a los ciudadanos».",
  ops("MD - NS - NP - OD - OI", "MD - NS - NP - OD - OI", "NS - NP - OD - CC", "MI - NS - NP - CC", "NS - NP - CM - OD"), "a",
  "*La* (MD) *tarde* (NS) *otorga* (NP) *un bello crepúsculo* (OD) *a los ciudadanos* (OI). (En la prueba original, a y b están escritas igual.)"),
q(34, "Cívica", "Según la Constitución Política del Perú, el artículo 43° establece la forma de Estado y de gobierno, cuáles son verdaderas (V) y falsas (F). a. Es democrática, social, independiente y soberana. b. El Estado es uno e indivisible. c. Su gobierno es federado, descentralizado y se organiza según el principio de autoridad.",
  ops("V - V - F", "V - V - V", "V - F - F", "F - F - F", "F - V - V"), "a",
  "Art. 43: el gobierno es **unitario**, representativo y descentralizado, y se organiza según la **separación de poderes**. Entonces c es falsa: **VVF**."),
q(35, "Cívica", "________ aprueba el ingreso de tropas extranjeras en el territorio peruano, siempre que no afecte la soberanía nacional.",
  ops("Los decretos Ley", "El poder Legislativo", "Los decretos legislativos", "El poder Judicial", "El poder Ejecutivo"), "b",
  "Art. 102, inc. 8: es atribución del **Congreso** (Poder Legislativo)."),
q(36, "Cívica", "Conceder indultos y conmutar penas, son gracias presidenciales que son otorgadas por el ________.",
  ops("presidente del Consejo de Ministros", "ministro del Interior", "jefe del poder Judicial", "jefe de Estado", "presidente del Sistema de Defensa Nacional"), "d",
  "Art. 118, inc. 21: el **Presidente de la República** (jefe de Estado) concede indultos y conmuta penas."),
q(37, "Sicología", "Es un proceso reflexivo, mediante el cual, la persona toma conciencia de sus cualidades y defectos, en percibirse integralmente de forma realista.",
  ops("la personalidad", "la motivación", "la constancia", "la seguridad anímica", "el autoconocimiento"), "e", "Conocer las propias cualidades y defectos es el **autoconocimiento**."),
q(38, "Sicología", "Son periodos de tristeza profunda, falta de interés en actividades que antes gozaba. La afirmación hace referencia a un desajuste de la personalidad.",
  ops("conflicto.", "depresión.", "estrés.", "frustración.", "rechazo."), "b", "Tristeza profunda y pérdida de interés (anhedonia) son síntomas de la **depresión**."),
q(39, "Sicología", "________ es la capacidad de superar las adversidades y salir adelante de forma social y aceptable.",
  ops("La personalidad", "Las motivaciones", "Las aptitudes", "La resiliencia", "El ego"), "d", "La **resiliencia** es la capacidad de sobreponerse a la adversidad."),
q(40, "Filosofía", "El/la ________ considera que el valor de las ideas no reside en «alcanzar la verdad» o «representar fielmente a las cosas», si no en solucionar problemas.",
  ops("fenomenología", "existencialismo", "pragmatismo", "naturalismo", "simbolismo"), "c",
  "Para el **pragmatismo** (Peirce, James, Dewey) una idea vale por su utilidad práctica."),
q(41, "Filosofía", "Correlacione los diferentes niveles del conocimiento. I. Espontáneo · II. Científico · III. Filosófico · IV. Teológico — A. Solo sé que no sé nada. B. Existe una guerra entre Ucrania y Rusia. C. El personal militar y la tecnología de Ucrania son inferiores a la de Rusia. D. Jesucristo es el hijo de Dios Padre.",
  ops("I B, II C, III A, IV D", "I B, II C, III D, IV A", "I B, II A, III C, IV D", "I A, II B, III C, IV D", "I C, II A, III B, IV D"), "a",
  "Espontáneo: dato cotidiano (B). Científico: comparación verificable (C). Filosófico: Sócrates (A). Teológico: fe (D)."),
q(42, "Filosofía", "El saber científico se distingue del saber común porque ________.",
  ops("no se ciñe a una metodología", "sigue una metodología para llegar a la verdad", "las verdades son encontradas como relativas, no demostradas",
      "las verdades son experiencias ganadas", "no es objetivo a la realidad"), "b", "El conocimiento científico es **metódico**, sistemático y verificable."),
q(43, "Geografía", "Las familias de la costa norte del Perú, fueron afectadas materialmente por el fenómeno del Niño. Entonces Tumbes y Piura estuvieron en ________ y la gestión del INDECI fue ________.",
  ops("peligro - prospectiva", "riesgo - correctiva", "emergencia - asociativa", "desastre - reactiva", "vulnerabilidad - comunal"), "d",
  "Si el daño ya ocurrió es un **desastre**; la respuesta ante el daño producido es la gestión **reactiva**."),
q(44, "Geografía", "Si queremos saber la cantidad de habitantes por km² en Huancavelica, debemos apelar al concepto de población ________.",
  ops("estructural", "regresiva", "absoluta", "de hecho", "relativa"), "e",
  r"Habitantes/km² es la densidad poblacional: población **relativa**. (La absoluta es el total de habitantes.)"),
q(45, "Economía", "El gráfico representa a la ________.", ops("ley de la oferta", "ley del equilibrio", "ley de la oferta y demanda", "ley de la demanda", "ley del crecimiento"), "d",
  "La curva tiene pendiente negativa: si el precio baja, la cantidad demandada sube. Es la **ley de la demanda**.", "q45"),
q(46, "Economía", "Las criptomonedas no cumplen con las siguientes características que presenta tradicionalmente el dinero.",
  ops("durabilidad, homogeneidad y elasticidad", "fácil transporte, divisibilidad, estabilidad", "poder adquisitivo, estabilidad, transportabilidad",
      "divisibilidad, elasticidad, estabilidad", "homogeneidad, divisibilidad, estabilidad"), "e",
  "Las criptomonedas son muy **volátiles** (no son estables) y no tienen respaldo físico homogéneo. La clave del examen es **e**. *(Clave por verificar: la pregunta es discutible.)*"),
q(47, "Economía", "En el comercio internacional, si el tipo de cambio sube; ________.",
  ops("la moneda nacional no sufre cambios", "la moneda extranjera se devalúa", "la moneda nacional se deprecia", "la moneda extranjera se devalúa", "la moneda nacional se deprecia"), "c",
  "Si sube el tipo de cambio (más soles por dólar), la **moneda nacional se deprecia**. (En la prueba, c y e dicen lo mismo.)"),
q(48, "Historia", "Sean los siguientes hechos históricos: A. La Revolución Francesa · B. La Independencia de Estados Unidos · C. La Emancipación de América. Marque lo correcto.",
  ops("Una de las causas de A fue la bancarrota fiscal por el despilfarro de la nobleza.", "La consecuencia de C fue el afianzamiento en el poder de la burguesía.",
      "A fue un movimiento separatista promovido por la burguesía.", "B fue un fenómeno económico producto del comercio capitalista.",
      "A, B y C tienen en común la toma del poder por la nobleza."), "a",
  "La crisis fiscal de Francia (gastos de la corte y la nobleza, deudas de guerra) fue una de las causas de la **Revolución Francesa**. El movimiento separatista fue B, no A."),
q(49, "Historia", "Respecto a la Primera Guerra Mundial, marque lo incorrecto.",
  ops("En la «guerra de movimientos», Alemania invade Bélgica.", "En el frente oriental, Alemania enfrenta al imperio Austro - Húngaro.",
      "En la «guerra de posiciones», los franceses desgastan a los alemanes.", "El ingreso de Estados Unidos fue determinante para la rendición alemana.",
      "En la primera y segunda batalla de Marne, fue derrotado Alemania."), "b",
  "Alemania y Austria-Hungría eran **aliados** (Potencias Centrales). En el frente oriental Alemania enfrentó a **Rusia**."),
q(50, "Historia", "En el primer gobierno de Alan García Pérez, se desarrolló una política económica ________, un indicador de ello fue el ________.",
  ops("liberal - control de precios y los subsidios", "mercantilista - enfrentamiento con el capital internacional", "liberal - reemplazo del sol de oro por el inti",
      "estatista - proteccionismo a la industria nacional", "neoliberal - estatismo de la banca"), "d",
  "El gobierno de 1985-1990 aplicó una política **heterodoxa y estatista**, con protección a la industria nacional (y el intento de estatizar la banca en 1987). No fue liberal ni neoliberal."),
q(51, "Arte y Cultura", "¿Cuál es el propósito principal de la fiesta del Inti Raymi en Cusco?",
  ops("Rescatar y revalorar el valor sociocultural del pasado incaico.", "Rescatar la lengua aborigen de los incas que está en extinción.", "Impulsar la cosmovisión andina.",
      "Promover la literatura incaica.", "Socializar la costumbre del agro."), "a",
  "La escenificación del Inti Raymi (desde 1944) busca **revalorar el legado sociocultural incaico**."),
q(52, "Inglés", "En tiempo pasado la traducción de la oración «Yo escribí una carta» es:",
  ops("I write did a letter.", "I write a letter.", "I wrote a letter.", "I writen a letter.", "I writes a letter."), "c",
  "*Write* es irregular: su pasado simple es **wrote** → *I wrote a letter.*"),
q(53, "Quechua", "*Chairaqmi, chairaqmi chayaikamuchkani wairallawan, mayullawan parischakuikuspa*. En castellano quiere decir:",
  ops("Me emparejé con el río y con el viento.", "Recién, recién estoy llegando con el viento y el río emparejándome.", "Recién estoy llegando, gritando como el viento y el río.",
      "Estoy, estoy llegando con el río y el viento gritando.", "Recién, recién voy llegando con el río y el viento abrazados"), "b",
  "*Chayraqmi* = recién; *chayaykamuchkani* = estoy llegando; *wayrallawan* = con el viento; *mayullawan* = con el río; *parischakuykuspa* = emparejándome."),
q(54, "Educación Física", "En el baloncesto, la siguiente figura representa una falta ________.", ops("técnica", "personal", "de bloqueo", "triple", "doble"), "a",
  "El árbitro forma una **«T»** con las manos: es la señal de **falta técnica**. (El bloqueo se indica con las manos en la cadera.)", "q54"),
q(55, "Educación para el Trabajo", "¿Cuál de las siguientes alternativas corresponde a la definición de marketing estratégico?",
  ops("Son estrategias para equilibrar la demanda de la oferta.", "Es el conjunto de métodos que se aplican para que el producto sea de buena calidad.",
      "Son técnicas que se aplican para obtener un producto innovador.", "Es el conjunto de procedimientos que permiten que el diseño preliminar del producto sea atractivo para los clientes.",
      "Es el conjunto de estrategias que se orienta a retener a los clientes y construir fidelidad."), "e",
  "El marketing estratégico define a largo plazo cómo **captar, retener y fidelizar** a los clientes. *(Clave por verificar.)*"),
]
EXAM["preguntas"] = P
