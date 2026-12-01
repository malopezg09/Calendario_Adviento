import streamlit as st
import base64
from pathlib import Path
from datetime import date, datetime
from zoneinfo import ZoneInfo


# ==================================================


st.set_page_config(
    page_title="24 DÍAS",
    layout="centered"
)


# ==================================================

carpeta = Path(__file__).parent
imagenes = list(carpeta.glob("Fondo.*"))

fondo = "background-color: #142A21;"

if imagenes:

    imagen = imagenes[0]
    extension = imagen.suffix.lower()

    tipos = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp"
    }

    tipo = tipos.get(extension)

    if tipo:

        with open(imagen, "rb") as archivo:
            imagen_base64 = base64.b64encode(
                archivo.read()
            ).decode()

        fondo = f"""
        background-image:
            linear-gradient(
                rgba(20, 42, 33, 0.72),
                rgba(20, 42, 33, 0.72)
            ),
            url("data:{tipo};base64,{imagen_base64}");
        """


# ==================================================

st.markdown(f"""
<style>

/* FONDO */

.stApp {{
    {fondo}
    background-repeat: repeat;
    background-size: 500px auto;
    background-attachment: fixed;
}}

/* TEXTOS */

h1, h2, h3, p, label {{
    color: #F1E8D5 !important;
}}

.main-title {{
    font-family: Georgia, serif;
    font-size: 58px !important;
    text-align: center;
    color: #E8D2A5 !important;
    letter-spacing: 3px;
}}

.subtitle {{
    font-family: Georgia, serif;
    text-align: center;
    color: #C9A96A !important;
    font-size: 18px;
    letter-spacing: 2px;
}}

.message {{
    font-family: Georgia, serif;
    text-align: center;
    color: #E8E0D2 !important;
    font-size: 17px;
    line-height: 1.8;
}}

.ornament {{
    text-align: center;
    color: #C9A96A !important;
    font-size: 20px;
    letter-spacing: 5px;
}}

.welcome {{
    padding-top: 45px;
    padding-bottom: 20px;
}}

.divider {{
    color: #C9A96A !important;
    text-align: center;
    font-size: 20px;
    margin: 20px 0;
}}

/* CAMPO DE NOMBRE */

div[data-testid="stTextInput"] {{
    max-width: 450px;
    margin-left: auto;
    margin-right: auto;
}}

div[data-testid="stTextInput"] label {{
    color: #E8D5AE !important;
    text-align: center;
    width: 100%;
    font-family: Georgia, serif;
}}

div[data-testid="stTextInput"] input {{
    background-color: #E8DCC6 !important;
    color: #24382C !important;
    border: 1px solid #C9A96A !important;
    border-radius: 12px !important;
    height: 48px;
    text-align: center;
}}

/* BOTONES */

div[data-testid="stButton"] button {{
    background-color: #641E28 !important;
    color: #F5E8D3 !important;
    border: 1px solid #C9A96A !important;
    border-radius: 12px !important;
    min-height: 45px;
    font-family: Georgia, serif;
    font-size: 16px;
    transition: 0.3s;
}}

div[data-testid="stButton"] button:hover {{
    background-color: #842D38 !important;
    color: #FFF2DF !important;
    border: 1px solid #E8D5AE !important;
}}

/* DÍAS BLOQUEADOS */

div[data-testid="stButton"] button:disabled {{
    background-color: #26382F !important;
    color: #A7A092 !important;
    border: 1px solid #55594D !important;
    opacity: 0.75;
}}

/* MENSAJES */

div[data-testid="stAlert"] {{
    border-radius: 10px;
    text-align: center;
}}

/* OCULTAR ELEMENTOS */

#MainMenu {{
    visibility: hidden;
}}

footer {{
    visibility: hidden;
}}

</style>
""", unsafe_allow_html=True)


# ================================================

fecha_actual = datetime.now(
    ZoneInfo("America/Guatemala")
).date()


# ==================================================

if "pantalla" not in st.session_state:
    st.session_state.pantalla = "inicio"

if "nombre" not in st.session_state:
    st.session_state.nombre = ""

if "dia_seleccionado" not in st.session_state:
    st.session_state.dia_seleccionado = 0


# ==================================================


