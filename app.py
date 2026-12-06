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
            "Ir a calendario",
            use_container_width=True
        )

    if entrar:

        if nombre.strip().lower() == "antonio":

            st.session_state.nombre = nombre.strip()
            st.session_state.pantalla = "calendario"
            st.rerun()

        else:

            st.warning(
                "mmmmm o lo escribiste mal o no eres la persona correcta"
            )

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

            if "sorpresa_dia1" not in st.session_state:
                st.session_state.sorpresa_dia1 = False

            if "carta_abierta_dia1" not in st.session_state:
                st.session_state.carta_abierta_dia1 = False

            st.markdown("""
                <div style="text-align:center; padding:15px;">
                    <h2 style="color:#e8d8b0; font-family:Georgia;">
                        Una pequeña sorpresa...
                    </h2>
                    <p style="color:#c8b995; font-size:17px;">
                        Hay algo que quiero que veas
                    </p>
                </div>
            """, unsafe_allow_html=True)

            if not st.session_state.sorpresa_dia1:

                if st.button(" Revelar sorpresa ", key="revelar_sorpresa_dia1", use_container_width=True):
                    st.session_state.sorpresa_dia1 = True
                    st.rerun()

            if st.session_state.sorpresa_dia1:

                                st.components.v1.html("""
                    <div id="corazon-contenedor">
                        <div id="corazon-formado"></div>
                    </div>

                    <style>
                        body {
                            margin: 0;
                            background: transparent;
                        }

                        #corazon-contenedor {
                            height: 350px;
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            overflow: hidden;
                        }

                        #corazon-formado {
                            position: relative;
                            width: 300px;
                            height: 300px;
                        }

                        .mini-corazon {
                            position: absolute;
                            left: 50%;
                            top: 50%;
                            color: #e8d5a1;
                            font-size: 20px;
                            opacity: 0;
                            animation: aparecer 2s ease forwards,
                                       brillo 1.5s ease-in-out 2s infinite alternate;
                        }

                        @keyframes aparecer {
                            0% {
                                opacity: 0;
                                transform: translate(var(--inicio-x), var(--inicio-y)) scale(0);
                            }

                            60% {
                                opacity: 1;
                            }

                            100% {
                                opacity: 1;
                                transform: translate(var(--final-x), var(--final-y)) scale(1);
                            }
                        }

                        @keyframes brillo {
                            from {
                                filter: brightness(1);
                            }

                            to {
                                filter: brightness(1.4);
                            }
                        }
                    </style>

                    <script>
                        const contenedor = document.getElementById("corazon-formado");

                        function coordenadasCorazon(t, escala) {
                            const x = 16 * Math.pow(Math.sin(t), 3);

                            const y = 13 * Math.cos(t)
                                - 5 * Math.cos(2 * t)
                                - 2 * Math.cos(3 * t)
                                - Math.cos(4 * t);

                            return {
                                x: x * escala * 8,
                                y: -y * escala * 8
                            };
                        }

                        let corazones = [];

                        // Contorno del corazón
                        for (let i = 0; i < 40; i++) {
                            const t = (i / 40) * Math.PI * 2;
                            corazones.push({
                                t: t,
                                escala: 1
                            });
                        }

                        // Segundo contorno más pequeño
                        for (let i = 0; i < 30; i++) {
                            const t = (i / 30) * Math.PI * 2;
                            corazones.push({
                                t: t,
                                escala: 0.72
                            });
                        }

                        // Tercer contorno
                        for (let i = 0; i < 20; i++) {
                            const t = (i / 20) * Math.PI * 2;
                            corazones.push({
                                t: t,
                                escala: 0.43
                            });
                        }

                        // Centro
                        for (let i = 0; i < 12; i++) {
                            const t = (i / 12) * Math.PI * 2;
                            corazones.push({
                                t: t,
                                escala: 0.18
                            });
                        }

                        corazones.forEach((dato, i) => {
                            const punto = coordenadasCorazon(
                                dato.t,
                                dato.escala
                            );

                            const elemento = document.createElement("span");
                            elemento.className = "mini-corazon";
                            elemento.innerHTML = "♥";

                            elemento.style.setProperty(
                                "--final-x",
                                punto.x + "px"
                            );

                            elemento.style.setProperty(
                                "--final-y",
                                punto.y + "px"
                            );

                            elemento.style.setProperty(
                                "--inicio-x",
                                (Math.random() * 500 - 250) + "px"
                            );

                            elemento.style.setProperty(
                                "--inicio-y",
                                (Math.random() * 500 - 250) + "px"
                            );

                            elemento.style.animationDelay =
                                (i * 0.025) + "s";

                            contenedor.appendChild(elemento);
                        });
                    </script>
                """, height=350)

            st.markdown("""
                    <div style="text-align:center; color:#d8c18a;
                    font-family:Georgia; font-size:18px; padding:5px;">
                        Una pequeña sorpresa para ti.
                    </div>
                """, unsafe_allow_html=True)

            st.write("")

            if st.button("Abrir mi carta ", key="abrir_carta_dia1", use_container_width=True):
                    st.session_state.carta_abierta_dia1 = True

            if st.session_state.carta_abierta_dia1:
                    cartas = list(base.glob("Carta_Dia1.*"))

                    if cartas:
                        st.image(str(cartas[0]), use_container_width=True)
                    else:
                        st.warning("No se encontró la imagen de la carta.")


    # =========================
    # DÍA 2 
    # =========================

    elif dia == 2:

            # ESTADOS DEL DIA 2
            if "pregunta_dia2" not in st.session_state:
                st.session_state.pregunta_dia2 = 0

            if "codigo_dia2" not in st.session_state:
                st.session_state.codigo_dia2 = []

            if "candado_abierto_dia2" not in st.session_state:
                st.session_state.candado_abierto_dia2 = False

            if "error_dia2" not in st.session_state:
                st.session_state.error_dia2 = False

            # PREGUNTAS
            preguntas = [
                "¿Qué día nos conocimos?",
                "¿En qué mes nos conocimos?",
                "¿Cuál es el último dígito de mi año de nacimiento?",
                "¿Cuál es el último dígito de tu año de nacimiento?"
            ]

            respuestas = ["7", "9", "9", "5"]

            # ------------------------------------------
            # TITULO
            # ------------------------------------------

            st.markdown(
                "<h1 style='text-align:center;'>El candado de los recuerdos</h1>",
                unsafe_allow_html=True
            )

            st.markdown(
                "<p style='text-align:center;'>"
                "Hay una pequeña sorpresa guardada aquí...<br>"
                "Resuelve las cuatro pistas para descubrir la combinación."
                "</p>",
                unsafe_allow_html=True
            )

            st.write("")

            # ------------------------------------------
            # CANDADO CERRADO
            # ------------------------------------------

            if not st.session_state.candado_abierto_dia2:

                # CANDADO CENTRADO
                col1, col2, col3 = st.columns([1, 2, 1])

                with col2:

                    st.markdown(
                        "<h1 style='text-align:center; font-size:85px;'>🔒</h1>",
                        unsafe_allow_html=True
                    )

                # CODIGO
                st.markdown(
                    "<p style='text-align:center;'>"
                    "<b>COMBINACIÓN</b>"
                    "</p>",
                    unsafe_allow_html=True
                )

                columnas = st.columns(4)

                for i in range(4):

                    with columnas[i]:

                        if i < len(st.session_state.codigo_dia2):
                            numero = st.session_state.codigo_dia2[i]
                        else:
                            numero = "•"

                        st.button(
                            numero,
                            key=f"casilla_dia2_{i}",
                            disabled=True,
                            use_container_width=True
                        )

                st.write("")

                # ------------------------------------------
                # TARJETA DE PREGUNTA
                # ------------------------------------------

                numero_pregunta = st.session_state.pregunta_dia2

                with st.container(border=True):

                    st.caption(
                        f"PISTA {numero_pregunta + 1} DE 4"
                    )

                    st.markdown(
                        f"### {preguntas[numero_pregunta]}"
                    )

                    respuesta_usuario = st.text_input(
                        "Tu respuesta",
                        max_chars=1,
                        key=f"respuesta_numero_{numero_pregunta}",
                        placeholder="Escribe un número"
                    )

                    if st.button(
                        "Comprobar número",
                        key=f"boton_comprobar_{numero_pregunta}",
                        use_container_width=True
                    ):

                        if respuesta_usuario == respuestas[numero_pregunta]:

                            st.session_state.codigo_dia2.append(
                                respuesta_usuario
                            )

                            st.session_state.error_dia2 = False

                            if numero_pregunta == 3:

                                st.session_state.candado_abierto_dia2 = True

                            else:

                                st.session_state.pregunta_dia2 += 1

                            st.rerun()

                        else:

                            st.session_state.error_dia2 = True

                    if st.session_state.error_dia2:

                        st.error(
                            "Ese número no es correcto. Inténtalo de nuevo."
                        )

            # ------------------------------------------
            # CANDADO ABIERTO
            # ------------------------------------------

            else:

                st.markdown(
                    "<h1 style='text-align:center;'>¡Lo lograste!</h1>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    "<h1 style='text-align:center; font-size:85px;'>🔓</h1>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    "<h3 style='text-align:center;'>"
                    "El candado se ha abierto"
                    "</h3>",
                    unsafe_allow_html=True
                )

                st.write("")

                # VALE
                with st.container(border=True):

                    st.markdown(
                        "<h2 style='text-align:center;'>VALE ESPECIAL </h2>",
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        "<h2 style='text-align:center;'>"
                        "Un café contigo"
                        "</h2>",
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        "<p style='text-align:center;'>"
                        "Canjeable por un café y una salida juntos "
                        "</p>",
                        unsafe_allow_html=True
                    )


                # DESCARGAR VALE
                archivo_vale = base / "vale_1.png"

                if archivo_vale.exists():

                    with open(archivo_vale, "rb") as archivo:
                        contenido_vale = archivo.read()

                    st.download_button(
                        label="Descargar mi vale",
                        data=contenido_vale,
                        file_name="vale_1.png",
                        mime="image/png",
                        use_container_width=True
                    )

                else:

                    st.warning(
                        "No se encontró vale_1.png. "
                        "Coloca la imagen del vale en la carpeta del calendario."
                    )
            


    # =========================
    # DÍA 3 - MÚSICA
    # =========================

    elif dia == 3:

        import json

        nombres_canciones = [
            "Si no te tengo a ti - Hombres G",
            "Te quiero - Hombres G",
            "Pideme la luna - Leo Dan",
            "Can't take my eyes off you - Frankie Valli",
            "Actus Tragicus - Johann Sebastian Bach"
        ]

        canciones_web = []

        for numero in range(1, 6):

            archivos = list(base.glob(f"Canción_{numero}.*"))

            if archivos:

                archivo = archivos[0]

                with open(archivo, "rb") as f:
                    contenido = base64.b64encode(
                        f.read()
                    ).decode("utf-8")

                extension = archivo.suffix.lower()

                tipos = {
                    ".mp3": "audio/mpeg",
                    ".wav": "audio/wav",
                    ".ogg": "audio/ogg",
                    ".m4a": "audio/mp4",
                    ".aac": "audio/aac",
                    ".flac": "audio/flac"
                }

                canciones_web.append({
                    "nombre": nombres_canciones[numero - 1],
                    "numero": numero,
                    "audio": f"data:{tipos.get(extension, 'audio/mpeg')};base64,{contenido}"
                })

        # TITULO
        st.markdown("""
            <h1 style="
                text-align:center;
                font-family:Georgia;
                color:#e8d5a1;
            ">
                Una canción, un recuerdo
            </h1>

            <p style="
                text-align:center;
                color:#c8b995;
            ">
                Una pequeña playlist con canciones que me recuerdan a ti.
            </p>
        """, unsafe_allow_html=True)

        if canciones_web:

            datos_json = json.dumps(
                canciones_web,
                ensure_ascii=False
            )

            html_musica = """
            <html>
            <head>

            <style>

            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                background: transparent;
                font-family: Arial, sans-serif;
                color: #eee2c5;
            }

            .reproductor {
                background: #18372a;
                border: 1px solid #bca16b;
                border-radius: 18px;
                padding: 18px 16px;
                max-width: 480px;
                margin: auto;
                overflow: hidden;
            }

            .vinilo-contenedor {
                display: flex;
                justify-content: center;
                padding: 5px 0 15px;
            }

            .vinilo {
                width: 190px;
                height: 190px;
                border-radius: 50%;
                background:
                    repeating-radial-gradient(
                        circle,
                        #222 0px,
                        #222 2px,
                        #292929 3px,
                        #111 5px,
                        #292929 7px
                    );
                border: 5px solid #292929;
                box-shadow:
                    0 0 18px rgba(0,0,0,0.4),
                    inset 0 0 15px #000;
                display: flex;
                justify-content: center;
                align-items: center;
            }

            .vinilo.girando {
                animation: giro 3s linear infinite;
            }

            @keyframes giro {
                from {
                    transform: rotate(0deg);
                }

                to {
                    transform: rotate(360deg);
                }
            }

            .centro-vinilo {
                width: 72px;
                height: 72px;
                background: #d9c59b;
                border-radius: 50%;
                border: 4px solid #9b8050;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                color: #284331;
                font-family: Georgia;
                font-size: 22px;
            }

            .centro-vinilo small {
                font-size: 9px;
                letter-spacing: 2px;
            }

            .titulo-cancion {
                text-align: center;
                font-family: Georgia;
                font-size: 17px;
                color: #e8d5a1;
                margin: 0 0 5px;
                line-height: 1.4;
            }

            .subtitulo {
                text-align: center;
                color: #b9ad91;
                font-size: 12px;
                margin-bottom: 14px;
            }

            .progreso {
                width: 100%;
                height: 5px;
                background: #506452;
                border-radius: 10px;
                cursor: pointer;
                margin: 12px 0 6px;
            }

            .barra {
                height: 5px;
                width: 0%;
                background: #d8c18a;
                border-radius: 10px;
            }

            .tiempos {
                display: flex;
                justify-content: space-between;
                color: #c8b995;
                font-size: 11px;
            }

            .controles {
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 22px;
                margin: 12px 0 17px;
            }

            .control {
                background: transparent;
                border: none;
                color: #e8d5a1;
                font-size: 22px;
                cursor: pointer;
            }

            .play {
                width: 48px;
                height: 48px;
                border-radius: 50%;
                background: #6c2934;
                border: 1px solid #d8c18a;
                color: #f0e4c7;
                font-size: 20px;
                cursor: pointer;
            }

            .playlist {
                margin-top: 8px;
                border-top: 1px solid #52644d;
                padding-top: 12px;
            }

            .playlist-titulo {
                color: #c8b995;
                font-size: 10px;
                letter-spacing: 2px;
                margin-bottom: 8px;
            }

            .cancion {
                display: flex;
                align-items: center;
                gap: 9px;
                padding: 8px 9px;
                border-radius: 8px;
                cursor: pointer;
                margin-bottom: 3px;
                transition: 0.2s;
            }

            .cancion:hover {
                background: #294737;
            }

            .cancion.activa {
                background: #294737;
                border: 1px solid #9b875b;
            }

            .numero {
                color: #c8b995;
                font-family: Georgia;
                font-size: 12px;
                min-width: 23px;
            }

            .nombre {
                font-size: 11px;
                line-height: 1.4;
                flex: 1;
            }

            .icono {
                color: #d8c18a;
                font-size: 13px;
            }

            .frase {
                text-align: center;
                color: #c8b995;
                font-family: Georgia;
                font-style: italic;
                font-size: 12px;
                margin-top: 14px;
            }

            </style>
            </head>

            <body>

            <div class="reproductor">

                <div class="vinilo-contenedor">
                    <div class="vinilo" id="vinilo">

                        <div class="centro-vinilo">
                            ♥
                        </div>

                    </div>
                </div>

                <div class="titulo-cancion" id="titulo"></div>

                <div class="subtitulo">
                    Una canción para ti
                </div>

                <audio id="audio"></audio>

                <div class="progreso" id="progreso">
                    <div class="barra" id="barra"></div>
                </div>

                <div class="tiempos">
                    <span id="actual">0:00</span>
                    <span id="duracion">0:00</span>
                </div>

                <div class="controles">

                    <button class="control" id="anterior">
                        ⏮
                    </button>

                    <button class="play" id="play">
                        ▶
                    </button>

                    <button class="control" id="siguiente">
                        ⏭
                    </button>

                </div>

                <div class="playlist">

                    <div class="playlist-titulo">
                        MI PLAYLIST · 5 CANCIONES
                    </div>

                    <div id="lista"></div>

                </div>

            </div>

            <script>

            const canciones = __CANCIONES__;

            const audio = document.getElementById("audio");
            const vinilo = document.getElementById("vinilo");
            const play = document.getElementById("play");
            const lista = document.getElementById("lista");
            const titulo = document.getElementById("titulo");
            const barra = document.getElementById("barra");
            const progreso = document.getElementById("progreso");

            let seleccion = 0;

            function tiempo(segundos) {

                if (!isFinite(segundos)) return "0:00";

                let minutos = Math.floor(segundos / 60);
                let segundosRestantes = Math.floor(segundos % 60);

                return minutos + ":" +
                    String(segundosRestantes).padStart(2, "0");
            }

            function mostrarLista() {

                lista.innerHTML = "";

                canciones.forEach((cancion, i) => {

                    const fila = document.createElement("div");

                    fila.className = "cancion";

                    if (i === seleccion) {
                        fila.classList.add("activa");
                    }

                    fila.innerHTML = `
                        <span class="numero">
                            ${String(i + 1).padStart(2, "0")}
                        </span>

                        <span class="nombre">
                            ${cancion.nombre}
                        </span>

                        <span class="icono">
                            ${i === seleccion && !audio.paused ? "♫" : "♪"}
                        </span>
                    `;

                    fila.onclick = () => seleccionar(i, true);

                    lista.appendChild(fila);
                });
            }

            function seleccionar(i, reproducir) {

                seleccion = i;

                audio.src = canciones[i].audio;

                titulo.textContent = canciones[i].nombre;

                mostrarLista();

                barra.style.width = "0%";

                document.getElementById("actual").textContent = "0:00";
                document.getElementById("duracion").textContent = "0:00";

                if (reproducir) {
                    audio.play();
                }
            }

            play.onclick = () => {

                if (audio.paused) {
                    audio.play();
                } else {
                    audio.pause();
                }

            };

            audio.onplay = () => {

                play.textContent = "❚❚";
                vinilo.classList.add("girando");
                mostrarLista();

            };

            audio.onpause = () => {

                play.textContent = "▶";
                vinilo.classList.remove("girando");
                mostrarLista();

            };

            audio.ontimeupdate = () => {

                if (audio.duration) {

                    barra.style.width =
                        (audio.currentTime / audio.duration * 100) + "%";

                    document.getElementById("actual").textContent =
                        tiempo(audio.currentTime);

                    document.getElementById("duracion").textContent =
                        tiempo(audio.duration);

                }

            };

            audio.onended = () => {

                if (seleccion < canciones.length - 1) {
                    seleccionar(seleccion + 1, true);
                } else {
                    play.textContent = "▶";
                    vinilo.classList.remove("girando");
                }

            };

            document.getElementById("anterior").onclick = () => {

                seleccionar(
                    (seleccion - 1 + canciones.length) % canciones.length,
                    true
                );

            };

            document.getElementById("siguiente").onclick = () => {

                seleccionar(
                    (seleccion + 1) % canciones.length,
                    true
                );

            };

            progreso.onclick = (e) => {

                if (audio.duration) {

                    const rect = progreso.getBoundingClientRect();

                    const porcentaje =
                        (e.clientX - rect.left) / rect.width;

                    audio.currentTime = porcentaje * audio.duration;

                }

            };

            seleccionar(0, false);

            </script>

            </body>
            </html>
            """

            html_musica = html_musica.replace(
                "__CANCIONES__",
                datos_json
            )

            st.components.v1.html(
                html_musica,
                height=780,
                scrolling=False
            )

        else:

            st.warning(
                "No encontré los archivos de las canciones."
            )

        


    # =========================
    # DÍA 4 - MINI QUIZ
    # =========================

    
    
    
    elif dia == 4:

            st.markdown("""
            <h2 style="text-align:center; color:#C9A96A; letter-spacing:4px;">
                HEART CHASE
            </h2>
            <p style="text-align:center; color:#F1E8D5;">
                Cinco vidas. Dos alienígenas. ¡Encuentra la salida!
            </p>
            """, unsafe_allow_html=True)

            juego = r"""
            <!DOCTYPE html>
            <html>
            <head>
            <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">

            <style>
                * { box-sizing: border-box; }

                body {
                    margin: 0;
                    background: #101B27;
                    color: #F1E8D5;
                    font-family: Arial, sans-serif;
                    text-align: center;
                    user-select: none;
                    -webkit-user-select: none;
                }

                .game {
                    max-width: 500px;
                    margin: auto;
                    padding: 9px;
                }

                .top {
                    display: flex;
                    gap: 7px;
                    margin: 8px 0;
                    font-size: 13px;
                    color: #E8D5AE;
                }

                .stat {
                    background: #20352E;
                    border: 1px solid #C9A96A;
                    border-radius: 9px;
                    padding: 9px 4px;
                    flex: 1;
                }

                canvas {
                    width: 100%;
                    height: auto;
                    border: 3px solid #C9A96A;
                    border-radius: 9px;
                    background: #142A21;
                    image-rendering: pixelated;
                    touch-action: none;
                }

                .controls {
                    display: grid;
                    grid-template-columns: repeat(3, 65px);
                    grid-template-rows: repeat(2, 53px);
                    justify-content: center;
                    gap: 7px;
                    margin: 12px auto 8px;
                }

                .controls button {
                    background: #294638;
                    color: #F1E8D5;
                    border: 1px solid #C9A96A;
                    border-radius: 12px;
                    font-size: 24px;
                    touch-action: none;
                }

                .up { grid-column: 2; grid-row: 1; }
                .left { grid-column: 1; grid-row: 2; }
                .down { grid-column: 2; grid-row: 2; }
                .right { grid-column: 3; grid-row: 2; }

                #boost {
                    background: #9D5266;
                    color: white;
                    border: 1px solid #E8B5C0;
                    border-radius: 10px;
                    padding: 12px 22px;
                    font-weight: bold;
                    margin: 5px;
                    font-size: 14px;
                }

                #boost:disabled {
                    opacity: 0.45;
                }

                #restart {
                    background: #C9A96A;
                    color: #142A21;
                    border: none;
                    border-radius: 9px;
                    padding: 11px 22px;
                    font-weight: bold;
                    margin: 5px;
                }

                #message {
                    min-height: 38px;
                    color: #E8D5AE;
                    font-size: 13px;
                    margin: 7px;
                    line-height: 1.5;
                }
            </style>
            </head>

            <body>
            <div class="game">

                <div class="top">
                    <div class="stat">♥ <span id="count">0</span></div>
                    <div class="stat">VIDAS: <span id="lives">5</span></div>
                    <div class="stat">IMPULSOS: <span id="charges">3</span></div>
                </div>

                <canvas id="board" width="570" height="570"></canvas>

                <div id="message">
                    ¡Recoge los corazones y encuentra la salida!
                </div>

                <div class="controls">
                    <button class="up" data-dir="up">▲</button>
                    <button class="left" data-dir="left">◀</button>
                    <button class="down" data-dir="down">▼</button>
                    <button class="right" data-dir="right">▶</button>
                </div>

                <button id="boost">⚡ USAR IMPULSO</button>
                <br>
                <button id="restart">VOLVER A JUGAR</button>

            </div>

            <script>
            const canvas = document.getElementById("board");
            const ctx = canvas.getContext("2d");

            const N = 19;
            const TILE = 30;

            let maze, player, girls, hearts;
            let total, lives, ticks;
            let direction, running, timer;
            let charges, boostUntil;

            const startPlayer = {x:1, y:1};
            const startGirls = [
                {x:17, y:17},
                {x:17, y:1}
            ];
            const exit = {x:1, y:17};

            function shuffle(array) {
                for (let i = array.length - 1; i > 0; i--) {
                    const j = Math.floor(Math.random() * (i + 1));
                    [array[i], array[j]] = [array[j], array[i]];
                }
                return array;
            }

            function newGame() {
                clearInterval(timer);

                maze = Array.from(
                    {length:N},
                    () => Array(N).fill(1)
                );

                // Generar laberinto
                function carve(x,y) {
                    maze[y][x] = 0;

                    const dirs = shuffle([
                        [0,-2], [0,2], [-2,0], [2,0]
                    ]);

                    for (const [dx,dy] of dirs) {
                        const nx = x + dx;
                        const ny = y + dy;

                        if (
                            nx > 0 && nx < N-1 &&
                            ny > 0 && ny < N-1 &&
                            maze[ny][nx] === 1
                        ) {
                            maze[y + dy/2][x + dx/2] = 0;
                            carve(nx,ny);
                        }
                    }
                }

                carve(1,1);

                // Crear atajos para que existan rutas alternativas
                for (let y = 1; y < N-1; y++) {
                    for (let x = 1; x < N-1; x++) {
                        if (
                            maze[y][x] === 1 &&
                            Math.random() < 0.30
                        ) {
                            const horizontal =
                                maze[y][x-1] === 0 &&
                                maze[y][x+1] === 0;

                            const vertical =
                                maze[y-1][x] === 0 &&
                                maze[y+1][x] === 0;

                            if (horizontal || vertical) {
                                maze[y][x] = 0;
                            }
                        }
                    }
                }

                player = {...startPlayer};
                girls = startGirls.map(g => ({...g}));

                hearts = new Set();

                for (let y = 1; y < N-1; y++) {
                    for (let x = 1; x < N-1; x++) {
                        if (
                            maze[y][x] === 0 &&
                            !(x === startPlayer.x && y === startPlayer.y) &&
                            !startGirls.some(g => g.x === x && g.y === y) &&
                            !(x === exit.x && y === exit.y)
                        ) {
                            hearts.add(x + "," + y);
                        }
                    }
                }

                total = hearts.size;
                lives = 5;
                charges = 3;
                ticks = 0;
                direction = null;
                running = true;
                boostUntil = 0;

                document.getElementById("message").textContent =
                    "¡Cuidado! Las dos niñas ya te están buscando.";

                updateStats();
                draw();

                timer = setInterval(gameTick, 110);
            }

            function updateStats() {
                document.getElementById("count").textContent =
                    (total - hearts.size) + "/" + total;

                document.getElementById("lives").textContent = lives;
                document.getElementById("charges").textContent = charges;

                document.getElementById("boost").disabled =
                    !running || charges <= 0 ||
                    Date.now() < boostUntil;
            }

            function canMove(x,y) {
                return (
                    x >= 0 && x < N &&
                    y >= 0 && y < N &&
                    maze[y][x] === 0
                );
            }

            const moves = {
                up: [0,-1],
                down: [0,1],
                left: [-1,0],
                right: [1,0]
            };

            function movePlayer(dir) {
                if (!running || !dir) return;

                const [dx,dy] = moves[dir];
                const nx = player.x + dx;
                const ny = player.y + dy;

                if (canMove(nx,ny)) {
                    player.x = nx;
                    player.y = ny;

                    const key = nx + "," + ny;

                    if (hearts.has(key)) {
                        hearts.delete(key);
                        updateStats();
                    }

                    if (
                        player.x === exit.x &&
                        player.y === exit.y &&
                        hearts.size === 0
                    ) {
                        victory();
                        return;
                    }
                }

                checkCollision();
                draw();
            }

            // La perseguidora encuentra la ruta más corta
            function shortestMove(girl) {
                let queue = [[girl.x,girl.y,[]]];
                let seen = new Set([girl.x + "," + girl.y]);

                while (queue.length) {
                    const [x,y,path] = queue.shift();

                    if (x === player.x && y === player.y) {
                        return path.length ? path[0] : null;
                    }

                    for (const [dx,dy] of [
                        [0,-1], [0,1], [-1,0], [1,0]
                    ]) {
                        const nx = x + dx;
                        const ny = y + dy;
                        const key = nx + "," + ny;

                        if (canMove(nx,ny) && !seen.has(key)) {
                            seen.add(key);
                            queue.push([nx,ny,[...path,[nx,ny]]]);
                        }
                    }
                }

                return null;
            }

            function moveGirls() {
                // Cada niña calcula su propio camino
                girls.forEach(girl => {
                    const next = shortestMove(girl);

                    if (next) {
                        girl.x = next[0];
                        girl.y = next[1];
                    }
                });

                checkCollision();
            }

            function activateBoost() {
                if (!running || charges <= 0 || Date.now() < boostUntil) {
                    return;
                }

                charges--;
                boostUntil = Date.now() + 3500;

                document.getElementById("message").textContent =
                    "¡IMPULSO ACTIVADO! ¡Aprovecha para escapar!";

                updateStats();
                draw();
            }

            function checkCollision() {
                const protectedNow = Date.now() < boostUntil;

                for (const girl of girls) {
                    if (
                        player.x === girl.x &&
                        player.y === girl.y
                    ) {
                        if (protectedNow) {
                            // El escudo devuelve a las niñas a sus posiciones iniciales
                            girls = startGirls.map(g => ({...g}));

                            document.getElementById("message").textContent =
                                "¡El impulso te salvó! Sigue corriendo.";

                            return;
                        }

                        lives--;
                        direction = null;

                        if (lives <= 0) {
                            running = false;
                            clearInterval(timer);
                            document.getElementById("message").textContent =
                                "¡Te atraparon! Se acabaron tus 5 vidas. Inténtalo otra vez.";
                        } else {
                            player = {...startPlayer};
                            girls = startGirls.map(g => ({...g}));
                            document.getElementById("message").textContent =
                                "¡Te atraparon! Te quedan " + lives + " vidas. ¡Sigue intentando!";
                        }

                        updateStats();
                        draw();
                        return;
                    }
                }
            }

            function gameTick() {
                if (!running) return;

                ticks++;

                const boosted = Date.now() < boostUntil;

                // El jugador avanza más rápido durante el impulso
                if (direction && (boosted || ticks % 2 === 0)) {
                    movePlayer(direction);
                }

                // Las niñas avanzan rápido
                const enemyInterval = boosted ? 7 : 5;

                if (ticks % enemyInterval === 0 && running) {
                    moveGirls();
                }

                if (boostUntil > 0 && Date.now() >= boostUntil) {
                    boostUntil = 0;
                    document.getElementById("message").textContent =
                        "Se acabó el impulso. ¡Sigue escapando!";
                    updateStats();
                }

                draw();
            }

            function victory() {
                running = false;
                direction = null;
                clearInterval(timer);

                document.getElementById("message").innerHTML =
                    "♥ ¡LO LOGRASTE! ♥<br>" +
                    "Al final, siempre encuentro el camino hacia ti.";

                updateStats();
                draw();
            }

            function draw() {
                ctx.fillStyle = "#101B27";
                ctx.fillRect(0,0,570,570);

                // Laberinto
                for (let y = 0; y < N; y++) {
                    for (let x = 0; x < N; x++) {
                        if (maze[y][x] === 1) {
                            ctx.fillStyle = "#294638";
                            ctx.fillRect(x*TILE,y*TILE,TILE,TILE);

                            ctx.fillStyle = "#385D49";
                            ctx.fillRect(x*TILE+3,y*TILE+3,24,24);
                        } else {
                            ctx.fillStyle = "#172A24";
                            ctx.fillRect(x*TILE,y*TILE,TILE,TILE);
                        }
                    }
                }

                // Salida
                ctx.textAlign = "center";
                ctx.textBaseline = "middle";
                ctx.font = "22px Arial";

                ctx.fillText(
                    hearts.size === 0 ? "🚪" : "🔒",
                    exit.x*TILE+15,
                    exit.y*TILE+15
                );

                // Corazones
                ctx.font = "14px Arial";
                ctx.fillStyle = "#E88B9B";

                for (const item of hearts) {
                    const [x,y] = item.split(",").map(Number);
                    ctx.fillText("♥",x*TILE+15,y*TILE+15);
                }

                // Jugador: zorrito
                ctx.font = "25px Arial";
                ctx.fillText(
                    "🦊",
                    player.x*TILE+15,
                    player.y*TILE+15
                );

                // Alienígenas perseguidores
                ctx.font = "25px Arial";
                girls.forEach((girl,index) => {
                    ctx.fillText(
                        "👽",
                        girl.x*TILE+15,
                        girl.y*TILE+15
                    );
                });

                // Efecto visual del impulso
                if (Date.now() < boostUntil) {
                    ctx.strokeStyle = "#E8B5C0";
                    ctx.lineWidth = 4;
                    ctx.strokeRect(
                        player.x*TILE+3,
                        player.y*TILE+3,
                        TILE-6,
                        TILE-6
                    );
                }
            }

            // Controles para celular
            document.querySelectorAll("[data-dir]").forEach(button => {
                button.addEventListener("pointerdown", e => {
                    e.preventDefault();
                    direction = button.dataset.dir;
                    button.setPointerCapture(e.pointerId);
                    movePlayer(direction);
                });

                button.addEventListener("pointerup", e => {
                    e.preventDefault();
                    direction = null;
                });

                button.addEventListener("pointercancel", () => {
                    direction = null;
                });

                button.addEventListener("lostpointercapture", () => {
                    direction = null;
                });
            });

            // Controles para computadora
            document.addEventListener("keydown", e => {
                const keys = {
                    ArrowUp:"up",
                    ArrowDown:"down",
                    ArrowLeft:"left",
                    ArrowRight:"right"
                };

                if (keys[e.key]) {
                    e.preventDefault();
                    direction = keys[e.key];
                }
            });

            document.addEventListener("keyup", e => {
                if (e.key.startsWith("Arrow")) {
                    direction = null;
                }
            });

            document.getElementById("boost").addEventListener(
                "click",
                activateBoost
            );

            document.getElementById("restart").addEventListener(
                "click",
                newGame
            );

            newGame();
            </script>
            </body>
            </html>
            """

            st.components.v1.html(
                juego,
                height=780,
                scrolling=False
            )


    # =========================
    # DÍA 5 - 
    # =========================
    
