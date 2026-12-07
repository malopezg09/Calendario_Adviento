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

if "dia5_completado" not in st.session_state:
    st.session_state.dia5_completado = False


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

            disponible = fecha_actual >= fecha_dia

            if dia == 6 and not st.session_state.get("dia5_completado", False):
                disponible = False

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

                <canvas id="board" width="570" height="570" tabindex="0" aria-label="Juego HEART CHASE. Usa las flechas del teclado o los controles táctiles."></canvas>

                <div id="message">
                    ¡Recoge los corazones y encuentra la salida!<br>En laptop: usa las flechas del teclado. En teléfono: usa los botones.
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

            // Controles para computadora: haz clic en el tablero y usa las flechas
            const canvas = document.getElementById("board");
            canvas.addEventListener("pointerdown", () => canvas.focus());

            window.addEventListener("keydown", e => {
                const keys = {
                    ArrowUp:"up", ArrowDown:"down",
                    ArrowLeft:"left", ArrowRight:"right"
                };

                if (keys[e.key]) {
                    e.preventDefault();
                    if (running) direction = keys[e.key];
                }
            });

            window.addEventListener("keyup", e => {
                if (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"].includes(e.key)) {
                    direction = null;
                }
            });

            window.addEventListener("blur", () => {
                direction = null;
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

        import random

        palabras = [
            "SEPTIEMBRE", "RECUERDOS", "ABRAZO", "SONRISA",
            "MUSICA", "CAFE", "AVENTURA", "AMOR", "MOMENTOS", "SORPRESA"
        ]
        etiquetas = {
            "SEPTIEMBRE": "SEPTIEMBRE",
            "RECUERDOS": "RECUERDOS",
            "ABRAZO": "ABRAZO",
            "SONRISA": "SONRISA",
            "MUSICA": "MÚSICA",
            "CAFE": "CAFÉ",
            "AVENTURA": "AVENTURA",
            "AMOR": "AMOR",
            "MOMENTOS": "MOMENTOS",
            "SORPRESA": "SORPRESA"
        }
        TAM = 12

        def crear_sopa():
            tablero = [["" for _ in range(TAM)] for _ in range(TAM)]
            direcciones = [
                (0, 1), (0, -1), (1, 0), (-1, 0),
                (1, 1), (1, -1), (-1, 1), (-1, -1)
            ]
            orden = sorted(palabras, key=len, reverse=True)

            def colocar(indice):
                if indice == len(orden):
                    return True

                palabra = orden[indice]
                opciones = []
                for df, dc in direcciones:
                    for fila in range(TAM):
                        for columna in range(TAM):
                            ff = fila + df * (len(palabra) - 1)
                            fc = columna + dc * (len(palabra) - 1)
                            if not (0 <= ff < TAM and 0 <= fc < TAM):
                                continue
                            posiciones = [
                                (fila + i * df, columna + i * dc)
                                for i in range(len(palabra))
                            ]
                            if all(
                                tablero[f][c] in ("", letra)
                                for (f, c), letra in zip(posiciones, palabra)
                            ):
                                opciones.append(posiciones)

                random.shuffle(opciones)
                for posiciones in opciones:
                    anteriores = [tablero[f][c] for f, c in posiciones]
                    for (f, c), letra in zip(posiciones, palabra):
                        tablero[f][c] = letra

                    if colocar(indice + 1):
                        return True

                    for (f, c), anterior in zip(posiciones, anteriores):
                        tablero[f][c] = anterior

                return False

            if not colocar(0):
                raise RuntimeError("No se pudo generar la sopa de letras.")

            alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            for f in range(TAM):
                for c in range(TAM):
                    if not tablero[f][c]:
                        tablero[f][c] = random.choice(alfabeto)
            return tablero

        if "d5_tablero" not in st.session_state:
            st.session_state.d5_tablero = crear_sopa()
            st.session_state.d5_encontradas = []
            st.session_state.d5_posiciones_encontradas = {}
            st.session_state.d5_inicio = None
            st.session_state.d5_mensaje = ""

        st.markdown("""
        <div style="
            background:linear-gradient(145deg,#20382D,#142A21);
            border:1px solid #C9A96A;border-radius:18px;
            padding:20px 14px;text-align:center;margin-bottom:14px;">
            <div style="font-size:30px;">🔎</div>
            <h2 style="color:#E8D5AE;font-family:Georgia;margin:8px 0;">
                Encuentra las palabras secretas
            </h2>
            <p style="color:#F1E8D5;line-height:1.6;margin-bottom:0;">
                Diez palabras están escondidas en el tablero.
                Encuéntralas para descubrir tu siguiente sorpresa.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if "d5_posiciones_encontradas" not in st.session_state:
            st.session_state.d5_posiciones_encontradas = {}

        encontradas = st.session_state.d5_encontradas
        tablero = st.session_state.d5_tablero
        posiciones_marcadas = {
            tuple(pos)
            for posiciones in st.session_state.d5_posiciones_encontradas.values()
            for pos in posiciones
        }

        st.markdown(
            f"**Palabras encontradas: {len(encontradas)} de {len(palabras)}**"
        )
        st.progress(len(encontradas) / len(palabras))

        cols_lista = st.columns(2)
        for i, palabra in enumerate(palabras):
            texto = etiquetas[palabra]
            with cols_lista[i % 2]:
                if palabra in encontradas:
                    st.markdown(f"<span style='color:#C9A96A'>✓ {texto}</span>", unsafe_allow_html=True)
                else:
                    st.markdown(f"▫️ {texto}")

        st.markdown("---")
        st.markdown(
            "<p style='text-align:center;color:#C9A96A;'>"
            "Selecciona la primera letra y luego la última. "
            "Las palabras pueden estar al revés o en diagonal.</p>",
            unsafe_allow_html=True
        )

        st.markdown("""
        <style>
        div[data-testid="stButton"] button {
            min-height:31px !important;
            height:31px !important;
            padding:0 !important;
            font-size:12px !important;
            border-radius:5px !important;
            min-width:0 !important;
        }
        div[data-testid="stButton"] button[kind="primary"] {
            background: #C9A96A !important;
            border: 1px solid #E8D5AE !important;
            color: #142A21 !important;
            font-weight: 800 !important;
        }
        @media (max-width: 600px) {
            div[data-testid="stHorizontalBlock"] { gap: 2px !important; }
        }
        </style>
        """, unsafe_allow_html=True)

        for f in range(TAM):
            columnas = st.columns(TAM, gap="small")
            for c in range(TAM):
                with columnas[c]:
                    marcada = (f, c) in posiciones_marcadas
                    if st.button(
                        tablero[f][c],
                        key=f"d5_celda_{f}_{c}",
                        type="primary" if marcada else "secondary",
                        use_container_width=True
                    ):
                        inicio = st.session_state.d5_inicio
                        if inicio is None:
                            st.session_state.d5_inicio = (f, c)
                            st.session_state.d5_mensaje = "Ahora selecciona la última letra."
                        else:
                            fi, ci = inicio
                            df, dc = f - fi, c - ci
                            es_linea = (
                                (df == 0 and dc != 0)
                                or (dc == 0 and df != 0)
                                or (abs(df) == abs(dc) and df != 0)
                            )
                            palabra_seleccionada = ""
                            if es_linea:
                                pasos = max(abs(df), abs(dc))
                                paso_f = 0 if df == 0 else (1 if df > 0 else -1)
                                paso_c = 0 if dc == 0 else (1 if dc > 0 else -1)
                                palabra_seleccionada = "".join(
                                    tablero[fi + i * paso_f][ci + i * paso_c]
                                    for i in range(pasos + 1)
                                )

                            hallada = next((p for p in palabras
                                if p not in encontradas
                                and palabra_seleccionada in (p, p[::-1])), None)

                            if hallada:
                                encontradas.append(hallada)
                                st.session_state.d5_encontradas = encontradas
                                if es_linea:
                                    posiciones_palabra = [
                                        (fi + i * paso_f, ci + i * paso_c)
                                        for i in range(pasos + 1)
                                    ]
                                    st.session_state.d5_posiciones_encontradas[hallada] = posiciones_palabra
                                st.session_state.d5_mensaje = f"¡Encontraste {etiquetas[hallada]}! ♥"
                            else:
                                st.session_state.d5_mensaje = "Esa selección no coincide. Inténtalo otra vez."

                            st.session_state.d5_inicio = None
                        st.rerun()

        if st.session_state.d5_mensaje:
            st.info(st.session_state.d5_mensaje)

        if len(encontradas) == len(palabras):
            st.session_state.dia5_completado = True
            st.balloons()
            st.markdown("""
            <div style="background:linear-gradient(145deg,#20382D,#142A21);
                border:1px solid #C9A96A;border-radius:18px;padding:24px 15px;
                text-align:center;margin-top:18px;">
                <div style="font-size:38px;">🎁</div>
                <h2 style="color:#E8D5AE;font-family:Georgia;">¡Lo encontraste todo!</h2>
                <p style="color:#F1E8D5;line-height:1.7;">
                    Has descubierto las diez palabras. Tu siguiente sorpresa
                    te espera en el Día 6.
                </p>
            </div>
            """, unsafe_allow_html=True)
            st.success("Día 5 completado. ¡El Día 6 ya está desbloqueado!")

        if st.button("↻ Reiniciar sopa de letras", key="d5_reiniciar"):
            st.session_state.d5_tablero = crear_sopa()
            st.session_state.d5_encontradas = []
            st.session_state.d5_posiciones_encontradas = {}
            st.session_state.d5_inicio = None
            st.session_state.d5_mensaje = ""
            st.session_state.dia5_completado = False
            st.rerun()


    elif dia == 6:

        if not st.session_state.get("dia5_completado", False):
            st.warning("Esta sorpresa todavía está cerrada. Primero debes completar el Día 5.")
        else:
            if "d6_cajas_abiertas" not in st.session_state:
                st.session_state.d6_cajas_abiertas = []

            # Compatibilidad si quedó guardado el contador de la versión anterior.
            if isinstance(st.session_state.d6_cajas_abiertas, int):
                cantidad_anterior = st.session_state.d6_cajas_abiertas
                st.session_state.d6_cajas_abiertas = list(range(1, cantidad_anterior + 1))

            abiertas = st.session_state.d6_cajas_abiertas
            total = 12

            st.markdown("""
            <style>
            @keyframes flotar-regalo {
                0%, 100% { transform: translateY(0) rotate(-2deg); }
                50% { transform: translateY(-9px) rotate(2deg); }
            }
            .regalo-dia6 {
                text-align:center;
                font-size: clamp(43px, 10vw, 58px);
                line-height:1.2;
                padding:10px 0 5px;
                animation: flotar-regalo 5.5s ease-in-out infinite;
                filter: drop-shadow(0 5px 5px rgba(0,0,0,.22));
            }
            .caja-dia6 {
                background:linear-gradient(145deg,#203B30,#172D24);
                border:1px solid #C9A96A;
                border-radius:18px;
                padding:12px 8px 10px;
                margin:5px 0 8px;
                box-shadow:0 5px 14px rgba(0,0,0,.18);
            }
            .caja-dia6 p {
                color:#F4EBD8 !important;
                text-align:center;
                margin:3px 0 0;
                font-family:Georgia,serif;
                font-size:14px;
            }
            .carta-dia6 {
                width:100%; max-width:680px; box-sizing:border-box;
                margin:18px auto; padding:clamp(20px,5vw,34px);
                background:#FFF9EC;
                border:2px solid #B99659;
                border-radius:16px;
                color:#26382D !important;
                font-family:Georgia,serif;
                box-shadow:0 10px 28px rgba(0,0,0,.28);
                overflow-wrap:anywhere;
            }
            .carta-dia6 h2 {
                color:#762D3D !important;
                text-align:center;
                font-family:Georgia,serif;
                font-size:clamp(23px,5vw,30px);
                line-height:1.3;
                margin:12px 0 22px;
            }
            .carta-dia6 p {
                color:#26382D !important;
                font-size:clamp(16px,4vw,18px);
                line-height:1.9;
                text-align:left;
                margin:0 0 17px;
            }
            </style>
            <div style="text-align:center;padding:12px 8px 4px;">
                <h2 style="color:#E8D5AE;font-family:Georgia,serif;">Una sorpresa dentro de otra...</h2>
                <p style="color:#F1E8D5;line-height:1.7;">
                    Doce cajitas te separan de algo que quiero decirte.<br>
                    Ábrelas todas, una por una.
                </p>
            </div>
            """, unsafe_allow_html=True)

            st.progress(len(abiertas) / total, text=f"{len(abiertas)} de {total} cajitas abiertas")

            if len(abiertas) < total:
                st.markdown("<p style='text-align:center;color:#E8D5AE;font-family:Georgia,serif;'>Toca una cajita para descubrirla</p>", unsafe_allow_html=True)
                for fila in range(6):
                    cols = st.columns(2)
                    for columna in range(2):
                        numero = fila * 2 + columna + 1
                        with cols[columna]:
                            esta_abierta = numero in abiertas
                            emoji = "🎀" if esta_abierta else "🎁"
                            etiqueta = "¡Abierta!" if esta_abierta else f"Caja {numero}"
                            retraso = (numero % 6) * 0.35
                            st.markdown(f"""
                            <div class="caja-dia6">
                                <div class="regalo-dia6" style="animation-delay:{retraso}s">{emoji}</div>
                                <p>{etiqueta}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            if not esta_abierta:
                                if st.button("Abrir cajita", key=f"d6_caja_{numero}", use_container_width=True):
                                    st.session_state.d6_cajas_abiertas.append(numero)
                                    st.rerun()
                            else:
                                st.button("Descubierta ✓", key=f"d6_caja_lista_{numero}", disabled=True, use_container_width=True)
            else:
                st.balloons()
                st.markdown("""
                <div class="carta-dia6">
                    <div style="text-align:center;font-size:28px;color:#B08A4A;">✦ ❦ ✦</div>
                    <h2>Para ti, mi amor</h2>
                    <p>Mi amor, quiero decirte que cada momento contigo es maravilloso, cada risa, abrazo, beso, palabra son la muestra del amor que te tengo.</p>
                    <p>Soy tan afortunada por tenerte como mi compañero de vida, mi mejor amigo, mi novio.</p>
                    <p>Gracias por todo, shi?</p>
                    <p>No olvides que ante mis ojos tú eres la persona más espectacular y que para mí eres perfecto tal y como eres.</p>
                    <p style="margin-bottom:0;">Siempre te amaré y cada día te amo un poco más</p>
                    <div style="text-align:center;margin-top:24px;font-size:30px;color:#8A3044;">♥</div>
                    <p style="text-align:center;color:#76583D !important;font-size:15px;font-style:italic;margin:8px 0 0;">Con todo mi amor</p>
                </div>
                """, unsafe_allow_html=True)

            if abiertas:
                if st.button("↻ Volver a cerrar las cajitas", key="d6_reiniciar", use_container_width=True):
                    st.session_state.d6_cajas_abiertas = []
                    st.rerun()

    elif dia == 7:

        st.markdown("## 🌲 El bosque de nuestros recuerdos")
        st.markdown(
            "Un pequeño viaje por nuestro mundo. "
            "Encuentra los seis recuerdos y descubre quién te espera al final."
        )

        reloj_dia7 = """
        <div style="
            background:linear-gradient(135deg,#142A21,#263F32);
            padding:18px;
            border-radius:15px;
            text-align:center;
            color:#F1E8D5;
            border:1px solid #C9A96A;
            margin-bottom:15px;">
            <div style="font-size:13px;letter-spacing:2px;">
                NUESTRO TIEMPO JUNTOS
            </div>
            <div id="contador7" style="
                font-size:25px;
                font-weight:bold;
                color:#E8D5AE;
                margin-top:8px;">
                Cargando...
            </div>
            <div style="font-size:12px;margin-top:5px;">
                Desde aquel 7 de septiembre de 2025
            </div>
        </div>

        <script>
        function actualizarContador7(){
            const inicio = new Date("2025-09-07T00:00:00-06:00");
            const ahora = new Date();
            let diferencia = ahora - inicio;

            const dias = Math.floor(diferencia / 86400000);
            diferencia %= 86400000;

            const horas = Math.floor(diferencia / 3600000);
            diferencia %= 3600000;

            const minutos = Math.floor(diferencia / 60000);
            const segundos = Math.floor((diferencia % 60000) / 1000);

            document.getElementById("contador7").innerHTML =
                dias + " días · " + horas + " h · " +
                minutos + " min · " + segundos + " s";
        }

        actualizarContador7();
        setInterval(actualizarContador7,1000);
        </script>
        """

        st.components.v1.html(reloj_dia7, height=120)

        juego_dia7 = r"""
        <!DOCTYPE html>
        <html>
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
        <style>
        *{box-sizing:border-box}

        body{
            margin:0;
            background:#142A21;
            color:#F1E8D5;
            font-family:Arial,sans-serif;
            text-align:center;
        }

        #contenedor{
            max-width:700px;
            margin:auto;
            padding:8px;
        }

        canvas{
            width:100%;
            max-width:640px;
            border:3px solid #C9A96A;
            border-radius:12px;
            background:#31543A;
            image-rendering:pixelated;
            display:block;
            margin:auto;
            touch-action:none;
        }

        #estado{
            background:#20392D;
            padding:12px;
            border-radius:10px;
            margin:10px 0;
            font-size:14px;
        }

        #dialogo{
            background:#F1E8D5;
            color:#20392D;
            padding:14px;
            border-radius:12px;
            min-height:55px;
            margin:10px 0;
            font-size:14px;
            line-height:1.5;
        }

        button{
            background:#C9A96A;
            color:#142A21;
            border:0;
            padding:12px 18px;
            border-radius:10px;
            font-weight:bold;
            cursor:pointer;
            margin:4px;
        }

        .controles{
            display:grid;
            grid-template-columns:repeat(3,60px);
            grid-template-rows:repeat(2,52px);
            justify-content:center;
            gap:6px;
            margin:12px auto;
            touch-action:none;
            user-select:none;
            -webkit-user-select:none;
        }

        .controles button{
            margin:0;
            padding:5px;
            font-size:23px;
            touch-action:none;
            user-select:none;
            -webkit-user-select:none;
            -webkit-touch-callout:none;
            -webkit-tap-highlight-color:transparent;
        }

        #arriba{grid-column:2;grid-row:1}
        #izquierda{grid-column:1;grid-row:2}
        #abajo{grid-column:2;grid-row:2}
        #derecha{grid-column:3;grid-row:2}

        #final{
            display:none;
            background:#20392D;
            border:1px solid #C9A96A;
            border-radius:15px;
            padding:20px;
            margin-top:15px;
            line-height:1.7;
        }
        </style>
        </head>

        <body>
        <div id="contenedor">

            <div id="estado">
                🍂 Recuerdos encontrados: <span id="cuenta">0</span>/6
                <br>
                <small>Explora el bosque y encuentra los objetos escondidos.</small>
            </div>

            <canvas id="juego" width="640" height="420"></canvas>

            <div class="controles">
                <button id="arriba">⬆️</button>
                <button id="izquierda">⬅️</button>
                <button id="abajo">⬇️</button>
                <button id="derecha">➡️</button>
            </div>

            <button onclick="interactuar()">♡ INTERACTUAR</button>

            <div id="dialogo">
                🦊 Usa las flechas para explorar. Acércate a los objetos para recogerlos.
            </div>

            <div id="final">
                <div style="font-size:55px">🦊 🦉</div>
                <h2 style="color:#E8D5AE">¡Por fin nos encontramos!</h2>
                <p>
                    Después de recorrer todo este bosque,
                    encontraste cada uno de nuestros recuerdos.
                </p>
                <p>
                    Y es que, entre tantos caminos que existen,
                    qué bonito que nuestros caminos se hayan encontrado.
                </p>
                <p>
                    Gracias por cada momento, cada aventura
                    y cada recuerdo que todavía nos falta vivir.
                </p>
                <p>
                    Feliz año y tres meses amor, el reloj de arriba cuenta los dias,
                    horas, minutos y segundos estando juntos.
                </p>
                <p>
                    Te amoo muchísimo. ❤️
                </p>
            </div>

        </div>

        <script>
        const canvas=document.getElementById("juego");
        const ctx=canvas.getContext("2d");

        const T=32;
        const W=40;
        const H=28;

        let mapa=[];
        let camX=0,camY=0;
        let encontrados=0;
        let terminado=false;

        const jugador={
            x:3*T,
            y:3*T,
            velocidad:2.5,
            direccion:"abajo",
            paso:0
        };

        const recuerdos=[
            {x:7,y:5,texto:"Nuestro primer encuentro. Un día que terminó siendo el comienzo de algo muy bonito.",emoji:"🌷"},
            {x:15,y:4,texto:"Las primeras risas y esas conversaciones que hacían que el tiempo pasara volando.",emoji:"💌"},
            {x:22,y:9,texto:"Cada aventura juntos se convirtió en un recuerdo que guardo con muchísimo cariño.",emoji:"⭐"},
            {x:8,y:17,texto:"Los pequeños detalles también hacen grandes historias.",emoji:"🎀"},
            {x:19,y:21,texto:"Gracias por acompañarme y hacer especiales mis días.",emoji:"🧸"},
            {x:29,y:17,texto:"Y todavía nos quedan muchísimos caminos por recorrer juntos.",emoji:"❤️"}
        ];

        const arboles=[
            [4,2],[5,2],[6,2],[11,3],[12,3],[13,3],
            [18,2],[19,2],[20,2],[25,3],[26,3],[27,3],
            [32,3],[33,3],[34,3],[37,5],[38,5],
            [3,9],[4,9],[5,9],[11,9],[12,9],
            [16,12],[17,12],[18,12],[25,12],[26,12],
            [32,12],[33,12],[34,12],[5,14],[6,14],
            [12,16],[13,16],[14,16],[22,15],[23,15],
            [30,14],[31,14],[36,16],[37,16],
            [3,21],[4,21],[5,21],[12,23],[13,23],
            [24,23],[25,23],[35,22],[36,22]
        ];

        function crearMapa(){
            for(let y=0;y<H;y++){
                mapa[y]=[];
                for(let x=0;x<W;x++){
                    mapa[y][x]="pasto";
                }
            }

            function camino(x1,y1,x2,y2){
                let x=x1,y=y1;
                while(x!==x2){
                    mapa[y][x]="camino";
                    x+=x<x2?1:-1;
                }
                while(y!==y2){
                    mapa[y][x]="camino";
                    y+=y<y2?1:-1;
                }
                mapa[y][x]="camino";
            }

            camino(3,3,7,5);
            camino(7,5,15,4);
            camino(15,4,22,9);
            camino(22,9,29,17);
            camino(29,17,19,21);
            camino(19,21,8,17);
            camino(29,17,34,23);

            // Senderos secundarios
            camino(7,5,7,17);
            camino(15,4,15,10);
            camino(22,9,19,21);
            camino(29,17,34,23);

            // Puente y zona final
            camino(34,23,35,24);
            camino(35,24,34,25);

            for(let y=0;y<H;y++){
                for(let x=0;x<W;x++){
                    if(x===0||y===0||x===W-1||y===H-1){
                        mapa[y][x]="arbol";
                    }
                }
            }

            arboles.forEach(([x,y])=>{
                if(mapa[y][x]!=="camino") mapa[y][x]="arbol";
            });
        }

        crearMapa();

        function bloqueado(x,y){
            const tx=Math.floor(x/T);
            const ty=Math.floor(y/T);
            if(tx<0||ty<0||tx>=W||ty>=H)return true;
            return mapa[ty][tx]==="arbol";
        }

        function mover(dx,dy){
            if(terminado)return;

            const nx=jugador.x+dx*jugador.velocidad;
            const ny=jugador.y+dy*jugador.velocidad;

            if(!bloqueado(nx+8,ny+8)&&!bloqueado(nx+24,ny+24)){
                jugador.x=nx;
                jugador.y=ny;
                jugador.paso+=0.2;
            }

            if(dx<0)jugador.direccion="izquierda";
            if(dx>0)jugador.direccion="derecha";
            if(dy<0)jugador.direccion="arriba";
            if(dy>0)jugador.direccion="abajo";
        }

        let teclas={};

        document.addEventListener("keydown",e=>{
            teclas[e.key.toLowerCase()]=true;

            if(["ArrowUp","ArrowDown","ArrowLeft","ArrowRight"," "].includes(e.key)){
                e.preventDefault();
            }
        });

        document.addEventListener("keyup",e=>{
            teclas[e.key.toLowerCase()]=false;
        });

        // CONTROLES PARA CELULAR Y COMPUTADORA
        function configurarBoton(id){
            const b=document.getElementById(id);

            const equivalencias={
                arriba:"arrowup",
                abajo:"arrowdown",
                izquierda:"arrowleft",
                derecha:"arrowright"
            };

            const tecla=equivalencias[id];

            b.addEventListener("pointerdown",e=>{
                e.preventDefault();
                teclas[tecla]=true;

                if(b.setPointerCapture){
                    b.setPointerCapture(e.pointerId);
                }
            });

            function soltar(e){
                if(e)e.preventDefault();
                teclas[tecla]=false;
            }

            b.addEventListener("pointerup",soltar);
            b.addEventListener("pointercancel",soltar);
            b.addEventListener("lostpointercapture",soltar);
        }

        configurarBoton("arriba");
        configurarBoton("abajo");
        configurarBoton("izquierda");
        configurarBoton("derecha");

        function dialogo(texto){
            document.getElementById("dialogo").innerText=texto;
        }

        function interactuar(){
            if(terminado)return;

            const px=Math.floor((jugador.x+16)/T);
            const py=Math.floor((jugador.y+16)/T);

            const cerca=recuerdos.find(r=>
                !r.encontrado&&Math.abs(r.x-px)<=1&&Math.abs(r.y-py)<=1
            );

            if(cerca){
                cerca.encontrado=true;
                encontrados++;
                document.getElementById("cuenta").innerText=encontrados;
                dialogo(cerca.emoji+" "+cerca.texto);

                if(encontrados===6){
                    dialogo("¡Encontraste los seis recuerdos! Ahora busca el claro del bosque. Alguien te está esperando... 🦉");
                }
                return;
            }

            if(Math.abs(34-px)<=2&&Math.abs(23-py)<=2){
                if(encontrados===6){
                    terminar();
                }else{
                    dialogo("🦉 El búho te espera, pero todavía faltan "+(6-encontrados)+" recuerdos por encontrar.");
                }
                return;
            }

            dialogo("El bosque guarda muchos secretos. Sigue explorando... 🌿");
        }

        function dibujarArbol(x,y){
            ctx.fillStyle="#68472F";
            ctx.fillRect(x+12,y+17,9,15);

            ctx.fillStyle="#17452D";
            ctx.fillRect(x+3,y+3,26,22);

            ctx.fillStyle="#28613B";
            ctx.fillRect(x+7,y,18,23);

            ctx.fillStyle="#39734A";
            ctx.fillRect(x+10,y+4,6,5);
        }

        function dibujarZorrito(x,y){
            const salto=Math.sin(jugador.paso)*2;

            ctx.save();
            ctx.translate(x,y+salto);

            // Cola
            ctx.fillStyle="#D77B36";
            ctx.beginPath();
            ctx.ellipse(8,20,10,6,-0.6,0,Math.PI*2);
            ctx.fill();

            // Cuerpo
            ctx.fillStyle="#E88C42";
            ctx.fillRect(10,13,16,16);

            // Cabeza
            ctx.fillStyle="#E88C42";
            ctx.fillRect(10,2,19,17);

            // Orejas
            ctx.beginPath();
            ctx.moveTo(11,5);
            ctx.lineTo(12,-5);
            ctx.lineTo(19,4);
            ctx.fill();

            ctx.beginPath();
            ctx.moveTo(23,4);
            ctx.lineTo(29,-5);
            ctx.lineTo(29,8);
            ctx.fill();

            // Hocico
            ctx.fillStyle="#F1DCC1";
            ctx.fillRect(18,11,13,7);
            ctx.fillRect(21,16,8,4);

            // Ojos
            ctx.fillStyle="#1B211B";
            ctx.fillRect(17,9,3,3);
            ctx.fillRect(26,9,3,3);
            ctx.fillRect(27,14,3,3);

            ctx.restore();
        }

        function dibujarBuho(x,y){
            ctx.fillStyle="#8B6847";
            ctx.fillRect(x+8,y+8,18,23);

            ctx.beginPath();
            ctx.moveTo(x+8,y+12);
            ctx.lineTo(x+6,y);
            ctx.lineTo(x+17,y+8);
            ctx.fill();

            ctx.beginPath();
            ctx.moveTo(x+25,y+8);
            ctx.lineTo(x+32,y);
            ctx.lineTo(x+27,y+15);
            ctx.fill();

            ctx.fillStyle="#F1E8D5";
            ctx.fillRect(x+10,y+12,7,8);
            ctx.fillRect(x+19,y+12,7,8);

            ctx.fillStyle="#1B211B";
            ctx.fillRect(x+13,y+15,3,3);
            ctx.fillRect(x+22,y+15,3,3);

            ctx.fillStyle="#C9A96A";
            ctx.fillRect(x+17,y+20,5,4);
        }

        function dibujar(){
            ctx.clearRect(0,0,canvas.width,canvas.height);

            camX=Math.max(0,Math.min(W*T-canvas.width,
                jugador.x-canvas.width/2));

            camY=Math.max(0,Math.min(H*T-canvas.height,
                jugador.y-canvas.height/2));

            ctx.save();
            ctx.translate(-camX,-camY);

            for(let y=0;y<H;y++){
                for(let x=0;x<W;x++){
                    const px=x*T,py=y*T;

                    ctx.fillStyle=mapa[y][x]==="camino"?"#B69B70":"#315B3C";
                    ctx.fillRect(px,py,T,T);

                    if(mapa[y][x]==="pasto"&&(x+y)%4===0){
                        ctx.fillStyle="#49794A";
                        ctx.fillRect(px+7,py+9,3,3);
                    }

                    if(mapa[y][x]==="arbol"){
                        dibujarArbol(px,py);
                    }
                }
            }

            // Flores
            for(let i=0;i<45;i++){
                const x=(i*71+45)%(W*T);
                const y=(i*43+80)%(H*T);

                if(mapa[Math.floor(y/T)][Math.floor(x/T)]==="pasto"){
                    ctx.fillStyle=i%2===0?"#E8C5C2":"#F1DCA0";
                    ctx.fillRect(x,y,4,4);
                }
            }

            // Recuerdos
            recuerdos.forEach(r=>{
                if(!r.encontrado){
                    ctx.font="23px Arial";
                    ctx.fillText(r.emoji,r.x*T+4,r.y*T+25);
                }
            });

            // Claro final
            ctx.fillStyle="#547B4A";
            ctx.beginPath();
            ctx.arc(34*T+16,23*T+16,48,0,Math.PI*2);
            ctx.fill();

            dibujarBuho(34*T+4,23*T-5);
            dibujarZorrito(jugador.x,jugador.y);

            ctx.restore();
        }

        function terminar(){
            if(terminado)return;

            terminado=true;
            document.getElementById("final").style.display="block";
            dialogo("Llegaste hasta mí. Y este es el comienzo de una nueva aventura. ❤️");
        }

        function bucle(){
            if(teclas["arrowup"]||teclas["w"])mover(0,-1);
            if(teclas["arrowdown"]||teclas["s"])mover(0,1);
            if(teclas["arrowleft"]||teclas["a"])mover(-1,0);
            if(teclas["arrowright"]||teclas["d"])mover(1,0);

            dibujar();
            requestAnimationFrame(bucle);
        }

        bucle();
        </script>
        </body>
        </html>
        """

        st.components.v1.html(juego_dia7, height=850, scrolling=True)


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