if st.session_state.pantalla == "inicio":

    st.html("""
    <div class="welcome">

        <p class="ornament">✦ ────────── ✦</p>

        <h1 class="main-title">24 DÍAS</h1>

        <p class="subtitle">
            24 días · 24 sorpresas
        </p>

        <br>

        <p class="message">
            Amouour, este es un intento de calendario de adviento.<br>
            Está lleno de sorpresas que espero te gusten y<br>
            disfrutes.
        </p>

        <p class="divider">✧ ────────── ✧</p>

    </div>
    """)

    columna1, columna2, columna3 = st.columns([1, 2, 1])

    with columna2:

        nombre = st.text_input(
            "Escribe tu nombre (para saber que eres tú)",
            placeholder="Escribe tu nombre aquí",
            key="entrada_nombre"
        )

    st.write("")

    columna1, columna2, columna3 = st.columns([1.5, 1, 1.5])

    with columna2:

        entrar = st.button(
            "Entrar",
            use_container_width=True
        )

    if entrar:

        if nombre.strip().lower() == "antonio":

            st.session_state.nombre = nombre.strip()
            st.session_state.pantalla = "bienvenida"
            st.rerun()

        else:

            st.warning(
                "mmmmm o lo escribiste mal o no eres la persona correcta"
            )


# ==================================================


elif st.session_state.pantalla == "bienvenida":

    st.html("""
    <div class="welcome">

        <p class="ornament">✦ ────────── ✦</p>

        <h1 class="main-title">¡Ciaoo, Amor!</h1>

        <p class="subtitle">
            El calendario funciona así:
        </p>

        <br>

        <p class="message">
            Cada día se desbloqueará la sorpresa correspondiente<br>
            al día, hasta llegar al día 24 (casi navidad).<br>
            Es para que recibas un regalito cada día.
        </p>

        <p class="divider">✧ ────────── ✧</p>

    </div>
    """)

    st.write("")

    columna1, columna2, columna3 = st.columns([1.5, 1, 1.5])

    with columna2:

        continuar = st.button(
            "Ir a calendario",
            use_container_width=True
        )

    if continuar:

        st.session_state.pantalla = "calendario"
        st.rerun()


# ==================================================


elif st.session_state.pantalla == "calendario":

    st.html("""
    <div class="welcome">

        <p class="ornament">✦ ────────── ✦</p>

        <h1 class="main-title">Diciembre</h1>

        <p class="subtitle">
            Espero te guste
        </p>

        <p class="message">
            Cada día guarda una sorpresa.<br>
            Abre la correspondiente a la fecha de hoy.
        </p>

        <p class="divider">✧ ────────── ✧</p>

    </div>
    """)

    # Distribuir los 24 días en 4 columnas

    for fila in range(6):

        columnas = st.columns(4)

        for columna in range(4):

            dia = fila * 4 + columna + 1

            fecha_dia = date(2026, 12, dia)

            disponible = True

            with columnas[columna]:

                if disponible:

                    if st.button(
                        f"DÍA {dia:02d}",
                        key=f"dia_{dia}",
                        use_container_width=True
                    ):

                        st.session_state.dia_seleccionado = dia
                        st.session_state.pantalla = "dia"
                        st.rerun()

                else:

                    st.button(
                        f"DÍA {dia:02d}",
                        key=f"bloqueado_{dia}",
                        disabled=True,
                        use_container_width=True
                    )


# ==================================================