elif dia == 5:

    # ESTILO DEL DIA 5
    st.markdown("""
    <style>
    .habitacion-titulo {
        text-align: center;
        color: #E8D5AE;
        font-family: Georgia, serif;
        font-size: 30px;
        letter-spacing: 3px;
        margin-bottom: 5px;
    }
    .habitacion-subtitulo {
        text-align: center;
        color: #C9A96A;
        font-size: 13px;
        letter-spacing: 2px;
        margin-bottom: 22px;
    }
    .habitacion-texto {
        text-align: center;
        color: #F1E8D5;
        font-family: Georgia, serif;
        font-size: 16px;
        line-height: 1.6;
    }
    .objeto-titulo {
        color: #E8D5AE;
        font-family: Georgia, serif;
        text-align: center;
        font-size: 21px;
    }
    .codigo-letra {
        text-align: center;
        color: #C9A96A;
        font-family: Georgia, serif;
        font-size: 14px;
        letter-spacing: 3px;
    }
    div.stButton > button {
        width: 100%;
        min-height: 58px;
        border: 1px solid #A88B58;
        border-radius: 12px;
        background: #1D382D;
        color: #F1E8D5;
        font-size: 16px;
        transition: 0.2s;
    }
    div.stButton > button:hover {
        border-color: #E8D5AE;
        color: #E8D5AE;
        background: #294839;
    }
    div[data-testid="stForm"] {
        border: 1px solid #806B49;
        border-radius: 14px;
        padding: 15px;
        background: rgba(20, 42, 33, 0.65);
    }
    </style>
    """, unsafe_allow_html=True)

    # ESTADOS DEL JUEGO
    estados_dia5 = {
        "libro_resuelto": False,
        "frasco_resuelto": False,
        "reloj_resuelto": False,
        "llave_resuelta": False,
        "cajon_abierto": False,
        "caja_abierta": False
    }

    for clave, valor in estados_dia5.items():
        if clave not in st.session_state:
            st.session_state[clave] = valor

    if "objeto_dia5" not in st.session_state:
        st.session_state.objeto_dia5 = None

    st.markdown(
        '<div class="habitacion-titulo">LA HABITACIÓN</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="habitacion-subtitulo">DE LOS RECUERDOS · DÍA 05</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="habitacion-texto">
    Has encontrado una habitación antigua.<br>
    Cuatro objetos esconden los números que necesitas
    para abrir la caja del centro.<br><br>
    <i>Observa bien. No todo es lo que parece.</i>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # HABITACION CON OBJETOS INTERACTIVOS
    st.markdown(
        '<div class="codigo-letra">EXPLORA LA HABITACIÓN</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📖  LIBRO ANTIGUO", key="d5_libro", use_container_width=True):
            st.session_state.objeto_dia5 = "libro"

        if st.button("🫙  FRASCO DE RECUERDOS", key="d5_frasco", use_container_width=True):
            st.session_state.objeto_dia5 = "frasco"

    with col2:
        if st.button("🕰️  RELOJ ANTIGUO", key="d5_reloj", use_container_width=True):
            st.session_state.objeto_dia5 = "reloj"

        if st.button("🗝️  LLAVE DORADA", key="d5_llave", use_container_width=True):
            st.session_state.objeto_dia5 = "llave"

    st.write("")

    # PROGRESO
    resueltos = sum([
        st.session_state.libro_resuelto,
        st.session_state.frasco_resuelto,
        st.session_state.reloj_resuelto,
        st.session_state.llave_resuelta
    ])

    st.progress(resueltos / 4)
    st.caption(f"Acertijos resueltos: {resueltos}/4")

    # LIBRO
    if st.session_state.objeto_dia5 == "libro":

        st.markdown("---")
        st.markdown(
            '<div class="objeto-titulo">📖 El libro antiguo</div>',
            unsafe_allow_html=True
        )

        st.write("""
        En sus páginas encuentras tres afirmaciones sobre
        el lugar donde está escondida una llave:
        
        - El cofre ORO dice: «La llave está en PLATA».
        - El cofre PLATA dice: «La llave no está aquí».
        - El cofre BRONCE dice: «La llave no está en ORO».

        **Solo una de las tres afirmaciones es verdadera.**

        ¿En qué cofre está la llave?
        """)

        with st.form("form_libro"):
            respuesta = st.selectbox(
                "Selecciona tu respuesta:",
                ["Elige una opción", "ORO", "PLATA", "BRONCE"]
            )
            enviar = st.form_submit_button("Comprobar respuesta")

        if enviar:
            if respuesta == "ORO":
                st.session_state.libro_resuelto = True
                st.success("¡Correcto! Has encontrado el primer dígito.")
            else:
                st.error("No es correcto. Vuelve a analizar las afirmaciones.")

        if st.session_state.libro_resuelto:
            st.success("Primer dígito conseguido: 1")

    # FRASCO
    elif st.session_state.objeto_dia5 == "frasco":

        st.markdown("---")
        st.markdown(
            '<div class="objeto-titulo">🫙 El frasco de recuerdos</div>',
            unsafe_allow_html=True
        )

        st.write("""
        Dentro del frasco encuentras una secuencia escrita
        en un pequeño papel:

        ### 2 – 6 – 12 – 20 – 30 – ?

        Cada número sigue un patrón.

        **¿Cuál es el siguiente número?**
        """)

        with st.form("form_frasco"):
            respuesta = st.number_input(
                "Escribe el número:",
                min_value=0,
                max_value=999,
                value=0,
                step=1
            )
            enviar = st.form_submit_button("Comprobar respuesta")

        if enviar:
            if respuesta == 42:
                st.session_state.frasco_resuelto = True
                st.success("¡Correcto! Has descifrado la secuencia.")
            else:
                st.error("Ese no es el número. Busca el patrón.")

        if st.session_state.frasco_resuelto:
            st.success("Segundo dígito conseguido: 2")

    # RELOJ
    elif st.session_state.objeto_dia5 == "reloj":

        st.markdown("---")
        st.markdown(
            '<div class="objeto-titulo">🕰️ El reloj antiguo</div>',
            unsafe_allow_html=True
        )

        st.write("""
        En la parte trasera del reloj hay una operación:

        **Suma los números del 1 al 4 y divide el resultado entre 2.**

        ¿Cuál es el resultado?
        """)

        with st.form("form_reloj"):
            respuesta = st.number_input(
                "Escribe el resultado:",
                min_value=0,
                max_value=100,
                value=0,
                step=1
            )
            enviar = st.form_submit_button("Comprobar respuesta")

        if enviar:
            if respuesta == 5:
                st.session_state.reloj_resuelto = True
                st.success("¡Correcto! El reloj vuelve a funcionar.")
            else:
                st.error("Inténtalo otra vez. Revisa la operación.")

        if st.session_state.reloj_resuelto:
            st.success("Tercer dígito conseguido: 5")

    # LLAVE
    elif st.session_state.objeto_dia5 == "llave":

        st.markdown("---")
        st.markdown(
            '<div class="objeto-titulo">🗝️ La llave dorada</div>',
            unsafe_allow_html=True
        )

        st.write("""
        Encuentras cuatro llaves numeradas: **2, 4, 6 y 8**.

        Solo una abre la caja.

        - Es un número par.
        - Es menor que 5.
        - No es el número más pequeño.

        **¿Qué número tiene la llave correcta?**
        """)

        with st.form("form_llave"):
            respuesta = st.selectbox(
                "Selecciona una llave:",
                [0, 2, 4, 6, 8]
            )
            enviar = st.form_submit_button("Comprobar respuesta")

        if enviar:
            if respuesta == 4:
                st.session_state.llave_resuelta = True
                st.success("¡Correcto! Has encontrado la última llave.")
            else:
                st.error("Esa llave no abre la caja.")

        if st.session_state.llave_resuelta:
            st.success("Cuarto dígito conseguido: 4")

    # CAJON SECRETO
    st.markdown("---")
    st.markdown(
        '<div class="objeto-titulo">🗄️ Un pequeño cajón</div>',
        unsafe_allow_html=True
    )

    if st.button("Examinar el cajón", key="d5_cajon"):
        st.session_state.cajon_abierto = True

    if st.session_state.cajon_abierto:
        st.info(
            "Dentro encuentras una nota que dice: "
            "«A veces, las cosas más importantes "
            "están escondidas a plena vista»."
        )

    # CAJA FINAL
    st.markdown("---")
    st.markdown(
        '<div class="objeto-titulo">🎁 La caja misteriosa</div>',
        unsafe_allow_html=True
    )

    if resueltos == 4:

        st.markdown("""
        <div class="habitacion-texto">
        Has encontrado los cuatro números.<br>
        Ahora puedes intentar abrir la caja.
        </div>
        """, unsafe_allow_html=True)

        with st.form("form_caja_final"):
            codigo = st.text_input(
                "Introduce la combinación de cuatro dígitos:",
                max_chars=4,
                placeholder="••••"
            )
            abrir = st.form_submit_button("🔐 Abrir la caja")

        if abrir:
            if codigo == "1254":
                st.session_state.caja_abierta = True
            else:
                st.error("La combinación no es correcta. Inténtalo de nuevo.")

    else:
        st.info(
            f"La caja permanece cerrada. "
            f"Te faltan {4 - resueltos} acertijo(s) por resolver."
        )

    # SORPRESA FINAL
    if st.session_state.caja_abierta:

        st.balloons()

        st.markdown("---")
        st.markdown(
            '<div class="objeto-titulo">✨ ¡LO CONSEGUISTE! ✨</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
        <div class="habitacion-texto">
        Has encontrado la combinación y has abierto la caja.<br><br>
        <span style="color:#C9A96A; font-size:22px;">
        «WUWUWUWUWUUWWUWUWU».
        </span><br><br>
        Y como lograste llegar hasta aca tu regalo se encuentra en el día 6.
        </div>
        """, unsafe_allow_html=True)

        st.success("Has completado el Día 5.")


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

