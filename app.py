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

        st.markdown("## Nuestro tiempo")
        st.markdown("Desde el 7 de septiembre de 2025...")

        st.components.v1.html("""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            * { box-sizing:border-box; }
            html,body { margin:0;padding:0;width:100%;background:transparent; }
            body { font-family:Georgia,serif;color:#F1E8D5;text-align:center; }
            .wrap { max-width:620px;margin:auto; }
            .clock { background:linear-gradient(145deg,#203B30,#142A21);border:2px solid #B69B75;border-radius:18px;padding:20px 12px;margin-bottom:16px; }
            .clock-title { color:#D7BD91;font-size:20px;margin-bottom:14px; }
            .counter { display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px; }
            .unit { min-width:0;background:#F1E8D5;color:#263D32;border-radius:10px;padding:11px 4px; }
            .number { font-size:clamp(19px,5vw,27px);font-weight:bold;overflow-wrap:anywhere; }
            .label { font-size:10px;margin-top:5px;text-transform:uppercase; }
            .clock-note { color:#E8DCC5;font-style:italic;margin-top:15px;font-size:13px; }
            .game { background:linear-gradient(160deg,#1C382C,#10251D);border:1px solid #C9A96A;border-radius:18px;padding:17px 13px;overflow:hidden; }
            h2 { color:#E8D5AE;font-size:23px;margin:4px 0 8px; }
            .intro { color:#E8E0D2;line-height:1.6;font-size:14px; }
            .scene { min-height:245px;margin:14px 0;padding:15px 10px;border-radius:14px;background:radial-gradient(circle at 50% 20%,#345342,#172D24 72%);border:1px solid rgba(201,169,106,.45); }
            .characters { display:flex;justify-content:center;align-items:center;gap:38px;margin:4px 0 14px; }
            .character { display:inline-block;font-size:48px;filter:drop-shadow(0 0 12px rgba(232,213,174,.45));animation:floaty 2.2s ease-in-out infinite; }
            .character.fox { animation:foxHop 1.25s ease-in-out infinite; }
            .character.owl { animation:owlFloat 2.7s ease-in-out infinite; }
            .cast { display:flex;justify-content:space-around;align-items:center;max-width:270px;margin:2px auto 12px; }
            .cast .character { font-size:36px; }
            .scene { position:relative;isolation:isolate; }
            .scene:before,.scene:after { content:'✦';position:absolute;color:#E8D5AE;opacity:.65;z-index:-1;animation:twinkle 2.4s ease-in-out infinite; }
            .scene:before { top:18px;left:12%;font-size:19px; }
            .scene:after { top:48px;right:13%;font-size:14px;animation-delay:1s; }
            .forest-glow { position:absolute;width:120px;height:120px;border-radius:50%;background:rgba(201,169,106,.12);filter:blur(24px);top:18px;left:calc(50% - 60px);z-index:-1;animation:glow 4s ease-in-out infinite; }
            .spark { display:inline-block;animation:twinkle 1.6s ease-in-out infinite; }
            .stars { color:#E8C77B;letter-spacing:7px;font-size:20px; }
            .mission-title { color:#E8D5AE;font-size:18px;margin:8px 0; }
            .mission-text { color:#F1E8D5;font-size:14px;line-height:1.6; }
            .choices { display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;margin:15px auto 4px;max-width:440px; }
            button { font-family:Georgia,serif;cursor:pointer;border:1px solid #C9A96A;border-radius:11px;background:#641E28;color:#F5E8D3;padding:12px 9px;font-size:14px;min-height:44px; }
            button:active { transform:scale(.98); }
            button:disabled { opacity:.55;cursor:default; }
            .progress { height:7px;background:#425647;border-radius:20px;overflow:hidden;margin:12px 0 16px; }
            .bar { height:100%;width:0;background:linear-gradient(90deg,#B58B4C,#E8D5AE);transition:width .4s; }
            .tiny { color:#D8C8A5;font-size:12px;margin-top:9px; }
            .fireflies { display:grid;grid-template-columns:repeat(4,1fr);gap:10px;max-width:330px;margin:17px auto; }
            .firefly { background:#294735;border:1px solid #9D895C;border-radius:50%;font-size:24px;padding:9px 0;min-height:52px;box-shadow:0 0 12px rgba(232,213,174,.12);animation:fireflyFloat 2s ease-in-out infinite; }
            .firefly:nth-child(3n) { animation-delay:.5s; }
            .firefly:nth-child(2n) { animation-delay:1s; }
            .firefly.found { background:#D8BD7B;color:#20382D; }
            .memory-grid { display:grid;grid-template-columns:repeat(3,1fr);gap:8px;max-width:390px;margin:15px auto; }
            .memory { min-height:64px;font-size:24px;background:#E8DCC5;color:#263D32;border:1px solid #C9A96A; }
            .memory.open { background:#D7BD91;color:#20382D; }
            .maze { display:grid;grid-template-columns:repeat(7,1fr);gap:4px;max-width:300px;margin:14px auto; }
            .cell { aspect-ratio:1/1;min-height:30px;padding:0;border-radius:6px;background:#D8D0B9;color:#20382D;font-size:19px; }
            .cell.wall { background:#304A3A;border-color:#526B50; }
            .cell.path { background:#E8DCC5; }
            .cell.player { background:#C9A96A;animation:foxHop .55s ease-in-out infinite;box-shadow:0 0 13px #E8D5AE; }
            .cell.goal { background:#762D3D;animation:glow 2s ease-in-out infinite; }
            .pad { display:grid;grid-template-columns:repeat(3,52px);gap:6px;justify-content:center;margin:12px auto; }
            .pad button { padding:7px 0;font-size:19px;min-height:42px; }
            .final { animation:appear .9s ease both; }
            .final h2 { font-size:26px; }
            .letter { background:#FFF8E9;color:#26382D;border:2px solid #C9A96A;border-radius:14px;padding:20px 16px;margin-top:15px;text-align:left;line-height:1.8;font-size:15px; }
            .letter h3 { color:#762D3D;text-align:center;font-size:23px;margin-top:0; }
            @keyframes appear { from{opacity:0;transform:translateY(22px) scale(.94);filter:blur(4px)} to{opacity:1;transform:translateY(0) scale(1);filter:blur(0)} }
            @keyframes floaty { 0%,100%{transform:translateY(0) rotate(-4deg)} 50%{transform:translateY(-10px) rotate(4deg)} }
            @keyframes foxHop { 0%,100%{transform:translateY(0) rotate(-3deg)} 50%{transform:translateY(-8px) rotate(3deg)} }
            @keyframes owlFloat { 0%,100%{transform:translateY(0) rotate(3deg)} 50%{transform:translateY(-12px) rotate(-3deg)} }
            @keyframes twinkle { 0%,100%{opacity:.2;transform:scale(.8)} 50%{opacity:1;transform:scale(1.35)} }
            @keyframes glow { 0%,100%{opacity:.45;transform:scale(.9)} 50%{opacity:1;transform:scale(1.12)} }
            @keyframes fireflyFloat { 0%,100%{transform:translateY(0);box-shadow:0 0 7px rgba(232,213,174,.12)} 50%{transform:translateY(-6px);box-shadow:0 0 18px rgba(232,213,174,.55)} }
            @keyframes reveal { 0%{transform:scale(.2) rotate(-18deg);opacity:0} 65%{transform:scale(1.18) rotate(5deg);opacity:1} 100%{transform:scale(1)} }
            @media(max-width:480px) {
                .counter { grid-template-columns:repeat(2,minmax(0,1fr)); }
                .game { padding:14px 9px; }
                .scene { padding:12px 7px; }
                .choices { gap:7px; }
                .choices button { font-size:13px;padding:11px 6px; }
                .maze { max-width:270px;gap:3px; }
                .cell { min-height:28px;font-size:17px; }
            }
        </style>
        </head>
        <body>
        <div class="wrap">
            <div class="clock">
                <div class="clock-title">✦ Nuestro tiempo juntos ✦</div>
                <div class="counter">
                    <div class="unit"><div class="number" id="days">0</div><div class="label">Días</div></div>
                    <div class="unit"><div class="number" id="hours">00</div><div class="label">Horas</div></div>
                    <div class="unit"><div class="number" id="minutes">00</div><div class="label">Minutos</div></div>
                    <div class="unit"><div class="number" id="seconds">00</div><div class="label">Segundos</div></div>
                </div>
                <div class="clock-note">Un año y tres meses de recuerdos... y el reloj sigue contando.</div>
            </div>

            <div class="game">
                <div class="characters"><span class="character fox">🦊</span><span class="character owl">🦉</span></div>
                <h2>Una historia que sigue escribiéndose</h2>
                <div class="intro">Una noche, el bosque despertó lleno de luces. El zorrito recibió un mapa misterioso: al final del sendero encontraría una sorpresa que la búho preparó especialmente para él...</div>
                <div class="tiny"><span class="spark">✧</span> Una aventura de recuerdos, magia y pequeñas sorpresas <span class="spark">✧</span></div>
                <div class="progress"><div class="bar" id="bar"></div></div>
                <div class="tiny" id="progressText">Capítulo 0 de 5</div>
                <div class="scene" id="scene"></div>
            </div>
        </div>
        <script>
        // Reloj: desde el día en que comenzó su historia.
        function updateClock(){
            const start = new Date(2025,8,7,0,0,0);
            const diff = Math.max(0,Date.now()-start.getTime());
            document.getElementById('days').textContent=Math.floor(diff/86400000);
            document.getElementById('hours').textContent=String(Math.floor(diff%86400000/3600000)).padStart(2,'0');
            document.getElementById('minutes').textContent=String(Math.floor(diff%3600000/60000)).padStart(2,'0');
            document.getElementById('seconds').textContent=String(Math.floor(diff%60000/1000)).padStart(2,'0');
        }
        updateClock(); setInterval(updateClock,1000);

        let stage=0, fireflies=0, matched=[], firstCard=null, lockCards=false;
        const pairs=['🌙','⭐','🌲'];
        let deck=[];
        const scene=document.getElementById('scene');
        function progress(){document.getElementById('bar').style.width=(stage/5*100)+'%';document.getElementById('progressText').textContent='Capítulo '+stage+' de 5';}
        function next(){stage++;progress();render();}
        function render(){
            scene.classList.remove('final');
            if(stage===0){
                scene.innerHTML=`<div class="forest-glow"></div><div class="cast"><span class="character fox">🦊</span><span class="character owl">🦉</span></div><div class="stars">✦ ✧ ✦ ✧ ✦</div><div class="mission-title">Capítulo 1 · El día que empezó todo</div><div class="mission-text">La búho le pregunta al zorrito: ¿recuerdas qué día comenzó nuestra historia?</div><div class="choices"><button onclick="answer(0)">7 de septiembre de 2025</button><button onclick="answer(1)">14 de febrero de 2025</button><button onclick="answer(1)">7 de diciembre de 2025</button><button onclick="answer(1)">1 de enero de 2026</button></div><div class="tiny" id="feedback"></div>`;
            } else if(stage===1){
                scene.innerHTML=`<div class="forest-glow"></div><div class="cast"><span class="character fox">🦊</span><span class="character owl">🦉</span></div><div class="mission-title">Capítulo 2 · Las luces del bosque</div><div class="mission-text">La búho escondió cinco luciérnagas doradas. ¡Toca cinco para iluminar el camino!</div><div class="fireflies" id="fireflies"></div><div class="tiny" id="fireText">0 de 5 encontradas</div>`;
                const box=document.getElementById('fireflies');
                for(let i=0;i<12;i++){let b=document.createElement('button');b.className='firefly';b.textContent='✧';b.onclick=()=>{if(!b.classList.contains('found')){b.classList.add('found');b.textContent='✨';fireflies++;document.getElementById('fireText').textContent=fireflies+' de 5 encontradas';if(fireflies===5){document.getElementById('fireText').innerHTML='¡El bosque se iluminó! <button onclick="next()">Continuar</button>';}}};box.appendChild(b);}
            } else if(stage===2){
                scene.innerHTML=`<div class="forest-glow"></div><div class="cast"><span class="character fox">🦊</span><span class="character owl">🦉</span></div><div class="mission-title">Capítulo 3 · Recuerdos que combinan</div><div class="mission-text">Encuentra las tres parejas iguales para ayudar al zorrito a recordar el camino.</div><div class="memory-grid" id="memoryGrid"></div><div class="tiny" id="memoryText">Encuentra las 3 parejas.</div>`;
                deck=[...pairs,...pairs].sort(()=>Math.random()-.5);matched=[];firstCard=null;lockCards=false;
                const grid=document.getElementById('memoryGrid');
                deck.forEach((v,i)=>{let b=document.createElement('button');b.className='memory';b.textContent='?';b.onclick=()=>flip(i,b);grid.appendChild(b);});
            } else if(stage===3){
                scene.innerHTML=`<div class="forest-glow"></div><div class="cast"><span class="character fox">🦊</span><span class="character owl">🦉</span></div><div class="mission-title">Capítulo 4 · La pregunta de la búho</div><div class="mission-text">La búho tiene una adivinanza para el zorrito:<br><br><i>«No puedo guardarlo en una caja, pero puedo convertirlo en un recuerdo. No se detiene y nunca camina hacia atrás. ¿Qué soy?»</i></div><div class="choices"><button onclick="riddle(0)">El tiempo</button><button onclick="riddle(1)">Un árbol</button><button onclick="riddle(1)">Una estrella</button><button onclick="riddle(1)">Un libro</button></div><div class="tiny" id="riddleText"></div>`;
            } else if(stage===4){
                scene.innerHTML=`<div class="forest-glow"></div><div class="cast"><span class="character fox">🦊</span><span class="character owl">🦉</span></div><div class="mission-title">Capítulo 5 · Encuentra a la búho</div><div class="mission-text">El zorrito está cerca. Guíalo por el sendero hasta llegar a la búho. Usa las flechas del teclado o los botones.</div><div class="maze" id="maze"></div><div class="pad"><span></span><button onclick="move(0,-1)">↑</button><span></span><button onclick="move(-1,0)">←</button><button onclick="move(0,1)">↓</button><button onclick="move(1,0)">→</button></div><div class="tiny" id="mazeText">¡El zorrito puede lograrlo!</div>`;
                drawMaze();
            } else {
                scene.innerHTML=`<div class="final"><div class="characters"><span class="character fox" style="font-size:62px">🦊</span><span class="character owl" style="font-size:62px">🦉</span></div><div class="stars">✦ ✧ ✦ ✧ ✦</div><h2>¡Se encontraron!</h2><div class="mission-text">El zorrito llegó hasta la búho. Juntos descubrieron que lo más bonito del viaje no era llegar al final, sino cada momento compartido en el camino.</div><div style="font-size:42px;margin:14px;animation:reveal .9s ease both">💛✨💛</div><div class="letter"><h3>Felices 15 meses</h3><p>Un año y tres meses de historias, aprendizajes, risas y momentos que guardo con muchísimo cariño.</p><p>Si pudiera volver al principio y recorrer de nuevo este camino, elegiría descubrirlo contigo otra vez. Gracias por cada momento y por todo lo que todavía nos queda por vivir.</p><p>Que nuestro reloj siga sumando días, horas, minutos y segundos; todavía nos esperan muchísimas aventuras.</p><p style="text-align:center;color:#762D3D;font-size:22px;margin-bottom:0">Con cariño ♥</p></div></div>`;
            }
        }
        function answer(n){const f=document.getElementById('feedback');if(n===0){f.textContent='¡Exacto! Ese fue el comienzo de esta historia.';setTimeout(next,700);}else{f.textContent='Mmm... piensa en la fecha en que nos conocimos.';}}
        function flip(i,b){if(lockCards||matched.includes(i)||b.classList.contains('open'))return;b.classList.add('open');b.textContent=deck[i];if(firstCard===null){firstCard={i,b};return;}if(deck[firstCard.i]===deck[i]){matched.push(firstCard.i,i);firstCard=null;if(matched.length===6){document.getElementById('memoryText').innerHTML='¡Todas las parejas encontradas! <button onclick="next()">Continuar</button>';}}else{lockCards=true;let prev=firstCard;setTimeout(()=>{prev.b.classList.remove('open');prev.b.textContent='?';b.classList.remove('open');b.textContent='?';firstCard=null;lockCards=false;},750);}}
        function riddle(n){const t=document.getElementById('riddleText');if(n===0){t.innerHTML='¡Muy bien! El tiempo sigue avanzando y su reloj también. <button onclick="next()">Ir al último capítulo</button>';}else{t.textContent='No exactamente. Piensa en algo que siempre avanza.';}}
        const mazeMap=[
            [0,0,1,0,0,0,0],
            [1,0,1,0,1,1,0],
            [0,0,0,0,0,1,0],
            [0,1,1,1,0,1,0],
            [0,0,0,1,0,0,0],
            [1,1,0,1,1,1,0],
            [0,0,0,0,0,0,0]
        ];
        let fox={x:0,y:0}; const owl={x:6,y:6};
        function drawMaze(){const el=document.getElementById('maze');el.innerHTML='';for(let y=0;y<7;y++){for(let x=0;x<7;x++){let b=document.createElement('div');b.className='cell '+(mazeMap[y][x]?'wall':'path');if(x===fox.x&&y===fox.y){b.className='cell player';b.textContent='🦊';}else if(x===owl.x&&y===owl.y){b.className='cell goal';b.textContent='🦉';}else if(mazeMap[y][x]){b.textContent='';}el.appendChild(b);}}}
        function move(dx,dy){const nx=fox.x+dx,ny=fox.y+dy;if(nx<0||nx>6||ny<0||ny>6||mazeMap[ny][nx]===1)return;fox={x:nx,y:ny};drawMaze();if(fox.x===owl.x&&fox.y===owl.y){document.getElementById('mazeText').innerHTML='¡Llegaste hasta la búho! <button onclick="next()">Descubrir sorpresa final</button>';}}
        document.addEventListener('keydown',e=>{const map={ArrowUp:[0,-1],ArrowDown:[0,1],ArrowLeft:[-1,0],ArrowRight:[1,0],w:[0,-1],s:[0,1],a:[-1,0],d:[1,0]};if(map[e.key]){e.preventDefault();move(...map[e.key]);}});
        progress();render();
        </script>
        </body>
        </html>
        """, height=1180, scrolling=True)


    elif dia == 8:

        st.components.v1.html(r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            * { box-sizing:border-box; }
            html,body { margin:0;padding:0;width:100%;background:transparent; }
            body { font-family:Georgia,serif;color:#F1E8D5;text-align:center; }
            .pixel-wrap { width:100%;max-width:570px;margin:0 auto;padding:8px 4px 16px; }
            .guide { display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 2px 12px;padding:9px 11px;background:#18372A;border:1px solid #C9A96A;border-radius:12px;text-align:left; }
            .guide-text { color:#E8D5AE;font-size:13px;line-height:1.4; }
            .guide img { width:78px;height:78px;object-fit:cover;border:2px solid #C9A96A;border-radius:9px;background:#F1E8D5;flex:none; }
            .toolbar { display:flex;justify-content:center;align-items:center;gap:8px;flex-wrap:wrap;margin:8px auto 13px; }
            .palette { display:flex;justify-content:center;gap:7px;flex-wrap:wrap;max-width:100%; }
            .swatch { width:32px;height:32px;min-width:32px;border:2px solid #D8C8A5;border-radius:8px;padding:0;cursor:pointer;box-shadow:0 2px 5px #0004;touch-action:manipulation; }
            .swatch.selected { outline:3px solid #E8D5AE;outline-offset:2px;transform:scale(1.08); }
            .tool { width:42px;height:38px;border:1px solid #C9A96A;border-radius:9px;background:#641E28;color:#F5E8D3;font-size:19px;cursor:pointer;touch-action:manipulation; }
            .tool.active { background:#B08A4A;color:#142A21; }
            .canvas-shell { width:100%;padding:9px;background:#142A21;border:2px solid #C9A96A;border-radius:13px;box-shadow:0 7px 18px #0005; }
            canvas { display:block;width:100%;height:auto;image-rendering:pixelated;touch-action:none;border-radius:3px; }
            .actions { display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin:14px auto 4px; }
            .action { border:1px solid #C9A96A;border-radius:10px;background:#641E28;color:#F5E8D3;padding:11px 16px;font-family:Georgia,serif;font-size:14px;min-height:43px;cursor:pointer; }
            .action:active,.tool:active { transform:scale(.97); }
            .frame-view { display:none;margin:10px auto 0;padding:12px;background:linear-gradient(135deg,#C9A96A,#806039,#E8D5AE,#806039);border-radius:5px;box-shadow:0 8px 22px #0006; }
            .frame-inner { padding:9px;background:#142A21;border:1px solid #E8D5AE; }
            .frame-view canvas { background:#F1E8D5; }
            .frame-view.visible { display:block; }
            @media(max-width:480px) {
                .pixel-wrap { padding-left:0;padding-right:0; }
                .canvas-shell { padding:5px; }
                .swatch { width:29px;height:29px;min-width:29px; }
                .toolbar { gap:9px; }
                .frame-view { padding:8px; }
                .frame-inner { padding:6px; }
                .guide img { width:68px;height:68px; }
            }
        </style>
        </head>
        <body>
        <div class="pixel-wrap">
            <div class="guide">
                <div class="guide-text">🦊 <b>Tu modelo de referencia</b><br>Colorea el zorrito siguiendo los colores que más te gusten.</div>
                <img alt="Zorrito pixel art de referencia" src="data:image/jpeg;base64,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">
            </div>
            <div class="toolbar">
                <div class="palette" id="palette"></div>
                <button class="tool active" id="paintTool" aria-label="Pintar" title="Pintar">✎</button>
                <button class="tool" id="eraseTool" aria-label="Borrar" title="Borrar">⌫</button>
            </div>
            <div class="canvas-shell" id="drawingShell">
                <canvas id="drawing" width="480" height="480"></canvas>
            </div>
            <div class="actions" id="editActions">
                <button class="action" id="clearButton">↺ Borrar todo</button>
                <button class="action" id="frameButton">▣ Enmarcar</button>
            </div>
            <div class="frame-view" id="frameView"><div class="frame-inner"><canvas id="framed" width="480" height="480"></canvas></div></div>
            <div class="actions" id="frameActions" style="display:none">
                <button class="action" id="backButton">← Seguir coloreando</button>
                <button class="action" id="downloadButton">↓ Descargar PNG</button>
            </div>
        </div>
        <script>
        const canvas=document.getElementById('drawing'), ctx=canvas.getContext('2d');
        const framed=document.getElementById('framed');
        const cols=12, rows=12, cell=40;
        const paletteColors=['#142A21','#315B43','#6E8B55','#A9B77A','#F1E8D5','#C9A96A','#D89B62','#A94F3F','#762D3D','#D9B6A2','#FFFFFF','#4A4A4A'];
        let selected=paletteColors[4],erasing=false,painted={};
        const sprite=[
            '1000000001',
            '1100000011',
            '1110000111',
            '0111111110',
            '0011111100',
            '0111111110',
            '1111111111',
            '1110111011',
            '1111111111',
            '0111111110',
            '0011111100',
            '0011011000'
        ];
        const mask=new Set(), fixed={};
        sprite.forEach((line,y)=>[...line].forEach((v,x)=>{if(v==='1')mask.add(x+','+y);}));
        fixed['3,7']='#142A21';fixed['7,7']='#142A21';fixed['5,8']='#762D3D';
        const palette=document.getElementById('palette');
        paletteColors.forEach(color=>{
            const b=document.createElement('button');b.className='swatch'+(color===selected?' selected':'');b.style.background=color;b.setAttribute('aria-label','Color '+color);
            b.onclick=()=>{selected=color;erasing=false;document.getElementById('paintTool').classList.add('active');document.getElementById('eraseTool').classList.remove('active');document.querySelectorAll('.swatch').forEach(s=>s.classList.remove('selected'));b.classList.add('selected');};
            palette.appendChild(b);
        });
        function drawGrid(target,framedMode=false){
            const c=target.getContext('2d');c.clearRect(0,0,target.width,target.height);c.fillStyle=framedMode?'#F1E8D5':'#E7E0CF';c.fillRect(0,0,target.width,target.height);
            for(let y=0;y<rows;y++)for(let x=0;x<cols;x++){const key=x+','+y;if(!mask.has(key))continue;c.fillStyle=fixed[key]||painted[key]||'#F1E8D5';c.fillRect(x*cell,y*cell,cell,cell);c.strokeStyle='#526052';c.lineWidth=1;c.strokeRect(x*cell+.5,y*cell+.5,cell-1,cell-1);}
            if(framedMode){c.strokeStyle='#C9A96A';c.lineWidth=5;c.strokeRect(3,3,target.width-6,target.height-6);}
        }
        function paintAt(e){const r=canvas.getBoundingClientRect();const x=Math.floor((e.clientX-r.left)/r.width*cols),y=Math.floor((e.clientY-r.top)/r.height*rows),key=x+','+y;if(!mask.has(key)||fixed[key])return;if(erasing)delete painted[key];else painted[key]=selected;drawGrid(canvas);}
        let drawing=false;canvas.addEventListener('pointerdown',e=>{drawing=true;canvas.setPointerCapture(e.pointerId);paintAt(e);});canvas.addEventListener('pointermove',e=>{if(drawing)paintAt(e);});canvas.addEventListener('pointerup',()=>drawing=false);canvas.addEventListener('pointercancel',()=>drawing=false);
        document.getElementById('paintTool').onclick=()=>{erasing=false;document.getElementById('paintTool').classList.add('active');document.getElementById('eraseTool').classList.remove('active');};
        document.getElementById('eraseTool').onclick=()=>{erasing=true;document.getElementById('eraseTool').classList.add('active');document.getElementById('paintTool').classList.remove('active');};
        document.getElementById('clearButton').onclick=()=>{painted={};drawGrid(canvas);};
        document.getElementById('frameButton').onclick=()=>{drawGrid(framed,true);document.getElementById('frameView').classList.add('visible');document.getElementById('editActions').style.display='none';document.getElementById('frameActions').style.display='flex';document.getElementById('drawingShell').style.display='none';document.querySelector('.toolbar').style.display='none';document.querySelector('.guide').style.display='none';};
        document.getElementById('backButton').onclick=()=>{document.getElementById('frameView').classList.remove('visible');document.getElementById('editActions').style.display='flex';document.getElementById('frameActions').style.display='none';document.getElementById('drawingShell').style.display='block';document.querySelector('.toolbar').style.display='flex';document.querySelector('.guide').style.display='flex';};
        document.getElementById('downloadButton').onclick=()=>{const link=document.createElement('a');link.download='mi_pixel_art.png';link.href=framed.toDataURL('image/png');document.body.appendChild(link);link.click();link.remove();};
        drawGrid(canvas);
        </script>
        </body>
        </html>
        """, height=760, scrolling=False)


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