elif st.session_state.pantalla == "dia":

    dia = st.session_state.dia_seleccionado

    st.html(f"""
    <div class="welcome">

        <p class="ornament">✦ ────────── ✦</p>

        <h1 class="main-title">Día {dia}</h1>

        <p class="subtitle">
            Diciembre de 2026
        </p>

        <p class="divider">✧ ────────── ✧</p>

    </div>
    """)

    # CONTENIDO DE LOS DÍAS

    base = Path(__file__).parent


    # =========================
    # DÍA 1 - CARTA
    # =========================

    if dia == 1:

        st.markdown("### Una carta para ti")

        st.markdown(
            "Nunca olvides que te amo con todo mi corazón"
        )

        if st.button("Abrir mi carta", key="abrir_carta"):

            cartas = list(base.glob("Carta_Dia1.*"))

            if cartas:
                st.image(str(cartas[0]), use_container_width=True)
            else:
                st.warning(
                    "No encontré la carta. "
                    "Revisa el nombre del archivo."
                )


    # =========================
    # DÍA 2 - CAJITA DE PALABRAS
    # =========================

    elif dia == 2:

        st.markdown("### Una cajita de palabras")

        st.markdown(
            "Elige una de las pequeñas cosas que guardé para ti."
        )

        if st.button("Una palabra que me recuerda a ti", key="palabra1"):
            st.info("Café")

        if st.button("Algo que admiro de ti", key="palabra2"):
            st.info("Tu entusiasmo para seguir adelante y alcanzar tus metas")

        if st.button("Algo que me haces sentir", key="palabra3"):
            st.info("Confianza")

        if st.button("Un pequeño secreto", key="palabra4"):
            st.info("Mi secreto es que... no puedo vivir sin ti, eres la parte más esencial de mi vida.")


    # =========================
    # DÍA 3 - MÚSICA
    # =========================

    elif dia == 3:

        st.markdown("### Cinco canciones")

        st.markdown(
            "Son las canciones que me recuerdan a ti"
        )
        nombres_canciones = [
            "Si no te tengo a ti - Hombres G",
            "Te quiero - Hombres G",
            "Every breath you take - The police",
            "Can't take my eyes off you - Frankie Valli",
            "Actus Tragicus - Johann Sebastian Bach"
            ]

        for numero in range(1, 6):
            canciones = list(base.glob(f"Canción_{numero}.*"))

            st.markdown(f"### {nombres_canciones[numero - 1]}")

            archivos = list(
                base.glob(f"Canción_{numero}.*")
            )

            if canciones:
                st.audio(canciones[0])
            else:
                st.warning(
                    f"No encontré el archivo Canción_{numero}"
                )


    # =========================
    # DÍA 4 - MINI QUIZ
    # =========================

    elif dia == 4:

        st.markdown("### ¿Cuánto me conoces?")

        st.markdown(
            "Responde estas cinco preguntas."
        )

        preguntas = [
            {
                "pregunta": "¿Cuál es mi color favorito?",
                "opciones": ["Verde", "Negro", "Celeste"],
                "correcta": "Verde"
            },
            {
                "pregunta": "¿Con qué tengo una relación de amor-odio?",
                "opciones": ["Con el violín", "Con los rompecabezas", "Con las clases"],
                "correcta": "Con el violín"
            },
            {
                "pregunta": "¿Cuándo es mi cumpleaños?",
                "opciones": ["10/03", "11/03", "12/03"],
                "correcta": "11/03"
            },
            {
                "pregunta": "¿Qué lugar me gustaría visitar?",
                "opciones": ["Japón", "Grecia", "Volver a Italia"],
                "correcta": "Volver a Italia"
            },
            {
                "pregunta": "¿Qué prefiero hacer en mi tiempo libre?",
                "opciones": ["Dormir", "Estar contigo", "Ver tele"],
                "correcta": "Estar contigo"
            }
        ]

        respuestas = []

        for i, pregunta in enumerate(preguntas):

            respuesta = st.radio(
                pregunta["pregunta"],
                pregunta["opciones"],
                key=f"quiz_{i}",
                index=None
            )

            respuestas.append(respuesta)

        if st.button("Comprobar respuestas", key="comprobar_quiz"):

            if None in respuestas:

                st.warning(
                    "Debes responder todas las preguntas."
                )

            else:

                puntos = 0

                for i, pregunta in enumerate(preguntas):

                    if respuestas[i] == pregunta["correcta"]:
                        puntos += 1

                st.markdown("---")

                st.markdown("### Resultado")

                st.write(f"Obtuviste {puntos} de 5 puntos.")

                if puntos == 5:
                    st.success("WUWUWUWU TE AMOOOO")

                elif puntos >= 3:
                    st.success("MMMM QUE PASÓ AHÍ")

                else:
                    st.info(
                        "CEROOO"
                    )


    # =========================
    # DÍA 5 - 
    # =========================
    elif dia == 5:

            import random

            st.markdown("## Encuéntrame")
            st.markdown(
                "Hay muchos caminos, pero solo uno te llevará hasta mí."
            )

            # CREAR LABERINTO
            if "mapa_dia5" not in st.session_state:

                tamaño = 15

                mapa = [
                    ["⬛" for _ in range(tamaño)]
                    for _ in range(tamaño)
                ]

                inicio = (1, 1)
                meta = (13, 13)

                mapa[1][1] = "⬜"

                caminos = [inicio]
                visitados = {inicio}

                generador = random.Random(25)

                while caminos:

                    x, y = caminos[-1]

                    vecinos = []

                    for dx, dy in [(0, 2), (0, -2), (2, 0), (-2, 0)]:

                        nx = x + dx
                        ny = y + dy

                        if (
                            1 <= nx < tamaño - 1
                            and 1 <= ny < tamaño - 1
                            and (nx, ny) not in visitados
                        ):

                            vecinos.append((nx, ny))

                    if vecinos:

                        nx, ny = generador.choice(vecinos)

                        mapa[ny][nx] = "⬜"
                        mapa[(y + ny) // 2][(x + nx) // 2] = "⬜"

                        visitados.add((nx, ny))
                        caminos.append((nx, ny))

                    else:

                        caminos.pop()

                st.session_state.mapa_dia5 = mapa
                st.session_state.pos_dia5 = inicio
                st.session_state.meta_dia5 = meta
                st.session_state.visitados_dia5 = {inicio}
                st.session_state.movimientos_dia5 = 0
                st.session_state.ganaste_dia5 = False

            mapa = st.session_state.mapa_dia5
            x, y = st.session_state.pos_dia5
            meta = st.session_state.meta_dia5

            # DISEÑO DEL LABERINTO
            celdas = ""

            for fila in range(15):

                for columna in range(15):

                    posicion = (columna, fila)

                    if posicion == st.session_state.pos_dia5:

                        color = "#C5A16C"
                        contenido = "✦"

                    elif posicion == meta:

                        color = "#B78C91"
                        contenido = "♥"

                    elif mapa[fila][columna] == "⬛":

                        color = "#18392F"
                        contenido = ""

                    elif posicion in st.session_state.visitados_dia5:

                        color = "#D2C1A0"
                        contenido = "·"

                    else:

                        color = "#E9DFC9"
                        contenido = ""

                    celdas += f"""
                    <div style="
                        width:20px;
                        height:20px;
                        background:{color};
                        border-radius:3px;
                        display:flex;
                        align-items:center;
                        justify-content:center;
                        color:#435747;
                        font-size:12px;
                        border:1px solid rgba(90,70,50,0.12);
                    ">
                        {contenido}
                    </div>
                    """

            st.html(f"""
            <div style="
                background:#263D32;
                padding:12px;
                border-radius:12px;
                width:fit-content;
                margin:auto;
                border:2px solid #B69B75;
            ">
                <div style="
                    display:grid;
                    grid-template-columns:repeat(15,20px);
                    gap:2px;
                ">
                    {celdas}
                </div>
            </div>
            """)

            st.markdown(
                f"<p style='text-align:center;'>"
                f"✦ Movimientos: {st.session_state.movimientos_dia5}"
                f"</p>",
                unsafe_allow_html=True
            )

            # CONTROLES
            st.markdown("### ")

            if not st.session_state.ganaste_dia5:

                arriba = st.columns([1, 1, 1])

                with arriba[1]:

                    if st.button("⬆️", key="d5_arriba", use_container_width=True):

                        nx, ny = x, y - 1

                        if mapa[ny][nx] == "⬜":

                            st.session_state.pos_dia5 = (nx, ny)
                            st.session_state.visitados_dia5.add((nx, ny))
                            st.session_state.movimientos_dia5 += 1

                            st.rerun()

                abajo = st.columns([1, 1, 1])

                with abajo[0]:

                    if st.button("⬅️", key="d5_izquierda", use_container_width=True):

                        nx, ny = x - 1, y

                        if mapa[ny][nx] == "⬜":

                            st.session_state.pos_dia5 = (nx, ny)
                            st.session_state.visitados_dia5.add((nx, ny))
                            st.session_state.movimientos_dia5 += 1

                            st.rerun()

                with abajo[1]:

                    if st.button("⬇️", key="d5_abajo", use_container_width=True):

                        nx, ny = x, y + 1

                        if mapa[ny][nx] == "⬜":

                            st.session_state.pos_dia5 = (nx, ny)
                            st.session_state.visitados_dia5.add((nx, ny))
                            st.session_state.movimientos_dia5 += 1

                            st.rerun()

                with abajo[2]:

                    if st.button("➡️", key="d5_derecha", use_container_width=True):

                        nx, ny = x + 1, y

                        if mapa[ny][nx] == "⬜":

                            st.session_state.pos_dia5 = (nx, ny)
                            st.session_state.visitados_dia5.add((nx, ny))
                            st.session_state.movimientos_dia5 += 1

                            st.rerun()

            # FINAL
            if st.session_state.pos_dia5 == meta:

                st.session_state.ganaste_dia5 = True

            if st.session_state.ganaste_dia5:

                st.markdown("""
                <div style="
                    padding:22px;
                    border-radius:15px;
                    text-align:center;
                    color:#263D32;
                    border:2px solid #B69B75;
                ">
                    <h2>Encontraste el camino ♡</h2>
                    <p>
                        Después de tantos caminos,
                        llegaste hasta mí.
                    </p>
                    <p>
                        Y eso era lo único que importaba.
                    </p>
                </div>
                """, unsafe_allow_html=True)

            # REINICIAR
            if st.button("↻ Empezar de nuevo", key="d5_reiniciar"):

                st.session_state.pos_dia5 = (1, 1)
                st.session_state.visitados_dia5 = {(1, 1)}
                st.session_state.movimientos_dia5 = 0
                st.session_state.ganaste_dia5 = False

                st.rerun()

    #==========================
    #DÍA NÚMERO 6
    #==========================




    #==========================
    #DÍA NÚMERO 7
    #==========================
    elif dia == 7:

            st.markdown("## Nuestro tiempo")
            st.markdown(
                "Desde el 7 de septiembre de 2025..."
            )

            st.components.v1.html("""
            <!DOCTYPE html>
            <html>
            <head>
            <style>
                body {
                    background: transparent;
                    font-family: Georgia, serif;
                    color: #E8DCC5;
                    text-align: center;
                }

                .contenedor {
                    background: #203B30;
                    border: 2px solid #B69B75;
                    border-radius: 18px;
                    padding: 25px 10px;
                }

                .titulo {
                    color: #D7BD91;
                    font-size: 20px;
                    margin-bottom: 22px;
                }

                .contador {
                    display: flex;
                    justify-content: center;
                    gap: 8px;
                    flex-wrap: wrap;
                }

                .unidad {
                    background: #E8DCC5;
                    color: #263D32;
                    border-radius: 10px;
                    padding: 12px 8px;
                    min-width: 65px;
                }

                .numero {
                    font-size: 27px;
                    font-weight: bold;
                }

                .etiqueta {
                    font-size: 11px;
                    margin-top: 5px;
                    text-transform: uppercase;
                }

                .frase {
                    color: #E8DCC5;
                    font-style: italic;
                    margin-top: 25px;
                    font-size: 15px;
                }
            </style>
            </head>

            <body>

            <div class="contenedor">

                <div class="titulo">
                    Pienso en ti 
                </div>

                <div class="contador">

                    <div class="unidad">
                        <div class="numero" id="dias">0</div>
                        <div class="etiqueta">Días</div>
                    </div>

                    <div class="unidad">
                        <div class="numero" id="horas">00</div>
                        <div class="etiqueta">Horas</div>
                    </div>

                    <div class="unidad">
                        <div class="numero" id="minutos">00</div>
                        <div class="etiqueta">Minutos</div>
                    </div>

                    <div class="unidad">
                        <div class="numero" id="segundos">00</div>
                        <div class="etiqueta">Segundos</div>
                    </div>

                </div>

                <div class="frase">
                    "en cada día, hora, minuto y segundo"
                </div>

            </div>

            <script>
                function actualizarContador() {

                    const inicio = new Date(2025, 8, 7, 0, 0, 0);
                    const ahora = new Date();

                    let diferencia = Math.max(0, ahora - inicio);

                    const dias = Math.floor(diferencia / 86400000);
                    const horas = Math.floor((diferencia % 86400000) / 3600000);
                    const minutos = Math.floor((diferencia % 3600000) / 60000);
                    const segundos = Math.floor((diferencia % 60000) / 1000);

                    document.getElementById("dias").textContent = dias;
                    document.getElementById("horas").textContent = String(horas).padStart(2, "0");
                    document.getElementById("minutos").textContent = String(minutos).padStart(2, "0");
                    document.getElementById("segundos").textContent = String(segundos).padStart(2, "0");
                }

                actualizarContador();
                setInterval(actualizarContador, 1000);
            </script>

            </body>
            </html>
            """, height=240, scrolling=False)
    # =========================
    # RESTO DE LOS DÍAS
    # =========================

    else:

        st.markdown(
            f"Esta es la sorpresa del día {dia}."
        )


    st.write("")
    st.write("")

    # REGRESAR AL CALENDARIO

    columna1, columna2, columna3 = st.columns([1.5, 1, 1.5])

    with columna2:

        regresar = st.button(
            "Volver al calendario",
            use_container_width=True
        )

    if regresar:

        st.session_state.pantalla = "calendario"
        st.rerun()
