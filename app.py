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
                rgba(13, 29, 24, 0.58),
                rgba(13, 29, 24, 0.58)
            ),
            url("data:{tipo};base64,{imagen_base64}");
        """


# ==================================================

st.markdown(f"""
<style>

/* FONDO */

.stApp {{
    {fondo}
    background-repeat: no-repeat;
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

/* TEXTOS */

h1, h2, h3, p, label {{
    color: #F1E8D5 !important;
    text-align: center;
}}

.main-title {{
    font-family: Georgia, serif;
    font-size: clamp(42px, 7vw, 68px) !important;
    text-align: center;
    color: #E8D2A5 !important;
    letter-spacing: 5px;
    text-shadow: 0 5px 28px rgba(0,0,0,.45);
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
    padding-top: 62px;
    padding-bottom: 28px;
    max-width: 760px;
    margin: 25px auto 18px;
    background: linear-gradient(145deg, rgba(16,38,30,.68), rgba(16,25,22,.38));
    border: 1px solid rgba(201,169,106,.32);
    border-radius: 18px;
    box-shadow: 0 20px 55px rgba(0,0,0,.22);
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

            disponible = fecha_actual >= fecha_dia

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
                <h2 style="color:#e8d8b0; font-family:Georgia; text-align:center;">
                    Una pequeña sorpresa...
                </h2>
                <p style="color:#c8b995; font-size:17px; text-align:center;">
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

                st.markdown(
                    f"<p style='text-align:center;color:#C9A96A;font-size:13px;'>PISTA {numero_pregunta + 1} DE 4</p>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"<h3 style='text-align:center;'>{preguntas[numero_pregunta]}</h3>",
                    unsafe_allow_html=True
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
    # DÍA 3 - MÚSICA (CARGA BAJO DEMANDA PARA NO TRABAR AL INICIO)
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

            archivos = (
                list(base.glob(f"Canción_{numero}.*"))
                + list(base.glob(f"Cancion_{numero}.*"))
                + list(base.glob(f"cancion_{numero}.*"))
            )

            if archivos:

                archivo = archivos[0]
                extension = archivo.suffix.lower()

                tipos = {
                    ".mp3": "audio/mpeg",
                    ".wav": "audio/wav",
                    ".ogg": "audio/ogg",
                    ".m4a": "audio/mp4",
                    ".aac": "audio/aac",
                    ".flac": "audio/flac"
                }

                with open(archivo, "rb") as f:
                    raw_bytes = f.read()

                canciones_web.append({
                    "nombre": nombres_canciones[numero - 1],
                    "numero": numero,
                    "mime": tipos.get(extension, "audio/mpeg"),
                    "b64": base64.b64encode(raw_bytes).decode("utf-8")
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
                font-family: Georgia, serif;
                color: #F1E8D5;
            }

            .reproductor {
                background: linear-gradient(145deg, #20392D, #142A21);
                border: 2px solid #C9A96A;
                border-radius: 18px;
                padding: 18px 16px;
                max-width: 480px;
                margin: auto;
                overflow: hidden;
                box-shadow: 0 8px 22px rgba(0,0,0,0.32);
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

            .titulo-cancion {
                text-align: center;
                font-family: Georgia;
                font-size: 17px;
                color: #F1D477;
                margin: 0 0 5px;
                line-height: 1.4;
            }

            .subtitulo {
                text-align: center;
                color: #E8D5AE;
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
                background: #F1D477;
                border-radius: 10px;
            }

            .tiempos {
                display: flex;
                justify-content: space-between;
                color: #E8D5AE;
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
                color: #E8D5AE;
                font-size: 22px;
                cursor: pointer;
            }

            .play {
                width: 48px;
                height: 48px;
                border-radius: 50%;
                background: #641E28;
                border: 1px solid #C9A96A;
                color: #F5E8D3;
                font-size: 20px;
                cursor: pointer;
            }

            .play:hover {
                background: #842D38;
            }

            .playlist {
                margin-top: 8px;
                border-top: 1px solid #806039;
                padding-top: 12px;
            }

            .playlist-titulo {
                color: #E8D5AE;
                font-size: 10px;
                letter-spacing: 2px;
                margin-bottom: 8px;
                text-align: center;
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
                border: 1px solid #C9A96A;
            }

            .numero {
                color: #E8D5AE;
                font-family: Georgia;
                font-size: 12px;
                min-width: 23px;
            }

            .nombre {
                font-size: 11px;
                line-height: 1.4;
                flex: 1;
                text-align: left;
            }

            .icono {
                color: #F1D477;
                font-size: 13px;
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

                <audio id="audio" preload="none"></audio>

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
            let cargadaEnAudio = -1;
            const blobUrls = {};

            function obtenerUrlAudio(indice) {
                if (blobUrls[indice]) return blobUrls[indice];
                const item = canciones[indice];
                const bin = atob(item.b64);
                const len = bin.length;
                const bytes = new Uint8Array(len);
                for (let i = 0; i < len; i++) {
                    bytes[i] = bin.charCodeAt(i);
                }
                const blob = new Blob([bytes], { type: item.mime });
                const url = URL.createObjectURL(blob);
                blobUrls[indice] = url;
                return url;
            }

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

            function asegurarFuenteCargada(i) {
                if (cargadaEnAudio !== i) {
                    audio.src = obtenerUrlAudio(i);
                    cargadaEnAudio = i;
                }
            }

            function seleccionar(i, reproducir) {

                seleccion = i;

                titulo.textContent = canciones[i].nombre;

                mostrarLista();

                barra.style.width = "0%";

                document.getElementById("actual").textContent = "0:00";
                document.getElementById("duracion").textContent = "0:00";

                if (reproducir) {
                    asegurarFuenteCargada(i);
                    audio.play();
                } else {
                    audio.pause();
                    cargadaEnAudio = -1;
                }
            }

            play.onclick = () => {

                if (audio.paused) {
                    asegurarFuenteCargada(seleccion);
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
                height=670,
                scrolling=False
            )

        else:

            st.markdown("""
            <div style="
                background:linear-gradient(145deg,#20392D,#142A21);
                border:2px solid #C9A96A;
                border-radius:16px;
                padding:22px 18px;
                max-width:480px;
                margin:10px auto;
                text-align:center;
                font-family:Georgia,serif;
                color:#F1E8D5;
            ">
                <div style="font-size:34px; margin-bottom:8px;">🎵</div>
                <h3 style="color:#F1D477; margin:0 0 8px; text-align:center;">
                    Archivos de audio no encontrados
                </h3>
                <p style="color:#E8D5AE; font-size:14px; line-height:1.6; margin:0 0 12px; text-align:center;">
                    Coloca los archivos <b>Canción_1.mp3</b> hasta <b>Canción_5.mp3</b> (o <i>Cancion_1.*</i>) en la misma carpeta de tu app.
                </p>
                <div style="font-size:12.5px; color:#C8B995; text-align:center; line-height:1.6;">
                    1. Si no te tengo a ti - Hombres G<br>
                    2. Te quiero - Hombres G<br>
                    3. Pideme la luna - Leo Dan<br>
                    4. Can't take my eyes off you - Frankie Valli<br>
                    5. Actus Tragicus - Johann Sebastian Bach
                </div>
            </div>
            """, unsafe_allow_html=True)


    # =========================
    # DÍA 4 - HEART CHASE
    # =========================
    elif dia == 4:

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:4px;">
            HEART CHASE
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Cinco vidas. Dos alienígenas. ¡Recoge todos los corazones y abre la salida!
        </p>
        """, unsafe_allow_html=True)

        juego = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">

        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: transparent;
                color: #F1E8D5;
                font-family: Georgia, serif;
                text-align: center;
                user-select: none;
                -webkit-user-select: none;
            }

            .game {
                max-width: 500px;
                margin: auto;
                padding: 6px 8px 12px;
            }

            .top {
                display: flex;
                gap: 8px;
                margin: 0 0 10px;
                font-size: 13px;
                color: #E8D5AE;
            }

            .stat {
                background: linear-gradient(145deg, #20392D, #142A21);
                border: 1.5px solid #C9A96A;
                border-radius: 10px;
                padding: 8px 6px;
                flex: 1;
                box-shadow: 0 4px 12px rgba(0,0,0,0.22);
            }

            canvas {
                width: 100%;
                height: auto;
                border: 2.5px solid #C9A96A;
                border-radius: 12px;
                background: #142A21;
                image-rendering: pixelated;
                touch-action: none;
                box-shadow: 0 8px 20px rgba(0,0,0,0.35);
            }

            .controls {
                display: grid;
                grid-template-columns: repeat(3, 64px);
                grid-template-rows: repeat(2, 52px);
                justify-content: center;
                gap: 7px;
                margin: 12px auto 8px;
            }

            .controls button {
                background: #223B30;
                color: #F1E8D5;
                border: 1.5px solid #C9A96A;
                border-radius: 12px;
                font-size: 22px;
                touch-action: none;
                cursor: pointer;
                transition: transform 0.1s ease, background 0.15s ease;
            }

            .controls button:active {
                background: #335746;
                transform: scale(0.96);
            }

            .up { grid-column: 2; grid-row: 1; }
            .left { grid-column: 1; grid-row: 2; }
            .down { grid-column: 2; grid-row: 2; }
            .right { grid-column: 3; grid-row: 2; }

            .action-row {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 8px;
                margin-top: 4px;
            }

            #boost {
                background: #641E28;
                color: #F5E8D3;
                border: 1.5px solid #C9A96A;
                border-radius: 10px;
                padding: 11px 18px;
                font-family: Georgia, serif;
                font-weight: bold;
                font-size: 13.5px;
                cursor: pointer;
                transition: background 0.15s ease, transform 0.1s ease;
            }

            #boost:hover:not(:disabled) {
                background: #842D38;
            }

            #boost:disabled {
                opacity: 0.45;
                cursor: not-allowed;
            }

            #restart {
                background: #C9A96A;
                color: #142A21;
                border: 1.5px solid #E8D5AE;
                border-radius: 10px;
                padding: 11px 18px;
                font-family: Georgia, serif;
                font-weight: bold;
                font-size: 13.5px;
                cursor: pointer;
                transition: background 0.15s ease, transform 0.1s ease;
            }

            #restart:hover {
                background: #DEC185;
            }

            #message {
                min-height: 38px;
                color: #E8D5AE;
                font-size: 13.5px;
                margin: 8px auto 4px;
                line-height: 1.5;
                text-align: center;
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

            <div class="action-row">
                <button id="boost">⚡ USAR IMPULSO</button>
                <button id="restart">VOLVER A JUGAR</button>
            </div>

        </div>

        <script>
        const canvas = document.getElementById("board");
        const ctx = canvas.getContext("2d");

        const N = 19;
        const TILE = 30;

        let maze, player, enemies, hearts;
        let total, lives, ticks;
        let direction, running, timer;
        let charges, boostUntil;

        const startPlayer = {x:1, y:1};
        const startEnemies = [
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
            enemies = startEnemies.map(g => ({...g}));

            hearts = new Set();

            for (let y = 1; y < N-1; y++) {
                for (let x = 1; x < N-1; x++) {
                    if (
                        maze[y][x] === 0 &&
                        !(x === startPlayer.x && y === startPlayer.y) &&
                        !startEnemies.some(g => g.x === x && g.y === y) &&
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
                "¡Cuidado! Los dos alienígenas ya te están buscando.";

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

        function shortestMove(enemy) {
            let queue = [[enemy.x,enemy.y,[]]];
            let seen = new Set([enemy.x + "," + enemy.y]);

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

        function moveEnemies() {
            enemies.forEach(enemy => {
                const next = shortestMove(enemy);

                if (next) {
                    enemy.x = next[0];
                    enemy.y = next[1];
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

            for (const enemy of enemies) {
                if (
                    player.x === enemy.x &&
                    player.y === enemy.y
                ) {
                    if (protectedNow) {
                        enemies = startEnemies.map(g => ({...g}));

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
                        enemies = startEnemies.map(g => ({...g}));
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

            if (direction && (boosted || ticks % 2 === 0)) {
                movePlayer(direction);
            }

            const enemyInterval = boosted ? 7 : 5;

            if (ticks % enemyInterval === 0 && running) {
                moveEnemies();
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
            ctx.fillStyle = "#142A21";
            ctx.fillRect(0,0,570,570);

            for (let y = 0; y < N; y++) {
                for (let x = 0; x < N; x++) {
                    if (maze[y][x] === 1) {
                        ctx.fillStyle = "#294638";
                        ctx.fillRect(x*TILE,y*TILE,TILE,TILE);

                        ctx.fillStyle = "#3A5F4C";
                        ctx.fillRect(x*TILE+3,y*TILE+3,24,24);
                    } else {
                        ctx.fillStyle = "#193026";
                        ctx.fillRect(x*TILE,y*TILE,TILE,TILE);
                    }
                }
            }

            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            ctx.font = "22px Arial";

            ctx.fillText(
                hearts.size === 0 ? "🚪" : "🔒",
                exit.x*TILE+15,
                exit.y*TILE+15
            );

            ctx.font = "14px Arial";
            ctx.fillStyle = "#E8D5AE";

            for (const item of hearts) {
                const [x,y] = item.split(",").map(Number);
                ctx.fillText("♥",x*TILE+15,y*TILE+15);
            }

            ctx.font = "25px Arial";
            ctx.fillText(
                "🦊",
                player.x*TILE+15,
                player.y*TILE+15
            );

            ctx.font = "25px Arial";
            enemies.forEach(enemy => {
                ctx.fillText(
                    "👽",
                    enemy.x*TILE+15,
                    enemy.y*TILE+15
                );
            });

            if (Date.now() < boostUntil) {
                ctx.strokeStyle = "#F1D477";
                ctx.lineWidth = 4;
                ctx.strokeRect(
                    player.x*TILE+3,
                    player.y*TILE+3,
                    TILE-6,
                    TILE-6
                );
            }
        }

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
            height=835,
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
            <h2 style="color:#E8D5AE;font-family:Georgia;margin:8px 0;text-align:center;">
                Encuentra las palabras secretas
            </h2>
            <p style="color:#F1E8D5;line-height:1.6;margin-bottom:0;text-align:center;">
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
            f"<p style='text-align:center;'><b>Palabras encontradas: {len(encontradas)} de {len(palabras)}</b></p>",
            unsafe_allow_html=True
        )
        st.progress(len(encontradas) / len(palabras))

        cols_lista = st.columns(2)
        for i, palabra in enumerate(palabras):
            texto = etiquetas[palabra]
            with cols_lista[i % 2]:
                if palabra in encontradas:
                    st.markdown(f"<p style='text-align:center;color:#C9A96A'>✓ {texto}</p>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<p style='text-align:center;'>▫️ {texto}</p>", unsafe_allow_html=True)

        st.markdown("---")
        st.markdown(
            "<p style='text-align:center;color:#C9A96A;'>"
            "Selecciona la primera letra y luego la última. "
            "Las palabras pueden estar al revés o en diagonal.</p>",
            unsafe_allow_html=True
        )

        st.markdown("""
        <style>
        .d5-grid-marker + div [data-testid="stButton"] button {
            min-height:31px !important;
            height:31px !important;
            padding:0 !important;
            font-size:12px !important;
            border-radius:5px !important;
            min-width:0 !important;
        }
        .d5-grid-marker + div [data-testid="stButton"] button[kind="primary"] {
            background: #C9A96A !important;
            border: 1px solid #E8D5AE !important;
            color: #142A21 !important;
            font-weight: 800 !important;
        }
        @media (max-width: 600px) {
            .d5-grid-marker + div [data-testid="stHorizontalBlock"] { gap: 2px !important; }
        }
        </style>
        <div class="d5-grid-marker"></div>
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
            st.balloons()
            st.markdown("""
            <div style="background:linear-gradient(145deg,#20382D,#142A21);
                border:1px solid #C9A96A;border-radius:18px;padding:24px 15px;
                text-align:center;margin-top:18px;">
                <div style="font-size:38px;">🎁</div>
                <h2 style="color:#E8D5AE;font-family:Georgia;text-align:center;">¡Lo encontraste todo!</h2>
                <p style="color:#F1E8D5;line-height:1.7;text-align:center;">
                    Has descubierto las diez palabras. ¡Qué bonito es encontrar
                    cada detalle contigo!
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        _, col_d5_r, _ = st.columns([1.2, 1.6, 1.2])
        with col_d5_r:
            if st.button("↻ Reiniciar sopa de letras", key="d5_reiniciar", use_container_width=True):
                st.session_state.d5_tablero = crear_sopa()
                st.session_state.d5_encontradas = []
                st.session_state.d5_posiciones_encontradas = {}
                st.session_state.d5_inicio = None
                st.session_state.d5_mensaje = ""
                st.rerun()

    #DIAAAAAA 6
    #--------------------
    elif dia == 6:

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
            <h2 style="color:#E8D5AE;font-family:Georgia,serif;text-align:center;">Una sorpresa dentro de otra...</h2>
            <p style="color:#F1E8D5;line-height:1.7;text-align:center;">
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
            st.write("")
            _, col_d6_r, _ = st.columns([1.2, 1.6, 1.2])
            with col_d6_r:
                if st.button("↻ Volver a cerrar las cajitas", key="d6_reiniciar", use_container_width=True):
                    st.session_state.d6_cajas_abiertas = []
                    st.rerun()

    #DIA 7
    #---------------
    elif dia == 7:

        st.markdown("<h2 style='text-align:center;'>🌲 El bosque de nuestros recuerdos</h2>", unsafe_allow_html=True)
        st.markdown(
            "<p style='text-align:center;'>Un pequeño viaje por nuestro mundo. "
            "Encuentra los seis recuerdos y descubre quién te espera al final.</p>",
            unsafe_allow_html=True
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
            background:transparent;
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
            border:1px solid #C9A96A;
            padding:12px;
            border-radius:10px;
            margin:10px 0;
            font-size:14px;
            text-align:center;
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
            text-align:center;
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
            text-align:center;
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

            // Puente y zona final accesible desde el camino principal
            camino(29,17,34,23);
            camino(34,23,34,24);
            camino(33,23,35,23);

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

        st.components.v1.html(juego_dia7, height=790, scrolling=True)


    #DIA 8 
    #--------------------------------
    elif dia == 8:

        st.components.v1.html(r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            * { box-sizing: border-box; }

            html, body {
                margin: 0;
                padding: 0;
                width: 100%;
                background: transparent;
                font-family: Georgia, serif;
                color: #F1E8D5;
            }

            .pixel-wrap {
                width: 100%;
                max-width: 570px;
                margin: auto;
                padding: 8px 5px 22px;
                text-align: center;
            }

            .intro {
                color: #E8D5AE;
                font-size: 15px;
                line-height: 1.6;
                margin: 5px auto 16px;
                text-align: center;
            }

            .section-title {
                color: #E8D5AE;
                font-size: 15px;
                margin: 13px 0 10px;
                text-align: center;
            }

            .toolbar {
                display: flex;
                justify-content: center;
                align-items: center;
                flex-wrap: wrap;
                gap: 10px;
                margin: 10px auto 15px;
            }

            .palette {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 8px;
                max-width: 100%;
            }

            .swatch {
                width: 31px;
                height: 31px;
                border: 2px solid #E8D5AE;
                border-radius: 8px;
                cursor: pointer;
                padding: 0;
                touch-action: manipulation;
            }

            .swatch.selected {
                outline: 3px solid #C9A96A;
                outline-offset: 2px;
                transform: scale(1.08);
            }

            .tool {
                width: 42px;
                height: 38px;
                border: 1px solid #C9A96A;
                border-radius: 9px;
                background: #641E28;
                color: #F5E8D3;
                font-size: 19px;
                cursor: pointer;
                touch-action: manipulation;
            }

            .tool.active {
                background: #C9A96A;
                color: #142A21;
            }

            .canvas-shell {
                width: 100%;
                padding: 8px;
                background: #142A21;
                border: 2px solid #C9A96A;
                border-radius: 13px;
                box-shadow: 0 6px 16px #0005;
            }

            canvas {
                display: block;
                width: 100%;
                height: auto;
                image-rendering: pixelated;
                touch-action: none;
            }

            .hint {
                color: #D8C18A;
                font-size: 12px;
                margin: 10px auto 5px;
                text-align: center;
            }

            .actions {
                display: flex;
                justify-content: center;
                align-items: center;
                flex-wrap: wrap;
                gap: 9px;
                margin: 15px auto 10px;
            }

            .action {
                border: 1px solid #C9A96A;
                border-radius: 10px;
                background: #641E28;
                color: #F5E8D3;
                padding: 11px 15px;
                font-family: Georgia, serif;
                font-size: 14px;
                min-height: 44px;
                cursor: pointer;
                touch-action: manipulation;
            }

            .action:active {
                transform: scale(.97);
            }

            .frame-view {
                display: none;
                margin: 14px auto;
                padding: 12px;
                background: linear-gradient(
                    135deg,
                    #C9A96A,
                    #806039,
                    #E8D5AE,
                    #806039
                );
                border-radius: 7px;
                box-shadow: 0 8px 22px #0006;
            }

            .frame-inner {
                padding: 8px;
                background: #142A21;
                border: 1px solid #E8D5AE;
            }

            .frame-view.visible {
                display: block;
            }

            @media(max-width: 480px) {
                .pixel-wrap {
                    padding-left: 1px;
                    padding-right: 1px;
                }

                .canvas-shell { padding: 5px; }

                .swatch {
                    width: 29px;
                    height: 29px;
                }

                .action {
                    font-size: 13px;
                    padding: 10px 12px;
                }

                .frame-view { padding: 7px; }
                .frame-inner { padding: 5px; }
            }
        </style>
        </head>

        <body>
        <div class="pixel-wrap">

            <div class="intro">
                ✦ Un pequeño árbol espera por ti. ✦
                <br>
                Colorea cada cuadrito y crea tu propio árbol de Navidad.
            </div>

            <div class="section-title" id="paletteTitle">
                ✦ Elige tus colores ✦
            </div>

            <div class="toolbar" id="toolbar">
                <div class="palette" id="palette"></div>

                <button class="tool active"
                    id="paintTool"
                    title="Pintar">✎</button>

                <button class="tool"
                    id="eraseTool"
                    title="Borrar">⌫</button>
            </div>

            <div class="canvas-shell" id="drawingShell">
                <canvas id="drawing" width="480" height="480"></canvas>
            </div>

            <div class="hint" id="hint">
                Toca o arrastra sobre los cuadritos para colorearlos.
            </div>

            <div class="actions" id="editActions">
                <button class="action" id="clearButton">
                    ↺ Borrar todo
                </button>

                <button class="action" id="frameButton">
                    ▣ Enmarcar mi árbol
                </button>
            </div>

            <div class="frame-view" id="frameView">
                <div class="frame-inner">
                    <canvas id="framed" width="480" height="480"></canvas>
                </div>
            </div>

            <div class="actions" id="frameActions"
                style="display:none">

                <button class="action" id="backButton">
                    ← Seguir coloreando
                </button>

                <button class="action" id="downloadButton">
                    ↓ Descargar PNG
                </button>
            </div>

        </div>

        <script>
        const canvas = document.getElementById("drawing");
        const ctx = canvas.getContext("2d");
        const framed = document.getElementById("framed");

        const cols = 24;
        const rows = 24;
        const cell = 20;

        const paletteColors = [
            "#276044",
            "#397A4D",
            "#17452F",
            "#A9B77A",
            "#C9A96A",
            "#F1D477",
            "#A94F3F",
            "#D87535",
            "#D99A8C",
            "#F4E5C9",
            "#59402E",
            "#211B17"
        ];

        let selected = paletteColors[0];
        let erasing = false;
        let painted = {};

        // Crear la silueta del árbol.
        const mask = new Set();
        const fixed = {};

        // Estrella.
        [
            [11,0], [12,0],
            [10,1], [11,1], [12,1], [13,1],
            [11,2], [12,2]
        ].forEach(([x,y]) => {
            const key = x + "," + y;
            mask.add(key);
            fixed[key] = "#F1D477";
        });

        // Ramas del árbol, de arriba hacia abajo.
        const widths = [
            3,5,5,7,7,
            9,9,11,11,13,
            13,15,15,17,17,
            19,19,21,21
        ];

        widths.forEach((width, index) => {
            const y = index + 3;
            const start = Math.floor((cols - width) / 2);

            for (let x = start; x < start + width; x++) {
                mask.add(x + "," + y);
            }
        });

        // Tronco.
        for (let y = 22; y <= 23; y++) {
            for (let x = 9; x <= 14; x++) {
                const key = x + "," + y;
                mask.add(key);
                fixed[key] = "#59402E";
            }
        }

        // Adornos del árbol.
        const ornaments = [
            [11,5], [8,8], [15,8],
            [12,10], [6,12], [17,12],
            [10,15], [15,16], [8,18],
            [17,19], [12,20]
        ];

        ornaments.forEach(([x,y]) => {
            mask.add(x + "," + y);
        });

        // Crear la paleta.
        const palette = document.getElementById("palette");

        paletteColors.forEach(color => {
            const button = document.createElement("button");

            button.className = "swatch";
            button.style.background = color;
            button.setAttribute("aria-label", "Color " + color);

            if (color === selected) {
                button.classList.add("selected");
            }

            button.onclick = () => {
                selected = color;
                erasing = false;

                document.getElementById("paintTool")
                    .classList.add("active");

                document.getElementById("eraseTool")
                    .classList.remove("active");

                document.querySelectorAll(".swatch")
                    .forEach(s => s.classList.remove("selected"));

                button.classList.add("selected");
            };

            palette.appendChild(button);
        });

        // Dibujar el árbol.
        function drawGrid(target, framedMode = false) {
            const c = target.getContext("2d");

            c.clearRect(0, 0, target.width, target.height);

            c.fillStyle = "#F1E8D5";
            c.fillRect(0, 0, target.width, target.height);

            // Fondo con pequeños detalles decorativos.
            for (let y = 0; y < rows; y++) {
                for (let x = 0; x < cols; x++) {

                    const key = x + "," + y;

                    if (!mask.has(key)) continue;

                    c.fillStyle =
                        fixed[key] ||
                        painted[key] ||
                        "#F1E8D5";

                    c.fillRect(
                        x * cell,
                        y * cell,
                        cell,
                        cell
                    );

                    c.strokeStyle = "#B8AA91";
                    c.lineWidth = 0.8;

                    c.strokeRect(
                        x * cell + 0.4,
                        y * cell + 0.4,
                        cell - 0.8,
                        cell - 0.8
                    );
                }
            }

            if (framedMode) {
                c.strokeStyle = "#C9A96A";
                c.lineWidth = 10;
                c.strokeRect(5, 5, 470, 470);

                c.strokeStyle = "#806039";
                c.lineWidth = 3;
                c.strokeRect(17, 17, 446, 446);
            }
        }

        // Pintar con mouse o pantalla táctil.
        function paintAt(e) {
            const rect = canvas.getBoundingClientRect();

            const x = Math.floor(
                (e.clientX - rect.left) / rect.width * cols
            );

            const y = Math.floor(
                (e.clientY - rect.top) / rect.height * rows
            );

            const key = x + "," + y;

            if (!mask.has(key) || fixed[key]) return;

            if (erasing) {
                delete painted[key];
            } else {
                painted[key] = selected;
            }

            drawGrid(canvas);
        }

        let drawing = false;

        canvas.addEventListener("pointerdown", e => {
            drawing = true;
            canvas.setPointerCapture(e.pointerId);
            paintAt(e);
        });

        canvas.addEventListener("pointermove", e => {
            if (drawing) paintAt(e);
        });

        canvas.addEventListener("pointerup", () => {
            drawing = false;
        });

        canvas.addEventListener("pointercancel", () => {
            drawing = false;
        });

        // Herramienta de pintura.
        document.getElementById("paintTool").onclick = () => {
            erasing = false;

            document.getElementById("paintTool")
                .classList.add("active");

            document.getElementById("eraseTool")
                .classList.remove("active");
        };

        // Herramienta de borrado.
        document.getElementById("eraseTool").onclick = () => {
            erasing = true;

            document.getElementById("eraseTool")
                .classList.add("active");

            document.getElementById("paintTool")
                .classList.remove("active");
        };

        // Borrar todo.
        document.getElementById("clearButton").onclick = () => {
            painted = {};
            drawGrid(canvas);
        };

        // Enmarcar el dibujo.
        document.getElementById("frameButton").onclick = () => {
            drawGrid(framed, true);

            document.getElementById("frameView")
                .classList.add("visible");

            document.getElementById("drawingShell")
                .style.display = "none";

            document.getElementById("toolbar")
                .style.display = "none";

            document.getElementById("paletteTitle")
                .style.display = "none";

            document.getElementById("hint")
                .style.display = "none";

            document.getElementById("editActions")
                .style.display = "none";

            document.getElementById("frameActions")
                .style.display = "flex";
        };

        // Volver a colorear.
        document.getElementById("backButton").onclick = () => {
            document.getElementById("frameView")
                .classList.remove("visible");

            document.getElementById("drawingShell")
                .style.display = "block";

            document.getElementById("toolbar")
                .style.display = "flex";

            document.getElementById("paletteTitle")
                .style.display = "block";

            document.getElementById("hint")
                .style.display = "block";

            document.getElementById("editActions")
                .style.display = "flex";

            document.getElementById("frameActions")
                .style.display = "none";
        };

        // Descargar el dibujo.
        document.getElementById("downloadButton").onclick = () => {
            const link = document.createElement("a");

            link.download = "mi_arbol_de_navidad.png";
            link.href = framed.toDataURL("image/png");

            document.body.appendChild(link);
            link.click();
            link.remove();
        };

        drawGrid(canvas);

        </script>
        </body>
        </html>
        """, height=930, scrolling=True)


    #Dia 9 

    elif dia == 9:

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:2px;">
            🇮🇹 MISSIONE ITALIA
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Explora Italia, consigue las tres llaves y completa la conversación en italiano.
        </p>
        """, unsafe_allow_html=True)

        html_dia9 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
        * { box-sizing:border-box; }

        body {
            margin:0;
            background:transparent;
            color:#F1E8D5;
            font-family:Georgia,serif;
        }

        .game {
            max-width:720px;
            margin:auto;
            padding:10px;
        }

        .top {
            display:flex;
            justify-content:space-between;
            align-items:center;
            gap:8px;
            flex-wrap:wrap;
            background:#20392D;
            border:3px solid #C9A96A;
            padding:12px;
            border-radius:12px;
            margin-bottom:10px;
            font-weight:bold;
        }

        .screen {
            position:relative;
            border:4px solid #C9A96A;
            border-radius:10px;
            overflow:hidden;
            background:#31583B;
        }

        canvas {
            width:100%;
            display:block;
            image-rendering:pixelated;
            touch-action:none;
        }

        .instructions {
            text-align:center;
            color:#E8D5AE;
            font-size:13px;
            margin:9px 0;
            line-height:1.5;
        }

        .controls {
            display:flex;
            justify-content:center;
            align-items:center;
            gap:12px;
            margin:12px auto;
        }

        .pad {
            display:grid;
            grid-template-columns:repeat(3,54px);
            grid-template-rows:repeat(2,48px);
            gap:5px;
        }

        .move {
            border:2px solid #C9A96A;
            background:#304C3B;
            color:#F1E8D5;
            border-radius:9px;
            font-size:22px;
            font-weight:bold;
            touch-action:none;
            user-select:none;
        }

        .move:active { background:#58734D; }

        .up { grid-column:2; }
        .left { grid-column:1; grid-row:2; }
        .down { grid-column:2; grid-row:2; }
        .right { grid-column:3; grid-row:2; }

        .action {
            border:2px solid #E8D5AE;
            background:#C9A96A;
            color:#142A21;
            padding:12px 16px;
            border-radius:10px;
            font-weight:bold;
            font-size:14px;
            cursor:pointer;
        }

        .secondary-btn {
            border:2px solid #C9A96A;
            background:#304C3B;
            color:#F1E8D5;
            padding:10px 14px;
            border-radius:10px;
            font-weight:bold;
            font-size:13px;
            cursor:pointer;
        }

        .modal {
            position:absolute;
            inset:0;
            background:rgba(10,22,16,.93);
            display:none;
            align-items:center;
            justify-content:center;
            padding:12px;
            z-index:5;
            overflow-y:auto;
        }

        .modal.show { display:flex; }

        .box {
            width:100%;
            max-width:420px;
            background:#20392D;
            border:3px solid #C9A96A;
            border-radius:14px;
            padding:17px;
            text-align:center;
            box-shadow:0 5px 25px #0008;
            max-height:100%;
            overflow-y:auto;
        }

        .box h3 {
            color:#E8D5AE;
            margin:8px 0;
            text-align:center;
        }

        .answers {
            display:grid;
            grid-template-columns:1fr 1fr;
            gap:8px;
            margin-top:15px;
        }

        .answer {
            padding:12px 6px;
            border:2px solid #C9A96A;
            border-radius:8px;
            background:#F1E8D5;
            color:#142A21;
            font-weight:bold;
            font-size:14px;
            cursor:pointer;
        }

        .answer:disabled { opacity:.55; }

        .phrase-box {
            min-height:48px;
            background:#F1E8D5;
            color:#142A21;
            border:2px solid #C9A96A;
            border-radius:9px;
            padding:10px 12px;
            margin:10px 0;
            font-size:16px;
            font-weight:bold;
            display:flex;
            align-items:center;
            justify-content:center;
            flex-wrap:wrap;
            gap:6px;
            text-align:center;
        }

        .placeholder-text {
            color:#657366;
            font-size:14px;
            font-weight:normal;
        }

        .word-bank {
            display:flex;
            flex-wrap:wrap;
            justify-content:center;
            gap:8px;
            margin:12px 0;
        }

        .word-btn {
            padding:9px 12px;
            border:2px solid #C9A96A;
            border-radius:8px;
            background:#304C3B;
            color:#F1E8D5;
            font-weight:bold;
            font-size:14px;
            cursor:pointer;
        }

        .word-btn:hover:not(:disabled) {
            background:#486A54;
        }

        .word-btn:disabled {
            opacity:0.35;
            cursor:default;
        }

        .dialogue-actions {
            display:flex;
            justify-content:center;
            gap:8px;
            flex-wrap:wrap;
            margin-top:10px;
        }

        #feedback, #writeFeedback {
            min-height:30px;
            margin-top:12px;
            color:#E8D5AE;
            font-weight:bold;
            font-size:14px;
            text-align:center;
        }

        .bigicon {
            font-size:48px;
            margin:8px;
            text-align:center;
        }

        .dialogue {
            background:#142A21;
            border:1px solid #C9A96A;
            border-radius:10px;
            padding:13px;
            margin:12px 0;
            font-size:17px;
            line-height:1.5;
            text-align:center;
        }

        .translation {
            color:#D7C9A8;
            font-size:13px;
            margin-top:6px;
            text-align:center;
        }

        .hint {
            background:#304C3B;
            border-radius:8px;
            padding:10px;
            font-size:13px;
            margin:10px 0;
            text-align:center;
            line-height:1.5;
        }

        @media(max-width:420px) {
            .controls { gap:7px; }

            .pad {
                grid-template-columns:repeat(3,46px);
                grid-template-rows:repeat(2,43px);
            }

            .action {
                padding:12px 9px;
                font-size:12px;
            }

            .box { padding:12px; }
        }
        </style>
        </head>

        <body>
        <div class="game">

            <div class="top">
                <span>🇮🇹 MISSIONE ITALIA</span>
                <span>🗝️ <b id="keys">0</b>/3</span>
                <span>⭐ <b id="score">0</b></span>
            </div>

            <div class="screen">

                <canvas id="game" width="640" height="400"></canvas>

                <div class="modal" id="quiz">
                    <div class="box">
                        <div class="bigicon" id="quizIcon">🏛️</div>
                        <h3 id="quizTitle">La piazza</h3>
                        <p id="quizInstruction"></p>
                        <div id="quizQuestion"></div>
                        <div class="answers" id="answers"></div>
                        <div id="feedback"></div>
                    </div>
                </div>

                <div class="modal" id="gift">
                    <div class="box">
                        <div class="bigicon">🎁✨</div>
                        <h2>HAI TROVATO IL TESORO!</h2>
                        <p>¡Has conseguido las tres llaves y encontrado el tesoro de Italia!</p>
                        <div style="font-size:50px">🔓💛</div>
                        <h3>Il tuo regalo</h3>
                        <p>¡La primera misión ha terminado! Pero tu aventura todavía no...</p>
                        <button class="action" onclick="openGift()">
                            🎁 ABRIR REGALO
                        </button>
                    </div>
                </div>

                <div class="modal" id="giftOpen">
                    <div class="box">
                        <div class="bigicon">💛🎉</div>
                        <h2>COMPLIMENTI!</h2>
                        <p>Has completado tu primera aventura por Italia.</p>

                        <div class="dialogue">
                            <b>«Aspetta! La tua avventura non è finita...»</b>
                            <div class="translation">
                                ¡Espera! Tu aventura no ha terminado...
                            </div>
                        </div>

                        <p>Ahora comienza el verdadero desafío.</p>

                        <button class="action" onclick="startLevelTwo()">
                            ⚔️ COMENZAR NIVEL 2
                        </button>
                    </div>
                </div>

                <div class="modal" id="dialogue">
                    <div class="box">
                        <div class="bigicon" id="npcIcon">🧑🏻</div>
                        <h3 id="npcName">Luca</h3>

                        <div class="dialogue">
                            <b id="npcItalian"></b>
                            <div class="translation" id="npcSpanish"></div>
                        </div>

                        <p id="npcTask"></p>

                        <div class="hint" id="npcHint"></div>

                        <div class="phrase-box" id="builtPhrase"></div>

                        <div class="word-bank" id="wordBank"></div>

                        <div class="dialogue-actions">
                            <button class="secondary-btn" type="button" onclick="undoLastWord()">
                                ↩ Quitar última
                            </button>
                            <button class="secondary-btn" type="button" onclick="clearBuiltPhrase()">
                                ⌫ Borrar
                            </button>
                            <button class="action" type="button" onclick="checkBuiltPhrase()">
                                INVIA RISPOSTA ✦
                            </button>
                        </div>

                        <div id="writeFeedback"></div>
                    </div>
                </div>

                <div class="modal" id="final">
                    <div class="box">
                        <div class="bigicon">🏆🇮🇹</div>
                        <h2>MISSIONE COMPLETATA!</h2>
                        <p>Hai parlato italiano!</p>
                        <p>¡Has superado los dos niveles!</p>
                        <div style="font-size:48px">⭐🗝️🎉</div>
                        <p><b>Sei stato bravissimo!</b></p>
                        <p>¡Eres increíble!</p>
                        <button class="action" onclick="restart()">
                            ↻ JUGAR OTRA VEZ
                        </button>
                    </div>
                </div>

            </div>

            <div class="instructions" id="hint">
                Usa le frecce per muoverti. Acércate a los lugares y pulsa INTERACTUAR.
            </div>

            <div class="controls">

                <div class="pad">
                    <button class="move up" data-dir="up">▲</button>
                    <button class="move left" data-dir="left">◀</button>
                    <button class="move down" data-dir="down">▼</button>
                    <button class="move right" data-dir="right">▶</button>
                </div>

                <button class="action" id="interact">
                    ✦ INTERACTUAR
                </button>

            </div>

            <div class="instructions">
                💡 Usa las flechas del teclado o los controles táctiles.
                Para hablar con alguien, acércate y pulsa INTERACTUAR.
            </div>

        </div>

        <script>
        const canvas = document.getElementById("game");
        const ctx = canvas.getContext("2d");

        const player = {x:55,y:315,speed:3};
        const keysPressed = {};

        let completed = [false,false,false];
        let current = 0;
        let score = 0;
        let activeQuiz = false;
        let nearPlace = -1;
        let mode = 1;
        let selectedWords = [];

        const places = [
            {
                x:145,y:115,
                icon:"🏛️",
                title:"Livello 1 — La piazza",
                intro:"Un habitante quiere saludarte. ¡Ayúdalo!",
                questions:[
                    {q:"¿Qué significa CIAO?",a:["Hola","Gracias","Agua","Tren"],c:0},
                    {q:"¿Cómo se dice GRACIAS?",a:["Prego","Grazie","Ciao","Pane"],c:1},
                    {q:"¿Qué significa BUONGIORNO?",a:["Buenas noches","Adiós","Buenos días","Por favor"],c:2}
                ]
            },
            {
                x:330,y:115,
                icon:"🍦",
                title:"Livello 2 — La gelateria",
                intro:"¡El gelatero necesita ayuda con los pedidos!",
                questions:[
                    {q:"¿Qué significa GELATO?",a:["Pan","Helado","Leche","Agua"],c:1},
                    {q:"¿Cómo se dice FRESA?",a:["Fragola","Limone","Mela","Pane"],c:0},
                    {q:"¿Qué significa PER FAVORE?",a:["De nada","Gracias","Por favor","Hola"],c:2}
                ]
            },
            {
                x:515,y:115,
                icon:"🚉",
                title:"Livello 3 — La stazione",
                intro:"¡Última parada! Encuentra el destino correcto.",
                questions:[
                    {q:"¿Qué significa TRENO?",a:["Avión","Tren","Barco","Coche"],c:1},
                    {q:"¿Cómo se dice AGUA?",a:["Latte","Pane","Acqua","Gelato"],c:2},
                    {q:"¿Qué significa DOVE?",a:["Dónde","Cuándo","Quién","Cómo"],c:0}
                ]
            }
        ];

        const npcs = [
            {
                x:145,y:190,
                icon:"🧑🏻",
                name:"Luca",
                italian:"«Ciao! Come ti chiami?»",
                spanish:"¡Hola! ¿Cómo te llamas?",
                task:"Arma tu respuesta en italiano tocando las palabras.",
                hint:"💡 Pista: empieza con «Mi chiamo...»",
                words:["Mi", "chiamo", "Antonio", "Vorrei", "un", "gelato"],
                correctPrefix:"mi chiamo",
                minWords:3,
                success:"«Piacere di conoscerti!» — ¡Encantado de conocerte!"
            },
            {
                x:330,y:190,
                icon:"👨🏻‍🍳",
                name:"Marco — Il gelataio",
                italian:"«Cosa desideri?»",
                spanish:"¿Qué deseas?",
                task:"Pide un helado en italiano tocando las palabras.",
                hint:"💡 Pista: empieza con «Vorrei...» (Quisiera...)",
                words:["Vorrei", "un", "gelato", "Mi", "chiamo", "stazione"],
                correctPrefix:"vorrei",
                minWords:2,
                success:"«Ecco il tuo ordine!» — ¡Aquí tienes tu pedido!"
            },
            {
                x:515,y:190,
                icon:"🧳",
                name:"Sofia — La viaggiatrice",
                italian:"«Scusa, dove si trova la stazione?»",
                spanish:"Disculpa, ¿dónde está la estación?",
                task:"Indica dónde está la estación tocando las palabras.",
                hint:"💡 Pista: empieza con «La stazione...»",
                words:["La", "stazione", "è", "qui", "Vorrei", "ciao"],
                correctPrefix:"la stazione",
                minWords:2,
                success:"«Grazie mille!» — ¡Muchas gracias!"
            }
        ];

        function rect(x,y,w,h,color) {
            ctx.fillStyle=color;
            ctx.fillRect(x,y,w,h);
        }

        function text(t,x,y,size,color="#F1E8D5") {
            ctx.fillStyle=color;
            ctx.font="bold "+size+"px monospace";
            ctx.textAlign="center";
            ctx.fillText(t,x,y);
        }

        function drawTree(x,y) {
            rect(x+9,y+18,10,19,"#74452D");
            rect(x,y+5,28,18,"#245332");
            rect(x+5,y,18,22,"#397044");
            rect(x+8,y+5,5,5,"#5D8C4A");
        }

        function drawHouse(x,y,color,emoji) {
            rect(x,y+20,75,53,color);
            rect(x-5,y+14,85,12,"#713F31");
            rect(x+9,y+33,15,17,"#D8C08B");
            rect(x+49,y+33,15,17,"#D8C08B");
            rect(x+30,y+43,16,30,"#70452F");
            text(emoji,x+38,y+8,20);
        }

        function drawPlayer() {
            let x=Math.round(player.x);
            let y=Math.round(player.y);

            rect(x-9,y+14,20,5,"#315238");
            rect(x-9,y+10,7,6,"#49352D");
            rect(x+3,y+10,7,6,"#49352D");
            rect(x-9,y-5,19,17,"#355D9A");
            rect(x-11,y-2,4,11,"#E9B58D");
            rect(x+10,y-2,4,11,"#E9B58D");
            rect(x-8,y-19,17,15,"#E9B58D");
            rect(x-9,y-23,19,7,"#633D2B");
            rect(x-8,y-25,14,5,"#633D2B");
            rect(x-4,y-14,3,3,"#20251E");
            rect(x+4,y-14,3,3,"#20251E");
            rect(x-13,y-4,5,12,"#B87935");
            rect(x-8,y-25,17,4,"#C94F42");
            rect(x-3,y-29,9,4,"#C94F42");
        }

        function drawMap() {
            rect(0,0,640,400,mode===1 ? "#57905A" : "#496D76");

            for(let y=0;y<400;y+=32) {
                for(let x=0;x<640;x+=32) {
                    if((x+y)%64===0) {
                        rect(x+5,y+8,4,4,"#70A665");
                    }
                    if((x*y)%7===0) {
                        rect(x+20,y+22,3,3,"#3F7948");
                    }
                }
            }

            rect(0,275,640,78,"#C5A878");
            rect(0,287,640,4,"#DCC79C");
            rect(0,340,640,4,"#A8895E");

            rect(115,145,70,145,"#C5A878");
            rect(300,145,65,145,"#C5A878");
            rect(485,145,65,145,"#C5A878");
            rect(90,250,460,45,"#D5BC8B");
            rect(105,258,430,5,"#E7D2A8");

            drawHouse(110,48,"#C87C50","🏛️");
            drawHouse(295,48,"#D49A55","🍦");
            drawHouse(480,48,"#B96E55","🚉");

            drawTree(25,50);
            drawTree(55,175);
            drawTree(240,175);
            drawTree(420,175);
            drawTree(590,175);
            drawTree(590,310);
            drawTree(35,335);
            drawTree(240,335);

            text("☀️",570,38,25);
            text("🌷",75,260,17);
            text("🌷",565,260,17);

            if(mode===1) {
                places.forEach((p,i)=>{
                    text(
                        completed[i] ? "✓" : (i<=current ? "!" : "🔒"),
                        p.x+38,p.y+8,19,
                        completed[i] ? "#FFE68A" : "#FFFFFF"
                    );
                });

                if(current>=3) {
                    text("🎁",545,325,38);
                    text("TESORO",545,355,12);
                }

            } else {
                npcs.forEach((p,i)=>{
                    text(["🧑🏻","👨🏻‍🍳","🧳"][i],p.x+12,p.y+5,30);
                    text(["LUCA","MARCO","SOFIA"][i],p.x+12,p.y+28,11);
                    text(completed[i] ? "✓" : "!",p.x+12,p.y+43,16,"#FFE68A");
                });
            }

            drawPlayer();
        }

        function draw() {
            drawMap();

            let target=null;

            if(mode===1 && current<3) {
                target=places[current];
            }
            else if(mode===1 && current>=3) {
                target={x:545,y:325};
            }
            else if(mode===2 && current<3) {
                target=npcs[current];
            }

            if(target) {
                let distance=Math.hypot(
                    player.x-target.x,
                    player.y-target.y
                );

                if(distance<48) {
                    nearPlace=current;
                    text("¡PULSA INTERACTUAR!",320,385,15,"#FFF1B7");
                } else {
                    nearPlace=-1;
                }
            } else {
                nearPlace=-1;
            }

            requestAnimationFrame(draw);
        }

        function move() {
            if(activeQuiz || document.querySelector(".modal.show")) {
                return;
            }

            let dx=0;
            let dy=0;

            if(keysPressed.left) dx=-1;
            if(keysPressed.right) dx=1;
            if(keysPressed.up) dy=-1;
            if(keysPressed.down) dy=1;

            if(dx||dy) {
                let length=Math.hypot(dx,dy);

                player.x+=dx/length*player.speed;
                player.y+=dy/length*player.speed;

                player.x=Math.max(15,Math.min(625,player.x));
                player.y=Math.max(25,Math.min(375,player.y));
            }
        }

        function loopMove() {
            move();
            setTimeout(loopMove,16);
        }

        document.addEventListener("keydown",e=>{
            let k=e.key.toLowerCase();

            if(["arrowup","arrowdown","arrowleft","arrowright"," "].includes(k)) {
                e.preventDefault();
            }

            if(k==="arrowup"||k==="w") keysPressed.up=true;
            if(k==="arrowdown"||k==="s") keysPressed.down=true;
            if(k==="arrowleft"||k==="a") keysPressed.left=true;
            if(k==="arrowright"||k==="d") keysPressed.right=true;

            if(k===" " && !e.repeat) {
                interact();
            }

            if(k==="enter" &&
                document.getElementById("dialogue").classList.contains("show")) {
                checkBuiltPhrase();
            }
        });

        document.addEventListener("keyup",e=>{
            let k=e.key.toLowerCase();

            if(k==="arrowup"||k==="w") keysPressed.up=false;
            if(k==="arrowdown"||k==="s") keysPressed.down=false;
            if(k==="arrowleft"||k==="a") keysPressed.left=false;
            if(k==="arrowright"||k==="d") keysPressed.right=false;
        });

        document.querySelectorAll(".move").forEach(btn=>{
            const dir=btn.dataset.dir;

            btn.addEventListener("pointerdown",e=>{
                e.preventDefault();
                keysPressed[dir]=true;
                btn.setPointerCapture(e.pointerId);
            });

            ["pointerup","pointercancel","lostpointercapture"].forEach(ev=>{
                btn.addEventListener(ev,()=>{
                    keysPressed[dir]=false;
                });
            });
        });

        document.getElementById("interact").addEventListener("click",interact);

        function interact() {
            if(document.querySelector(".modal.show")) return;

            if(mode===1 && current>=3 && nearPlace===3) {
                document.getElementById("gift").classList.add("show");
                return;
            }

            if(nearPlace!==current || activeQuiz) return;

            if(mode===1) {
                openQuiz(current);
            }
            else if(mode===2) {
                openDialogue(current);
            }
        }

        // NIVEL 1: PREGUNTAS
        let qIndex=0;

        function openQuiz(n) {
            activeQuiz=true;

            let p=places[n];

            document.getElementById("quizIcon").textContent=p.icon;
            document.getElementById("quizTitle").textContent=p.title;
            document.getElementById("quizInstruction").textContent=p.intro;
            document.getElementById("quiz").classList.add("show");

            showQuestion(0);
        }

        function showQuestion(n) {
            qIndex=n;

            let q=places[current].questions[n];

            document.getElementById("quizQuestion").textContent=
                (n+1)+"/3 — "+q.q;

            document.getElementById("feedback").textContent="";

            let container=document.getElementById("answers");
            container.innerHTML="";

            q.a.forEach((answer,i)=>{
                let b=document.createElement("button");

                b.className="answer";
                b.textContent=answer;
                b.onclick=()=>answerQuestion(i);

                container.appendChild(b);
            });
        }

        function answerQuestion(i) {
            let q=places[current].questions[qIndex];
            let feedback=document.getElementById("feedback");

            if(i===q.c) {
                feedback.textContent="✨ Bravissimo! ¡Correcto!";

                document.querySelectorAll(".answer").forEach(b=>{
                    b.disabled=true;
                });

                setTimeout(()=>{
                    if(qIndex<2) {
                        showQuestion(qIndex+1);
                    }
                    else {
                        completed[current]=true;
                        current++;
                        score+=100;

                        document.getElementById("keys").textContent=current;
                        document.getElementById("score").textContent=score;

                        document.getElementById("quiz").classList.remove("show");

                        document.getElementById("hint").textContent=
                            current<3
                            ? "¡Conseguiste una llave! Busca el siguiente lugar en el mapa."
                            : "¡Tienes las tres llaves! Encuentra el cofre y pulsa INTERACTUAR.";

                        activeQuiz=false;
                    }
                },850);

            } else {
                feedback.textContent="❌ Non è corretto. ¡Prueba otra vez!";
            }
        }

        // REGALO
        function openGift() {
            document.getElementById("gift").classList.remove("show");
            document.getElementById("giftOpen").classList.add("show");
        }

        function startLevelTwo() {
            document.getElementById("giftOpen").classList.remove("show");

            mode=2;
            current=0;
            completed=[false,false,false];

            player.x=55;
            player.y=315;

            document.getElementById("hint").textContent=
                "NIVEL 2: Acércate a cada personaje y arma tu respuesta en italiano tocando las palabras.";

            document.getElementById("keys").textContent="0";
            document.getElementById("score").textContent=score;
        }

        // NIVEL 2: ARMAR FRASES TOCANDO PALABRAS
        function renderWordBank(npc) {
            const bank = document.getElementById("wordBank");
            bank.innerHTML = "";

            npc.words.forEach((word, idx) => {
                const btn = document.createElement("button");
                btn.type = "button";
                btn.className = "word-btn";
                btn.textContent = word;
                btn.disabled = selectedWords.some(item => item.index === idx);
                btn.onclick = () => {
                    selectedWords.push({ index: idx, word: word });
                    renderBuiltPhrase();
                    renderWordBank(npc);
                };
                bank.appendChild(btn);
            });
        }

        function renderBuiltPhrase() {
            const box = document.getElementById("builtPhrase");
            if (selectedWords.length === 0) {
                box.innerHTML = '<span class="placeholder-text">Toca las palabras para formar tu respuesta...</span>';
                return;
            }
            box.textContent = selectedWords.map(item => item.word).join(" ");
        }

        function undoLastWord() {
            if (selectedWords.length === 0) return;
            selectedWords.pop();
            renderBuiltPhrase();
            renderWordBank(npcs[current]);
        }

        function clearBuiltPhrase() {
            selectedWords = [];
            renderBuiltPhrase();
            renderWordBank(npcs[current]);
            document.getElementById("writeFeedback").textContent = "";
        }

        function openDialogue(n) {
            activeQuiz = true;
            selectedWords = [];

            let npc = npcs[n];

            document.getElementById("npcIcon").textContent = npc.icon;
            document.getElementById("npcName").textContent = npc.name;
            document.getElementById("npcItalian").textContent = npc.italian;
            document.getElementById("npcSpanish").textContent = npc.spanish;
            document.getElementById("npcTask").textContent = npc.task;
            document.getElementById("npcHint").textContent = npc.hint;
            document.getElementById("writeFeedback").textContent = "";

            renderBuiltPhrase();
            renderWordBank(npc);

            document.getElementById("dialogue").classList.add("show");
        }

        function checkBuiltPhrase() {
            let npc = npcs[current];
            let feedback = document.getElementById("writeFeedback");

            if (selectedWords.length === 0) {
                feedback.textContent = "✏️ ¡Toca las palabras para armar tu respuesta primero!";
                return;
            }

            let built = selectedWords.map(item => item.word).join(" ").toLowerCase().trim();
            let validStart = built.startsWith(npc.correctPrefix);
            let enoughWords = selectedWords.length >= npc.minWords;

            if (validStart && enoughWords) {
                feedback.textContent = "✨ Perfetto! " + npc.success;

                score += 150;
                document.getElementById("score").textContent = score;

                setTimeout(() => {
                    completed[current] = true;
                    current++;

                    document.getElementById("dialogue").classList.remove("show");
                    document.getElementById("keys").textContent = current;
                    selectedWords = [];
                    activeQuiz = false;

                    if (current < 3) {
                        document.getElementById("hint").textContent =
                            "¡Conversación completada! Busca al siguiente personaje.";
                    } else {
                        document.getElementById("hint").textContent =
                            "¡Has hablado con todos! ¡Misión completada!";
                        document.getElementById("final").classList.add("show");
                    }
                }, 1400);
            } else {
                feedback.textContent =
                    "❌ ¡Inténtalo otra vez! Revisa la pista y completa la frase.";
            }
        }

        // REINICIAR
        function restart() {
            current=0;
            score=0;
            mode=1;
            selectedWords=[];

            completed=[false,false,false];

            player.x=55;
            player.y=315;

            activeQuiz=false;
            nearPlace=-1;

            document.getElementById("keys").textContent="0";
            document.getElementById("score").textContent="0";

            document.querySelectorAll(".modal").forEach(m=>{
                m.classList.remove("show");
            });

            document.getElementById("hint").textContent=
                "Usa le frecce per muoverti. Acércate a los lugares y pulsa INTERACTUAR.";
        }

        draw();
        loopMove();

        </script>
        </body>
        </html>
        """

        st.components.v1.html(html_dia9, height=810, scrolling=True)

    #DIAAAAAAAAAAA 10
    #--------------------------------------------------
    elif dia == 10:

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:3px;">
            CAZA DE ESTRELLAS
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Las estrellas rebotan por el cielo nocturno.<br>
            Atrapa <b>20 estrellas</b> para desbloquear el mensaje secreto del Día 11.
        </p>
        """, unsafe_allow_html=True)

        html_dia10 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: transparent;
                color: #F1E8D5;
                font-family: Georgia, serif;
                text-align: center;
                user-select: none;
                -webkit-user-select: none;
            }

            .wrap {
                max-width: 560px;
                margin: auto;
                padding: 6px;
            }

            .hud {
                display: flex;
                justify-content: space-between;
                align-items: center;
                gap: 10px;
                background: #20392D;
                border: 2px solid #C9A96A;
                border-radius: 12px;
                padding: 10px 14px;
                margin-bottom: 10px;
                font-size: 14px;
                color: #E8D5AE;
            }

            .progress-track {
                flex: 1;
                height: 10px;
                background: #142A21;
                border: 1px solid #806039;
                border-radius: 999px;
                overflow: hidden;
            }

            .progress-fill {
                height: 100%;
                width: 0%;
                background: linear-gradient(90deg, #C9A96A, #F1D477);
                transition: width 0.25s ease;
            }

            canvas {
                display: block;
                width: 100%;
                height: auto;
                background: radial-gradient(circle at top, #1B3A2E 0%, #0E1D17 100%);
                border: 2px solid #C9A96A;
                border-radius: 14px;
                box-shadow: 0 8px 22px rgba(0,0,0,0.35);
                cursor: pointer;
                touch-action: none;
            }

            .phrase-banner {
                min-height: 48px;
                display: flex;
                align-items: center;
                justify-content: center;
                background: #20392D;
                border: 1px solid #C9A96A;
                border-radius: 12px;
                padding: 10px 14px;
                margin-top: 10px;
                color: #F1E8D5;
                font-size: 15px;
                line-height: 1.45;
                text-align: center;
            }

            .surprise-card {
                display: none;
                margin-top: 14px;
                background: linear-gradient(145deg, #FFF9EC, #F4E6C8);
                color: #20392D;
                border: 2px solid #C9A96A;
                border-radius: 16px;
                padding: 22px 18px;
                box-shadow: 0 10px 26px rgba(0,0,0,0.35);
                animation: aparecerSorpresa 0.45s ease;
                text-align: center;
            }

            .surprise-card.show {
                display: block;
            }

            @keyframes aparecerSorpresa {
                from { opacity: 0; transform: translateY(10px); }
                to { opacity: 1; transform: translateY(0); }
            }

            .surprise-card h3 {
                margin: 8px 0 8px;
                color: #641E28;
                font-size: 22px;
                text-align: center;
            }

            .surprise-card p {
                margin: 0 0 12px;
                color: #20392D;
                font-size: 15px;
                line-height: 1.6;
                text-align: center;
            }

            .cipher-box {
                background: #142A21;
                color: #F1D477;
                border: 1px dashed #C9A96A;
                border-radius: 10px;
                padding: 12px;
                margin: 12px 0;
                font-family: monospace;
                font-size: 16px;
                font-weight: bold;
                letter-spacing: 1px;
                word-break: break-word;
                text-align: center;
            }

            .decode-input {
                width: 100%;
                max-width: 360px;
                padding: 10px 12px;
                border: 2px solid #806039;
                border-radius: 10px;
                background: #FFFFFF;
                color: #142A21;
                font-family: Georgia, serif;
                font-size: 15px;
                text-align: center;
                margin: 6px auto 10px;
                display: block;
            }

            .btn-gold {
                background: #641E28;
                color: #F5E8D3;
                border: 1px solid #C9A96A;
                border-radius: 10px;
                padding: 9px 15px;
                font-family: Georgia, serif;
                font-size: 14px;
                cursor: pointer;
                margin: 4px;
            }

            .btn-gold:hover {
                background: #842D38;
            }

            .btn-hint {
                background: #20392D;
                color: #E8D5AE;
                border: 1px solid #806039;
                border-radius: 10px;
                padding: 9px 14px;
                font-family: Georgia, serif;
                font-size: 13px;
                cursor: pointer;
                margin: 4px;
            }

            .feedback-msg {
                min-height: 24px;
                margin-top: 8px;
                font-size: 14px;
                font-weight: bold;
                color: #641E28;
                text-align: center;
            }

            .unlocked-box {
                display: none;
                margin-top: 12px;
                background: #20392D;
                color: #F1E8D5;
                border-radius: 12px;
                padding: 14px;
                border: 1px solid #C9A96A;
                text-align: center;
            }

            .unlocked-box.show {
                display: block;
            }

            .unlocked-box p {
                color: #F1E8D5;
                margin: 0;
                text-align: center;
            }

            .btn-restart {
                background: #641E28;
                color: #F5E8D3;
                border: 1px solid #C9A96A;
                border-radius: 10px;
                padding: 10px 18px;
                font-family: Georgia, serif;
                font-size: 14px;
                cursor: pointer;
                margin-top: 12px;
            }

            .btn-restart:hover {
                background: #842D38;
            }
        </style>
        </head>
        <body>
        <div class="wrap">
            <div class="hud">
                <span>✦ <b id="caughtCount">0</b> / 20</span>
                <div class="progress-track">
                    <div class="progress-fill" id="progressBar"></div>
                </div>
                <span id="statusText">¡Atrápala!</span>
            </div>

            <canvas id="sky" width="560" height="420"></canvas>

            <div class="phrase-banner" id="phraseBox">
                Toca o haz clic sobre las estrellas que rebotan...
            </div>

            <div class="surprise-card" id="surpriseBox">
                <div style="font-size:32px;">🔐✨</div>
                <h3>Mensaje Secreto del Día 11</h3>
                <p>
                    Atrapaste las 20 estrellas. Descifra este mensaje para saber qué te espera mañana:
                </p>

                <div class="cipher-box" id="cipherText"></div>

                <input
                    type="text"
                    id="secretInput"
                    class="decode-input"
                    placeholder="Escribe aquí el mensaje descifrado..."
                    autocomplete="off"
                >

                <div>
                    <button class="btn-gold" type="button" onclick="checkSecret()">
                        Comprobar mensaje
                    </button>
                    <button class="btn-hint" type="button" onclick="showHint()">
                        💡 Pista
                    </button>
                </div>

                <div class="feedback-msg" id="decodeFeedback"></div>

                <div class="unlocked-box" id="unlockedBox">
                    <p>
                        🎁 <b>¡Descifrado!</b> Mañana en el Día 11 te espera una sorpresa especial. ¡No te lo pierdas, mi amor! ♥
                    </p>
                </div>
            </div>

            <button class="btn-restart" type="button" onclick="resetGame()">
                ↻ Jugar de nuevo
            </button>
        </div>

        <script>
        const canvas = document.getElementById("sky");
        const ctx = canvas.getContext("2d");

        const META = 20;
        const NUM_ESTRELLAS = 7;

        // Cada palabra está escrita al revés; cambia este texto y RESPUESTA_SECRETA a tu gusto
        const MENSAJE_CIFRADO = "AL ABMOB";
        const RESPUESTA_SECRETA = "La bomba";
        const PISTA_TEXTO = "Pista: cada palabra está escrita al revés (lee de derecha a izquierda palabra por palabra).";

        const frases = [
            "Cada momento contigo ilumina mis días.",
            "Tu sonrisa siempre es mi favorita.",
            "Qué bonito es coincidir contigo.",
            "Me encanta cómo haces todo especial.",
            "Un recuerdo más guardado en el corazón.",
            "Gracias por estar y ser como eres.",
            "Siempre encuentro paz cuando pienso en ti.",
            "Cada detalle tuyo me enamora un poco más.",
            "Seguimos sumando días bonitos.",
            "La mitad del camino estelar completada.",
            "Contigo hasta los días simples son mágicos.",
            "Eres una de las mejores cosas que me han pasado.",
            "Un abrazo tuyo lo arregla casi todo.",
            "Qué suerte la mía de compartir esto contigo.",
            "Ya casi llegamos a las 20 estrellas.",
            "Cada risa tuya es un regalo.",
            "Vamos por las últimas estrellas.",
            "Casi listo... ¡solo faltan unas cuantas!",
            "¡Penúltima estrella atrapada!",
            "¡Veinte estrellas! Tu mensaje secreto está listo."
        ];

        const bgStars = Array.from({ length: 45 }, () => ({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            r: Math.random() * 1.6 + 0.5,
            phase: Math.random() * Math.PI * 2
        }));

        let stars = [];
        let caught = 0;
        let finished = false;
        let bursts = [];

        document.getElementById("cipherText").textContent = MENSAJE_CIFRADO;

        function normalizeText(str) {
            return str
                .toLowerCase()
                .trim()
                .normalize("NFD")
                .replace(/[\u0300-\u036f]/g, "")
                .replace(/[^a-z0-9\s]/g, "")
                .replace(/\s+/g, " ");
        }

        function showHint() {
            document.getElementById("decodeFeedback").textContent = PISTA_TEXTO;
        }

        function checkSecret() {
            const val = normalizeText(document.getElementById("secretInput").value);
            const expected = normalizeText(RESPUESTA_SECRETA);
            const fb = document.getElementById("decodeFeedback");

            if (!val) {
                fb.textContent = "Escribe primero lo que descifraste.";
                return;
            }

            if (val === expected) {
                fb.textContent = "¡Correcto!";
                document.getElementById("unlockedBox").classList.add("show");
            } else {
                fb.textContent = "Aún no coincide del todo. ¡Inténtalo de nuevo o usa la pista!";
            }
        }

        function randomSpeed() {
            const dir = Math.random() < 0.5 ? -1 : 1;
            return dir * (1.4 + Math.random() * 1.4);
        }

        function createBouncingStar() {
            const radius = 20;
            return {
                x: radius + Math.random() * (canvas.width - radius * 2),
                y: radius + Math.random() * (canvas.height - radius * 2),
                vx: randomSpeed(),
                vy: randomSpeed(),
                r: radius,
                angle: Math.random() * Math.PI * 2,
                spin: (Math.random() - 0.5) * 0.03,
                trail: []
            };
        }

        function updateHud() {
            document.getElementById("caughtCount").textContent = caught;
            document.getElementById("progressBar").style.width = ((caught / META) * 100) + "%";
            document.getElementById("statusText").textContent = finished ? "¡Completado!" : "¡Atrápala!";
        }

        function resetGame() {
            caught = 0;
            finished = false;
            bursts = [];
            stars = Array.from({ length: NUM_ESTRELLAS }, createBouncingStar);
            document.getElementById("phraseBox").textContent = "Toca o haz clic sobre las estrellas que rebotan...";
            document.getElementById("surpriseBox").classList.remove("show");
            document.getElementById("unlockedBox").classList.remove("show");
            document.getElementById("decodeFeedback").textContent = "";
            document.getElementById("secretInput").value = "";
            updateHud();
        }

        function drawStarShape(cx, cy, spikes, outerR, innerR, rotation, color) {
            ctx.save();
            ctx.translate(cx, cy);
            ctx.rotate(rotation);
            ctx.beginPath();
            for (let i = 0; i < spikes * 2; i++) {
                const r = i % 2 === 0 ? outerR : innerR;
                const a = (i * Math.PI) / spikes;
                const px = Math.cos(a) * r;
                const py = Math.sin(a) * r;
                if (i === 0) ctx.moveTo(px, py);
                else ctx.lineTo(px, py);
            }
            ctx.closePath();
            ctx.fillStyle = color;
            ctx.shadowColor = "#F1D477";
            ctx.shadowBlur = 12;
            ctx.fill();
            ctx.restore();
        }

        function getCanvasCoords(e) {
            const rect = canvas.getBoundingClientRect();
            const scaleX = canvas.width / rect.width;
            const scaleY = canvas.height / rect.height;
            return {
                x: (e.clientX - rect.left) * scaleX,
                y: (e.clientY - rect.top) * scaleY
            };
        }

        canvas.addEventListener("pointerdown", (e) => {
            if (finished) return;
            const pos = getCanvasCoords(e);

            for (let i = stars.length - 1; i >= 0; i--) {
                const s = stars[i];
                const dist = Math.hypot(pos.x - s.x, pos.y - s.y);
                if (dist <= s.r + 10) {
                    bursts.push({ x: s.x, y: s.y, alpha: 1, r: 8 });
                    stars.splice(i, 1);
                    if (!finished && caught + stars.length < META) {
                        stars.push(createBouncingStar());
                    }

                    const fraseActual = frases[Math.min(caught, frases.length - 1)];
                    caught++;
                    updateHud();
                    document.getElementById("phraseBox").textContent = "✦ " + fraseActual;

                    if (caught >= META) {
                        finished = true;
                        stars = [];
                        updateHud();
                        document.getElementById("surpriseBox").classList.add("show");
                    }
                    break;
                }
            }
        });

        function step() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);

            const now = Date.now() * 0.003;
            for (const b of bgStars) {
                const twinkle = 0.35 + 0.65 * Math.abs(Math.sin(now + b.phase));
                ctx.fillStyle = `rgba(241, 226, 185, ${twinkle.toFixed(2)})`;
                ctx.beginPath();
                ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2);
                ctx.fill();
            }

            for (const s of stars) {
                s.trail.push({ x: s.x, y: s.y });
                if (s.trail.length > 7) s.trail.shift();

                s.x += s.vx;
                s.y += s.vy;
                s.angle += s.spin;

                if (s.x - s.r < 0) {
                    s.x = s.r;
                    s.vx = Math.abs(s.vx);
                } else if (s.x + s.r > canvas.width) {
                    s.x = canvas.width - s.r;
                    s.vx = -Math.abs(s.vx);
                }

                if (s.y - s.r < 0) {
                    s.y = s.r;
                    s.vy = Math.abs(s.vy);
                } else if (s.y + s.r > canvas.height) {
                    s.y = canvas.height - s.r;
                    s.vy = -Math.abs(s.vy);
                }

                s.trail.forEach((pt, idx) => {
                    const alpha = ((idx + 1) / s.trail.length) * 0.25;
                    ctx.fillStyle = `rgba(241, 212, 119, ${alpha.toFixed(2)})`;
                    ctx.beginPath();
                    ctx.arc(pt.x, pt.y, (s.r * 0.45) * ((idx + 1) / s.trail.length), 0, Math.PI * 2);
                    ctx.fill();
                });

                drawStarShape(s.x, s.y, 5, s.r, s.r * 0.46, s.angle, "#F1D477");
            }

            for (let i = bursts.length - 1; i >= 0; i--) {
                const sp = bursts[i];
                ctx.strokeStyle = `rgba(241, 212, 119, ${sp.alpha.toFixed(2)})`;
                ctx.lineWidth = 2.5;
                ctx.beginPath();
                ctx.arc(sp.x, sp.y, sp.r, 0, Math.PI * 2);
                ctx.stroke();
                sp.r += 2.2;
                sp.alpha -= 0.06;
                if (sp.alpha <= 0) bursts.splice(i, 1);
            }

            requestAnimationFrame(step);
        }

        resetGame();
        step();
        </script>
        </body>
        </html>
        """

        st.components.v1.html(html_dia10, height=890, scrolling=True)

    #---------------------
    # =========================
    # DÍA 11 - GIRO DE BOMBA (1 MIN + RESTA 1 Y +2s EN REFLEJOS + CLAVE "11")
    # =========================
    elif dia == 11:

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:2px;">
            DÍA 11: ¿EN SERIO PENSABAS QUE ERA TAN FÁCIL?
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Observa el contador... y prepárate para lo que viene después.
        </p>
        """, unsafe_allow_html=True)

        html_dia11 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: transparent;
                color: #F1E8D5;
                font-family: Georgia, serif;
                text-align: center;
                user-select: none;
                -webkit-user-select: none;
                overflow-x: hidden;
            }

            .wrap {
                position: relative;
                max-width: 560px;
                margin: auto;
                padding: 6px;
                min-height: 430px;
            }

            .screen-flash {
                position: fixed;
                inset: 0;
                background: radial-gradient(circle, #FFF7D6 0%, #FF9E2C 45%, #D92626 85%, transparent 100%);
                opacity: 0;
                pointer-events: none;
                z-index: 50;
            }

            .screen-flash.detonate {
                animation: flashBang 0.85s cubic-bezier(0.16, 1, 0.3, 1) forwards;
            }

            @keyframes flashBang {
                0% { opacity: 0.98; transform: scale(0.95); }
                25% { opacity: 0.85; transform: scale(1.03); }
                100% { opacity: 0; transform: scale(1.15); }
            }

            #fxCanvas {
                position: fixed;
                inset: 0;
                width: 100%;
                height: 100%;
                pointer-events: none;
                z-index: 40;
            }

            .card {
                background: linear-gradient(145deg, #20392D, #142A21);
                border: 2px solid #C9A96A;
                border-radius: 16px;
                padding: 20px 16px;
                box-shadow: 0 8px 22px rgba(0,0,0,0.35);
            }

            .intro-bomb {
                font-size: 64px;
                display: inline-block;
                animation: fuseTick 0.28s infinite alternate;
                filter: drop-shadow(0 0 18px rgba(255, 120, 60, 0.85));
            }

            @keyframes fuseTick {
                from { transform: scale(1) rotate(-8deg); }
                to { transform: scale(1.2) rotate(8deg); }
            }

            .five-timer {
                font-family: monospace;
                font-size: 38px;
                font-weight: bold;
                color: #FF8A93;
                background: #0E1D17;
                border: 2px solid #E06C75;
                border-radius: 12px;
                padding: 8px 18px;
                display: inline-block;
                margin: 12px 0;
                letter-spacing: 2px;
                box-shadow: 0 0 18px rgba(224, 108, 117, 0.35);
            }

            .boom-stage {
                position: relative;
                display: none;
                background: linear-gradient(145deg, #4A141A, #1B070A);
                border: 2px solid #FF7B54;
                border-radius: 16px;
                padding: 24px 16px;
                overflow: hidden;
                box-shadow: 0 0 35px rgba(255, 90, 40, 0.35);
            }

            .boom-stage.show {
                display: block;
                animation: heavyShake 0.75s cubic-bezier(0.36, 0.07, 0.19, 0.97);
            }

            @keyframes heavyShake {
                0%, 100% { transform: translate(0, 0) rotate(0deg); }
                10% { transform: translate(-14px, -8px) rotate(-2deg); }
                20% { transform: translate(14px, 7px) rotate(2deg); }
                30% { transform: translate(-12px, 6px) rotate(-1.5deg); }
                40% { transform: translate(12px, -6px) rotate(1.5deg); }
                55% { transform: translate(-8px, 4px) rotate(-1deg); }
                70% { transform: translate(7px, -4px) rotate(1deg); }
                85% { transform: translate(-4px, 2px) rotate(0deg); }
            }

            .shockwave {
                position: absolute;
                left: 50%;
                top: 34%;
                width: 40px;
                height: 40px;
                margin-left: -20px;
                margin-top: -20px;
                border: 4px solid rgba(255, 200, 90, 0.9);
                border-radius: 50%;
                pointer-events: none;
                opacity: 0;
            }

            .boom-stage.show .shockwave {
                animation: shockRing 0.9s ease-out forwards;
            }

            @keyframes shockRing {
                0% { width: 30px; height: 30px; margin-left: -15px; margin-top: -15px; opacity: 1; }
                100% { width: 360px; height: 360px; margin-left: -180px; margin-top: -180px; opacity: 0; }
            }

            .blast-hero {
                font-size: 48px;
                display: inline-block;
                animation: blastBurst 0.75s ease-out forwards;
            }

            @keyframes blastBurst {
                0% { transform: scale(0.2) rotate(-15deg); opacity: 0; }
                50% { transform: scale(1.4) rotate(8deg); opacity: 1; }
                100% { transform: scale(1.05) rotate(0deg); opacity: 1; }
            }

            .owl-anim-wrap {
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 8px;
                min-height: 82px;
                margin: 10px 0 12px;
            }

            .owl-sprite {
                font-size: 58px;
                line-height: 1;
                display: inline-block;
            }

            .owl-sprite.knocked {
                animation: owlBlastFly 1.05s cubic-bezier(0.22, 1, 0.36, 1) forwards;
            }

            .owl-sprite.recovered {
                animation: owlStandWink 0.8s ease forwards;
            }

            @keyframes owlBlastFly {
                0% { transform: translate(0, -10px) rotate(0deg) scale(1.2); }
                35% { transform: translate(22px, -36px) rotate(135deg) scale(1.1); }
                70% { transform: translate(-6px, 8px) rotate(-105deg) scale(1); }
                100% { transform: translate(0px, 6px) rotate(-88deg) scale(1); }
            }

            @keyframes owlStandWink {
                0% { transform: translateY(6px) rotate(-88deg) scale(0.95); }
                55% { transform: translateY(-14px) rotate(10deg) scale(1.15); }
                100% { transform: translateY(0px) rotate(0deg) scale(1.08); }
            }

            .owl-happy-jump {
                font-size: 62px;
                display: inline-block;
                animation: owlJumpJoy 0.7s infinite ease-in-out;
                filter: drop-shadow(0 6px 12px rgba(201, 169, 106, 0.55));
            }

            @keyframes owlJumpJoy {
                0%, 100% { transform: translateY(0) scale(1) rotate(0deg); }
                30% { transform: translateY(-18px) scale(1.1) rotate(-7deg); }
                60% { transform: translateY(-4px) scale(0.96) rotate(7deg); }
            }

            .twist-quote {
                display: none;
                background: #0E1D17;
                border: 1px solid #C9A96A;
                border-radius: 12px;
                padding: 14px;
                margin: 12px 0 16px;
                color: #F1D477;
                font-size: 17px;
                line-height: 1.5;
            }

            .twist-quote.show {
                display: block;
                animation: popIn 0.35s ease;
            }

            @keyframes popIn {
                from { transform: scale(0.92); opacity: 0; }
                to { transform: scale(1); opacity: 1; }
            }

            .mission-stage {
                display: none;
                background: linear-gradient(145deg, #20392D, #142A21);
                border: 2px solid #C9A96A;
                border-radius: 16px;
                padding: 18px 16px;
            }

            .mission-stage.show {
                display: block;
            }

            .top-bar {
                display: flex;
                justify-content: space-between;
                align-items: center;
                background: #0E1D17;
                border: 1px solid #806039;
                border-radius: 10px;
                padding: 10px 14px;
                margin-bottom: 14px;
                font-family: monospace;
                font-size: 14px;
            }

            .clock-pill {
                color: #F1D477;
                font-weight: bold;
                font-size: 18px;
            }

            .clock-pill.danger {
                color: #FF8A93;
            }

            .meter-outer {
                width: 100%;
                height: 18px;
                background: #0E1D17;
                border: 1px solid #C9A96A;
                border-radius: 999px;
                overflow: hidden;
                margin: 12px 0;
            }

            .meter-inner {
                height: 100%;
                width: 0%;
                background: linear-gradient(90deg, #C9A96A, #F1D477);
                transition: width 0.1s ease;
            }

            .tap-btn {
                width: 100%;
                max-width: 320px;
                padding: 16px 18px;
                background: #641E28;
                color: #F5E8D3;
                border: 2px solid #C9A96A;
                border-radius: 14px;
                font-family: Georgia, serif;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
                margin: 8px auto;
                display: block;
            }

            .tap-btn:hover {
                background: #842D38;
            }

            .reflex-grid {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 10px;
                max-width: 340px;
                margin: 14px auto;
            }

            .pad-btn {
                height: 74px;
                background: #142A21;
                color: #E8D5AE;
                border: 2px solid #806039;
                border-radius: 12px;
                font-family: monospace;
                font-size: 18px;
                font-weight: bold;
                cursor: pointer;
                transition: transform 0.08s ease, background 0.1s ease;
            }

            .pad-btn.lit {
                background: #F1D477;
                color: #142A21;
                border-color: #FFF9EC;
                transform: scale(1.05);
                box-shadow: 0 0 15px rgba(241, 212, 119, 0.8);
            }

            .hold-btn {
                width: 100%;
                max-width: 320px;
                padding: 15px 18px;
                background: #2B4A3B;
                color: #F1D477;
                border: 2px solid #C9A96A;
                border-radius: 14px;
                font-family: Georgia, serif;
                font-size: 15px;
                font-weight: bold;
                cursor: pointer;
                margin: 10px auto;
                display: block;
                touch-action: none;
            }

            .hold-btn.holding {
                background: #C9A96A;
                color: #142A21;
            }

            .code-box {
                display: flex;
                justify-content: center;
                gap: 8px;
                flex-wrap: wrap;
                margin-top: 12px;
            }

            .code-input {
                width: 140px;
                padding: 10px 12px;
                border: 2px solid #C9A96A;
                border-radius: 10px;
                background: #0E1D17;
                color: #F1D477;
                font-family: monospace;
                font-size: 16px;
                text-align: center;
                text-transform: uppercase;
            }

            .btn-action {
                background: #641E28;
                color: #F5E8D3;
                border: 1px solid #C9A96A;
                border-radius: 10px;
                padding: 10px 18px;
                font-family: Georgia, serif;
                font-size: 14px;
                cursor: pointer;
                margin: 6px;
            }

            .btn-action:hover {
                background: #842D38;
            }

            .win-box {
                position: relative;
                display: none;
                background: linear-gradient(145deg, #FFF9EC, #F4E6C8);
                color: #20392D;
                border: 2px solid #C9A96A;
                border-radius: 16px;
                padding: 22px 18px;
                box-shadow: 0 10px 28px rgba(241, 212, 119, 0.35);
            }

            .win-box.show {
                display: block;
                animation: popIn 0.4s ease;
            }

            .win-box h3 {
                color: #641E28;
                margin: 6px 0 8px;
                font-size: 22px;
            }

            .final-msg {
                background: #142A21;
                color: #F1D477;
                border: 2px solid #C9A96A;
                border-radius: 12px;
                padding: 14px;
                margin: 12px 0;
                font-size: 17px;
                font-weight: bold;
                line-height: 1.5;
            }

            .confirmed-note {
                display: none;
                margin-top: 10px;
                background: #20392D;
                color: #F1E8D5;
                border-radius: 10px;
                padding: 12px;
                font-size: 14px;
            }

            .confirmed-note.show {
                display: block;
            }
        </style>
        </head>
        <body>
        <div class="screen-flash" id="screenFlash"></div>
        <canvas id="fxCanvas"></canvas>

        <div class="wrap">
            <!-- 1. CUENTA REGRESIVA INICIAL DE 5 SEGUNDOS -->
            <div class="card" id="introStage">
                <div style="font-family:monospace; font-size:12px; color:#C9A96A;">SECUENCIA INICIAL</div>
                <div class="intro-bomb" id="introBombIcon">💣</div>
                <div>
                    <div class="five-timer" id="fiveTimer">00:05</div>
                </div>
                <p style="margin:6px 0 0; font-size:14px; color:#E8D5AE;">
                    La mecha está encendida...
                </p>
            </div>

            <!-- 2. EXPLOSIÓN DRAMÁTICA + BÚHO TIRADO -> SE REINCORPORA Y GUIÑA -->
            <div class="boom-stage" id="boomStage">
                <div class="shockwave"></div>
                <div class="blast-hero">💥🔥💣</div>
                <h3 style="color:#FFD2B8; margin:6px 0; font-size:22px; letter-spacing:1px;">¡BAAAAAM!</h3>

                <div class="owl-anim-wrap">
                    <span class="owl-sprite knocked" id="owlActor">🦉</span>
                    <span id="owlStatusEmoji" style="font-size:26px;">💫</span>
                </div>

                <div class="twist-quote" id="twistQuote">
                    <b>“¿Creíste que solo desactivarias una bomba?”</b><br>
                    <span style="font-size:14px; color:#F1E8D5;">
                        Me ganó la emoción anoche así que... ahora te preparé algo más difícil.
                    </span>
                </div>

                <button class="btn-action" type="button" id="startRealMissionBtn" onclick="beginMission()" style="display:none;">
                    ⚡ Aceptar el reto (1 min)
                </button>
            </div>

            <!-- 3. MISIÓN INTERACTIVA DE 3 PASOS (1 MINUTO) -->
            <div class="mission-stage" id="missionStage">
                <div class="top-bar">
                    <span id="stepIndicator">RETO 1 / 3</span>
                    <span class="clock-pill" id="missionClock">01:00</span>
                </div>
                <div id="missionBody"></div>
            </div>

            <!-- 4. CIERRE FINAL -->
            <div class="win-box" id="winBox">
                <div style="display:flex; align-items:center; justify-content:center; gap:8px; min-height:76px;">
                    <span style="font-size:28px;">✨</span>
                    <span class="owl-happy-jump">🦉</span>
                    <span style="font-size:28px;">⭐</span>
                </div>
                <h3>¡AHORA SÍ LO LOGRASTE!</h3>
                <p style="color:#20392D; margin:0 0 10px;">
                    Superaste la sorpresa del Día 11. Aquí tienes tu mensaje:
                </p>
                <div class="final-msg">
                    ¡Hoy si, feliz día 11, mi amor! Te adoro con toda mi vida, te amo. ♥
                </div>
                <button class="btn-action" type="button" onclick="confirmFinal()">
                    ✓ Confirmar mensaje
                </button>
                <button class="btn-action" type="button" onclick="restartAll()">
                    ↺ Repetir desde los 5s
                </button>
                <div class="confirmed-note" id="confirmedNote">
                    Te amo muchísimo, sabía que lo lograrías. Tú puedes con todo.
                </div>
            </div>
        </div>

        <script>
        let fiveInterval = null;
        let missionInterval = null;
        let reflexInterval = null;
        let holdInterval = null;
        let fxAnimId = null;

        const MISSION_START_SECONDS = 60; // 1 minuto
        let missionSeconds = MISSION_START_SECONDS;
        let currentMission = 1;
        let activeMode = "intro";

        // Reto 1: 50 toques / barra espaciadora
        let taps = 0;
        const TARGET_TAPS = 50;

        // Reto 2: reflejos rápidos (8 aciertos, cambia cada 580 ms; fallo resta 1 y suma +2s)
        let reflexHits = 0;
        const TARGET_REFLEX = 8;
        let litIndex = 0;

        // Reto 3: estabilizador al 100% + clave "11"
        let holdCharge = 0;
        let isHolding = false;
        let stabilized = false;

        const canvas = document.getElementById("fxCanvas");
        const ctx = canvas.getContext("2d");
        let particles = [];

        function resizeCanvas() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }
        window.addEventListener("resize", resizeCanvas);
        resizeCanvas();

        function spawnBlastParticles() {
            resizeCanvas();
            particles = [];
            const cx = canvas.width / 2;
            const cy = Math.min(canvas.height * 0.36, 220);
            const colors = ["#FFF3B0", "#FF9F1C", "#FF4D4D", "#C9A96A", "#FFE66D"];

            for (let i = 0; i < 65; i++) {
                const angle = (Math.PI * 2 * i) / 65 + (Math.random() - 0.5) * 0.25;
                const speed = 3 + Math.random() * 9;
                particles.push({
                    x: cx,
                    y: cy,
                    vx: Math.cos(angle) * speed,
                    vy: Math.sin(angle) * speed - 2.5,
                    size: 3 + Math.random() * 5,
                    color: colors[i % colors.length],
                    alpha: 1,
                    gravity: 0.22
                });
            }

            if (fxAnimId) cancelAnimationFrame(fxAnimId);
            function stepFx() {
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                let alive = 0;
                for (const p of particles) {
                    if (p.alpha <= 0.02) continue;
                    alive++;
                    p.x += p.vx;
                    p.y += p.vy;
                    p.vy += p.gravity;
                    p.vx *= 0.985;
                    p.alpha -= 0.018;

                    ctx.save();
                    ctx.globalAlpha = Math.max(0, p.alpha);
                    ctx.fillStyle = p.color;
                    ctx.beginPath();
                    ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
                    ctx.fill();
                    ctx.restore();
                }
                if (alive > 0) {
                    fxAnimId = requestAnimationFrame(stepFx);
                } else {
                    ctx.clearRect(0, 0, canvas.width, canvas.height);
                }
            }
            fxAnimId = requestAnimationFrame(stepFx);
        }

        function startWinStarParticles() {
            resizeCanvas();
            particles = [];
            const stars = ["⭐", "✨", "💛", "🌟", "🦉"];
            for (let i = 0; i < 55; i++) {
                particles.push({
                    isEmoji: true,
                    glyph: stars[i % stars.length],
                    x: Math.random() * canvas.width,
                    y: -20 - Math.random() * 140,
                    vx: (Math.random() - 0.5) * 2.2,
                    vy: 2.2 + Math.random() * 3.5,
                    rot: Math.random() * Math.PI * 2,
                    vRot: (Math.random() - 0.5) * 0.1,
                    size: 16 + Math.random() * 12,
                    alpha: 1
                });
            }

            if (fxAnimId) cancelAnimationFrame(fxAnimId);
            function stepWinFx() {
                if (activeMode !== "win") {
                    ctx.clearRect(0, 0, canvas.width, canvas.height);
                    return;
                }
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                for (const p of particles) {
                    p.x += p.vx;
                    p.y += p.vy;
                    p.rot += p.vRot;
                    if (p.y > canvas.height + 30) {
                        p.y = -20;
                        p.x = Math.random() * canvas.width;
                    }
                    ctx.save();
                    ctx.globalAlpha = 0.92;
                    ctx.translate(p.x, p.y);
                    ctx.rotate(p.rot);
                    ctx.font = `${p.size}px serif`;
                    ctx.textAlign = "center";
                    ctx.textBaseline = "middle";
                    ctx.fillText(p.glyph, 0, 0);
                    ctx.restore();
                }
                fxAnimId = requestAnimationFrame(stepWinFx);
            }
            fxAnimId = requestAnimationFrame(stepWinFx);
        }

        function startFiveSecondCountdown() {
            clearInterval(fiveInterval);
            activeMode = "intro";
            let s = 5;
            document.getElementById("fiveTimer").textContent = "00:05";

            fiveInterval = setInterval(() => {
                s--;
                if (s > 0) {
                    document.getElementById("fiveTimer").textContent = "00:0" + s;
                } else {
                    document.getElementById("fiveTimer").textContent = "00:00";
                    clearInterval(fiveInterval);
                    showBoomAndTwist();
                }
            }, 1000);
        }

        function showBoomAndTwist() {
            clearInterval(holdInterval);
            isHolding = false;
            activeMode = "boom";
            document.getElementById("introStage").style.display = "none";
            document.getElementById("missionStage").classList.remove("show");
            document.getElementById("winBox").classList.remove("show");

            const flash = document.getElementById("screenFlash");
            flash.classList.remove("detonate");
            void flash.offsetWidth;
            flash.classList.add("detonate");

            spawnBlastParticles();

            const boom = document.getElementById("boomStage");
            const owl = document.getElementById("owlActor");
            const statusEmoji = document.getElementById("owlStatusEmoji");
            const quote = document.getElementById("twistQuote");
            const btn = document.getElementById("startRealMissionBtn");

            boom.classList.remove("show");
            void boom.offsetWidth;

            quote.classList.remove("show");
            btn.style.display = "none";
            statusEmoji.textContent = "💫";
            owl.textContent = "🦉";
            owl.className = "owl-sprite knocked";
            boom.classList.add("show");

            setTimeout(() => {
                owl.className = "owl-sprite recovered";
                owl.textContent = "😉";
                statusEmoji.textContent = "🦉";
                quote.classList.add("show");
                btn.style.display = "inline-block";
            }, 1550);
        }

        function beginMission() {
            activeMode = "mission";
            currentMission = 1;
            missionSeconds = MISSION_START_SECONDS;
            taps = 0;
            reflexHits = 0;
            holdCharge = 0;
            isHolding = false;
            stabilized = false;

            document.getElementById("boomStage").classList.remove("show");
            document.getElementById("missionStage").classList.add("show");
            updateMissionClock();
            renderMissionStep();

            clearInterval(missionInterval);
            missionInterval = setInterval(() => {
                missionSeconds--;
                updateMissionClock();
                if (missionSeconds <= 0) {
                    clearInterval(missionInterval);
                    clearInterval(reflexInterval);
                    clearInterval(holdInterval);
                    showBoomAndTwist();
                }
            }, 1000);
        }

        function formatClock(totalSecs) {
            const safe = Math.max(0, totalSecs);
            const mins = Math.floor(safe / 60);
            const secs = safe % 60;
            return String(mins).padStart(2, "0") + ":" + String(secs).padStart(2, "0");
        }

        function updateMissionClock() {
            const el = document.getElementById("missionClock");
            if (!el) return;
            el.textContent = formatClock(missionSeconds);
            if (missionSeconds <= 12) {
                el.classList.add("danger");
            } else {
                el.classList.remove("danger");
            }
        }

        function renderMissionStep() {
            clearInterval(reflexInterval);
            clearInterval(holdInterval);
            isHolding = false;

            document.getElementById("stepIndicator").textContent = `RETO ${currentMission} / 3`;
            const body = document.getElementById("missionBody");

            if (currentMission === 1) {
                body.innerHTML = `
                    <h3 style="color:#E8D5AE; margin:4px 0 8px;">Reto 1: Descarga rápida (50 toques)</h3>
                    <p style="font-size:14px; margin:0 0 8px;">
                        Toca el botón o presiona la <b>barra espaciadora</b> 50 veces.
                    </p>
                    <div style="font-family:monospace; font-size:16px; color:#F1D477;" id="tapCounter">
                        ${taps} / ${TARGET_TAPS}
                    </div>
                    <div class="meter-outer">
                        <div class="meter-inner" id="tapBar" style="width:${(taps / TARGET_TAPS) * 100}%;"></div>
                    </div>
                    <button class="tap-btn" type="button" onclick="registerTap()">
                        ⚡ PULSAR / BARRA ESPACIADORA
                    </button>
                `;
            } else if (currentMission === 2) {
                body.innerHTML = `
                    <h3 style="color:#E8D5AE; margin:4px 0 8px;">Reto 2: Reflejos turbo</h3>
                    <p style="font-size:14px; margin:0 0 6px;">
                        Toca el cuadro iluminado antes de que cambie. Aciertos:
                        <b id="reflexCounter">${reflexHits} / ${TARGET_REFLEX}</b>
                    </p>
                    <div id="reflexPenaltyNote" style="font-size:12px; color:#FF8A93; min-height:18px; margin-bottom:6px;">
                        Si fallas un cuadro: -1 acierto y +2 segundos.
                    </div>
                    <div class="reflex-grid" id="reflexGrid">
                        ${[0,1,2,3,4,5,6,7,8].map(i => `
                            <button class="pad-btn" type="button" id="pad-${i}" onclick="hitPad(${i})">●</button>
                        `).join("")}
                    </div>
                `;
                moveLitPad();
                reflexInterval = setInterval(moveLitPad, 580);
            } else if (currentMission === 3) {
                body.innerHTML = `
                    <h3 style="color:#E8D5AE; margin:4px 0 8px;">Reto 3: Estabilizador y clave</h3>
                    <p style="font-size:14px; margin:0 0 8px;">
                        1) Mantén presionado el botón hasta llegar a <b>100%</b>.<br>
                        2) Escribe la clave (es el número de este día: <b>11</b>).
                    </p>
                    <div style="font-family:monospace; font-size:15px; color:#F1D477;" id="holdPercent">
                        ESTABILIDAD: ${Math.floor(holdCharge)}%
                    </div>
                    <div class="meter-outer">
                        <div class="meter-inner" id="holdBar" style="width:${holdCharge}%;"></div>
                    </div>
                    <button
                        class="hold-btn"
                        type="button"
                        id="holdBtn"
                        onmousedown="startHold()"
                        onmouseup="stopHold()"
                        onmouseleave="stopHold()"
                        ontouchstart="event.preventDefault(); startHold();"
                        ontouchend="stopHold();"
                    >
                        🔒 MANTENER PRESIONADO PARA ESTABILIZAR
                    </button>
                    <div class="code-box" id="codeSection" style="display:${stabilized ? 'flex' : 'none'};">
                        <input type="text" id="keyInput" class="code-input" placeholder="Clave..." maxlength="6" autocomplete="off">
                        <button class="btn-action" type="button" onclick="verifyKeyWord()">Desactivar</button>
                    </div>
                    <div id="keyMsg" style="font-size:13px; color:#FF8A93; min-height:20px; margin-top:6px;"></div>
                `;
                startHoldDecayLoop();
            }
        }

        function registerTap() {
            if (activeMode !== "mission" || currentMission !== 1) return;
            taps++;
            if (taps > TARGET_TAPS) taps = TARGET_TAPS;

            const counter = document.getElementById("tapCounter");
            const bar = document.getElementById("tapBar");
            if (counter) counter.textContent = `${taps} / ${TARGET_TAPS}`;
            if (bar) bar.style.width = `${(taps / TARGET_TAPS) * 100}%`;

            if (taps >= TARGET_TAPS) {
                currentMission = 2;
                renderMissionStep();
            }
        }

        function moveLitPad() {
            for (let i = 0; i < 9; i++) {
                const el = document.getElementById("pad-" + i);
                if (el) el.classList.remove("lit");
            }
            let nextIdx = Math.floor(Math.random() * 9);
            if (nextIdx === litIndex) nextIdx = (nextIdx + 1) % 9;
            litIndex = nextIdx;
            const activeEl = document.getElementById("pad-" + litIndex);
            if (activeEl) activeEl.classList.add("lit");
        }

        function hitPad(idx) {
            if (activeMode !== "mission" || currentMission !== 2) return;
            if (idx === litIndex) {
                reflexHits++;
                const rc = document.getElementById("reflexCounter");
                if (rc) rc.textContent = `${reflexHits} / ${TARGET_REFLEX}`;
                if (reflexHits >= TARGET_REFLEX) {
                    clearInterval(reflexInterval);
                    currentMission = 3;
                    renderMissionStep();
                } else {
                    moveLitPad();
                }
            } else {
                reflexHits = Math.max(0, reflexHits - 1);
                missionSeconds += 2;
                updateMissionClock();
                const rc = document.getElementById("reflexCounter");
                if (rc) rc.textContent = `${reflexHits} / ${TARGET_REFLEX}`;
                const note = document.getElementById("reflexPenaltyNote");
                if (note) note.textContent = "¡Te confundiste! -1 acierto y +2 segundos.";
            }
        }

        function startHold() {
            if (activeMode !== "mission" || currentMission !== 3 || stabilized) return;
            isHolding = true;
            const btn = document.getElementById("holdBtn");
            if (btn) btn.classList.add("holding");
        }

        function stopHold() {
            isHolding = false;
            const btn = document.getElementById("holdBtn");
            if (btn) btn.classList.remove("holding");
        }

        function startHoldDecayLoop() {
            clearInterval(holdInterval);
            holdInterval = setInterval(() => {
                if (activeMode !== "mission" || currentMission !== 3) {
                    clearInterval(holdInterval);
                    return;
                }
                if (!stabilized) {
                    if (isHolding) {
                        holdCharge = Math.min(100, holdCharge + 4.2);
                    } else {
                        holdCharge = Math.max(0, holdCharge - 2.2);
                    }

                    const pctEl = document.getElementById("holdPercent");
                    const barEl = document.getElementById("holdBar");
                    if (pctEl) pctEl.textContent = `ESTABILIDAD: ${Math.floor(holdCharge)}%`;
                    if (barEl) barEl.style.width = `${holdCharge}%`;

                    if (holdCharge >= 100) {
                        stabilized = true;
                        isHolding = false;
                        const btn = document.getElementById("holdBtn");
                        const sec = document.getElementById("codeSection");
                        if (btn) {
                            btn.classList.remove("holding");
                            btn.textContent = "✓ NÚCLEO ESTABILIZADO";
                        }
                        if (sec) sec.style.display = "flex";
                    }
                }
            }, 60);
        }

        function verifyKeyWord() {
            if (activeMode !== "mission" || currentMission !== 3 || !stabilized) return;
            const inp = document.getElementById("keyInput");
            const msg = document.getElementById("keyMsg");
            const val = (inp ? inp.value : "").trim();

            if (val === "11") {
                clearInterval(missionInterval);
                clearInterval(reflexInterval);
                clearInterval(holdInterval);
                activeMode = "win";
                document.getElementById("missionStage").classList.remove("show");
                document.getElementById("winBox").classList.add("show");
                startWinStarParticles();
            } else {
                if (msg) msg.textContent = "Clave incorrecta. Escribe 11.";
            }
        }

        function confirmFinal() {
            document.getElementById("confirmedNote").classList.add("show");
        }

        function restartAll() {
            clearInterval(fiveInterval);
            clearInterval(missionInterval);
            clearInterval(reflexInterval);
            clearInterval(holdInterval);
            if (fxAnimId) cancelAnimationFrame(fxAnimId);
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            document.getElementById("missionStage").classList.remove("show");
            document.getElementById("boomStage").classList.remove("show");
            document.getElementById("winBox").classList.remove("show");
            document.getElementById("confirmedNote").classList.remove("show");
            document.getElementById("introStage").style.display = "block";
            startFiveSecondCountdown();
        }

        document.addEventListener("keydown", function(e) {
            if (activeMode === "mission" && currentMission === 1) {
                if (e.code === "Space" || e.key === " ") {
                    e.preventDefault();
                    registerTap();
                }
            }
        });

        startFiveSecondCountdown();
        </script>
        </body>
        </html>
        """

        st.components.v1.html(html_dia11, height=690, scrolling=True)

   # =========================
  # =========================
    # DÍA 12 - COCINA 3D ESTILO ROBLOX (CORREGIDO)
    # =========================
    elif dia == 12:

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:2px;">
            DÍA 12: HORA DE COCINAR - RATATOULLIE
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Controla al zorrito, recoge los ingredientes y prepara un postre para regalárselo al buhito.
        </p>
        """, unsafe_allow_html=True)

        html_dia12 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        <style>
        *{box-sizing:border-box}
        body{margin:0;background:transparent;color:#F1E8D5;font-family:Georgia,serif;overflow:hidden;user-select:none}
        #game{position:relative;width:100%;height:860px;min-height:780px;overflow:hidden;border:3px solid #C9A96A;border-radius:18px;background:#142A21;box-shadow:0 10px 30px #0008}
        #world{width:100%;height:100%;display:block;touch-action:none}
        .hud{position:absolute;z-index:5;left:10px;right:10px;top:10px;display:flex;justify-content:space-between;align-items:flex-start;gap:8px;pointer-events:none}
        .hud-card{background:#142A21ed;border:1px solid #C9A96A;border-radius:12px;padding:8px 11px;box-shadow:0 4px 12px #0006;font-size:12px;pointer-events:auto}
        #recipeName{font-size:14px;color:#F1D477;font-weight:bold}
        #status{color:#E8D5AE;margin-top:4px}
        .progress{height:7px;background:#091710;border-radius:20px;overflow:hidden;margin-top:5px;width:130px}
        .bar{height:100%;width:0;background:#F1D477;transition:width .2s}
        .recipe-menu{position:absolute;z-index:6;top:78px;left:8px;right:8px;display:flex;gap:6px;justify-content:center;flex-wrap:wrap;pointer-events:auto}
        .recipe{border:1px solid #C9A96A;background:#172D23ed;color:#F1E8D5;padding:7px 10px;border-radius:10px;font-size:11px;font-family:Georgia,serif;font-weight:bold;cursor:pointer}
        .recipe.active{background:#C9A96A;color:#142A21}
        .bottom{position:absolute;z-index:6;bottom:9px;left:9px;right:9px;display:flex;flex-direction:column;gap:7px;pointer-events:none}
        .move-row{display:flex;align-items:center;justify-content:space-between;gap:10px;pointer-events:auto}
        .move-pad{display:grid;grid-template-columns:repeat(3,42px);grid-template-rows:repeat(2,38px);gap:4px}
        .move-key{border:1px solid #D9B976;background:#19372aef;color:#FFF1DC;border-radius:9px;font-size:17px;font-weight:bold;touch-action:none;user-select:none}
        .move-key:active{background:#C9A96A;color:#142A21}
        .move-help{background:#142A21ed;border:1px solid #C9A96A;border-radius:10px;padding:7px 9px;font-size:10px;line-height:1.4;text-align:left;max-width:155px}
        .move-spacer{visibility:hidden}
        .actions{display:flex;justify-content:center;gap:6px;flex-wrap:wrap;pointer-events:auto}
        .action{border:1px solid #D9B976;background:#641E28;color:#FFF1DC;padding:9px 12px;border-radius:10px;font-weight:bold;font-family:Georgia,serif;font-size:12px;cursor:pointer;box-shadow:0 3px 8px #0005}
        .action:disabled{opacity:.4;cursor:not-allowed}
        #hint{position:absolute;z-index:7;bottom:155px;left:50%;transform:translateX(-50%);background:#142A21ed;border:1px solid #C9A96A;border-radius:12px;padding:8px 13px;font-size:12px;color:#F1D477;text-align:center;width:max-content;max-width:90%;pointer-events:none}
        #interaction{position:absolute;z-index:8;top:50%;left:50%;transform:translate(-50%,-50%);display:none;background:#142A21ed;border:2px solid #C9A96A;padding:15px 20px;border-radius:14px;text-align:center;box-shadow:0 8px 30px #0009;max-width:85%}
        @media(max-width:500px){#game{height:900px;min-height:840px}.recipe{font-size:10px;padding:6px 8px}.hud-card{font-size:10px;padding:7px}.progress{width:90px}#hint{bottom:175px;font-size:11px}.action{font-size:11px;padding:8px 9px}.move-pad{grid-template-columns:repeat(3,40px);grid-template-rows:repeat(2,36px)}}
        </style>
        </head>
        <body>
        <div id="game">
            <canvas id="world"></canvas>
            <div class="hud">
                <div class="hud-card"><div id="recipeName">🥧 Pie de limón</div><div id="status">¡Bienvenido a nuestra cocina!</div></div>
                <div class="hud-card">
                    <button class="action" id="cameraBtn" onclick="startOrToggleCamera()">▶ Empezar</button>
                    <div style="margin-top:7px">🥣 Mezcla</div><div class="progress"><div class="bar" id="mixBar"></div></div>
                    <div style="margin-top:5px">🔥 Horno</div><div class="progress"><div class="bar" id="bakeBar"></div></div>
                </div>
            </div>
            <div class="recipe-menu" id="recipeMenu"></div>
            <div id="hint">Toca los ingredientes de los estantes para recogerlos.</div>
            <div id="interaction"><div id="interactionText">¡Listo!</div><button class="action" onclick="closeInteraction()">Continuar</button></div>
            <div class="bottom">
                <div class="move-row">
                    <div class="move-pad" aria-label="Controles de movimiento">
                        <button class="move-key move-spacer" tabindex="-1">·</button>
                        <button class="move-key" data-key="ArrowUp">▲</button>
                        <button class="move-key move-spacer" tabindex="-1">·</button>
                        <button class="move-key" data-key="ArrowLeft">◀</button>
                        <button class="move-key" data-key="ArrowDown">▼</button>
                        <button class="move-key" data-key="ArrowRight">▶</button>
                    </div>
                    <div class="move-help">⌨️ PC: WASD o flechas<br>📱 Móvil: usa las flechas<br>🎥 La cámara sigue al zorrito desde atrás<br>🖐️ Acércate y pulsa INTERACTUAR</div>
                    <button class="action" id="interactBtn" onclick="interact()">✋ Interactuar</button>
                </div>
                <div class="actions">
                    <button class="action" id="mixBtn" onclick="startMixing()">🌀 Batir</button>
                    <button class="action" id="bakeBtn" onclick="startBaking()" disabled>🔥 Hornear</button>
                    <button class="action" onclick="cookNewBatch()">🧁 Otro postre</button>
                </div>
            </div>
        </div>

        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.min.js"></script>
        <script>
        const RECIPES={
            limon:{name:"Pie de limón",needs:["huevos","leche","mantequilla","limon"]},
            arandano:{name:"Tarta de arándano",needs:["harina","huevos","mantequilla","arandanos"]},
            tiramisu:{name:"Tiramisú",needs:["queso_crema","huevos","cafe","leche"]},
            queso:{name:"Pie de queso",needs:["queso_crema","huevos","mantequilla","leche"]},
            milhoja:{name:"Milhoja",needs:["harina","mantequilla","leche","queso_crema"]}
        };
        const ITEMS=[
            {id:"huevos",label:"🥚 Huevos",color:0xffe885},
            {id:"harina",label:"🌾 Harina",color:0xf7eed7},
            {id:"leche",label:"🥛 Leche",color:0xffffff},
            {id:"mantequilla",label:"🧈 Mantequilla",color:0xf5c84c},
            {id:"queso_crema",label:"🧀 Queso crema",color:0xfff6d6},
            {id:"cafe",label:"☕ Café",color:0x7a4928},
            {id:"limon",label:"🍋 Limón",color:0xe8d948},
            {id:"arandanos",label:"🫐 Arándanos",color:0x5d4e8c}
        ];
        let currentKey="limon",addedItems=[],mixPct=0,bakePct=0,readyToEat=false,bitesTaken=0,busy=false,isMixingNow=false,isBakingNow=false;
        let scene,camera,renderer,raycaster,mouse,clock=new THREE.Clock();
        let cameraMode="third",gameStarted=false,firstPersonHand;
        let lookYaw=0,lookPitch=0,dragLook=false,lastPointerX=0,lastPointerY=0;
        let cameraFollowYaw=-.5;
        let ingredientObjects=[],mixerBowl,whisk,ovenGlow,foxGroup,owlGroup,dessertGroup;
        let batterMesh,batterBits,heldItemGroup,heldItemId=null,nearbyIngredient=null;
        let keysDown={},lastMoveStatus="",dessertHeld=false,dessertGiven=false,playerSpeed=4.2;
        const game=document.getElementById("game"),canvas=document.getElementById("world");

        function mat(c,r=.8){return new THREE.MeshStandardMaterial({color:c,roughness:r})}
        function block(w,h,d,c,x,y,z,g=scene){const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat(c));m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;g.add(m);return m}
        function ball(r,c,x,y,z,g=scene){const m=new THREE.Mesh(new THREE.SphereGeometry(r,16,12),mat(c));m.position.set(x,y,z);m.castShadow=true;g.add(m);return m}
        function cyl(rt,rb,h,c,x,y,z,g=scene){const m=new THREE.Mesh(new THREE.CylinderGeometry(rt,rb,h,20),mat(c));m.position.set(x,y,z);m.castShadow=true;g.add(m);return m}

        function createKitchen(){
            block(22,.5,20,0x94704c,0,-.3,0);block(22,.3,20,0x6f5239,0,-.62,0);
            block(22,8,.35,0x294637,0,3.6,-8);block(.35,8,20,0x294637,-10.8,3.6,0);
            for(let x=-10;x<10;x+=2)for(let z=-7;z<9;z+=2)block(1.96,.035,1.96,((x+z)%4===0)?0xc6a77b:0xb9956a,x,-.025,z);
            block(3.3,2.5,.12,0x76563a,-5,4,-7.77);block(2.9,2.1,.15,0x9bc8c8,-5,4,-7.65);
            block(.12,2.1,.18,0xf1dfb8,-5,4,-7.5);block(2.9,.12,.18,0xf1dfb8,-5,4,-7.5);
            block(7,.45,3.1,0x9a6843,0,1.25,1.2);block(7,.18,3.1,0xe2bd87,0,1.55,1.2);
            for(const x of [-2.8,2.8])for(const z of [.1,2.3])block(.35,1.1,.35,0x68452f,x,.55,z);
            // Estante amplio y ordenado: dos niveles, separadores y fondo de madera.
            block(6.5,.18,1.15,0x81583b,-6.7,1.62,-4.25);
            block(6.5,.18,1.15,0x81583b,-6.7,3.28,-4.25);
            block(6.5,2.0,.16,0x6b4b34,-6.7,2.55,-4.88);
            for(const x of [-9.85,-3.55])block(.18,3.45,.95,0x68452f,x,2.48,-4.25);
            for(const x of [-8.25,-6.7,-5.15]) {
                block(.10,1.45,.95,0x9a704c,x,2.42,-4.25);
            }
            for(const x of [-8.25,-6.7,-5.15]) {
                block(.10,1.45,.95,0x9a704c,x,4.08,-4.25);
            }
            // Pequeños frentes para que cada ingrediente tenga su espacio.
            for(const x of [-9.1,-7.55,-6.0,-4.45]) {
                block(1.15,.06,.08,0xc9a96a,x,1.78,-3.68);
                block(1.15,.06,.08,0xc9a96a,x,3.44,-3.68);
            }
            for(let x=-8;x<=8;x+=2)ball(.07,0xffd58a,x,6.5,-7.55);
            block(5,.05,3,0x7b2932,4,.02,-2.8);
        }
        function createMixer(){
            block(1.8,.5,1.5,0x9d3338,-1,2.05,1);block(1.2,.35,1.2,0xc9a96a,-1,2.45,1);
            mixerBowl=new THREE.Mesh(new THREE.CylinderGeometry(.58,.4,.75,24,1,true),new THREE.MeshStandardMaterial({color:0xb8d1c8,metalness:.25,roughness:.3,side:THREE.DoubleSide}));
            mixerBowl.position.set(-1,2.95,1);scene.add(mixerBowl);cyl(.58,.58,.08,0xc9a96a,-1,2.57,1);
            block(.28,1.3,.3,0xc9a96a,-1,3.8,.55);block(1.2,.25,.35,0xc9a96a,-.5,4.35,.55);
            whisk=new THREE.Group();cyl(.035,.035,.9,0xe8d5ae,0,0,0,whisk);
            for(let i=0;i<4;i++){const w=new THREE.Mesh(new THREE.TorusGeometry(.22,.025,6,16,Math.PI),mat(0xffffff));w.rotation.x=Math.PI/2;w.rotation.z=i*Math.PI/2;w.position.y=-.25;whisk.add(w)}
            whisk.position.set(-.1,3.5,.55);scene.add(whisk);
            // La masa permanece visible dentro del tazón y cambia al añadir ingredientes.
            batterMesh=ball(.48,0xe8dfc9,-1,2.72,1);
            batterMesh.scale.set(1,.22,.82);
            batterMesh.visible=false;
            batterBits=new THREE.Group();scene.add(batterBits);
        }
        function createOven(){
            block(2.5,2.5,2,0x35463c,4,2.75,1);block(2.2,.3,1.8,0x9b744a,4,4.15,1);
            block(1.9,1.45,.12,0x14241d,4,2.7,-.04);block(1.65,1.15,.08,0x253b30,4,2.7,-.12);
            ovenGlow=new THREE.Mesh(new THREE.PlaneGeometry(1.5,1),new THREE.MeshBasicMaterial({color:0xff742d,transparent:true,opacity:0}));
            ovenGlow.position.set(4,2.7,-.065);scene.add(ovenGlow);block(1.2,.08,.65,0xc9a96a,4,2.25,-.4);
            for(let x=3.5;x<=4.5;x+=1)ball(.09,0xe6bd70,x,3.85,-.04);
        }
        function createBlockyCharacter(type,x,z){
            const g=new THREE.Group(),fox=type==="fox";
            const body=fox?0xe47b3c:0x9878b9,face=fox?0xffe9d5:0xf5eee1;
            const parts={};
            if(fox){
                block(.85,1,.55,body,0,.95,0,g);
                block(.75,.6,.62,face,0,1.35,.04,g);
                block(1.15,1,.9,body,0,2.05,0,g);
                block(.7,.48,.08,face,0,1.95,.48,g);
                for(const ex of [-.25,.25]){ball(.09,0x241b19,ex,2.15,.5,g);ball(.035,0xffffff,ex+.025,2.19,.57,g)}
                const e1=block(.32,.65,.3,body,-.36,2.82,0,g);e1.rotation.z=-.25;
                const e2=block(.32,.65,.3,body,.36,2.82,0,g);e2.rotation.z=.25;
                ball(.12,0x2a1b16,0,1.91,.55,g);
                const tail=block(.4,.9,.4,body,-.65,.8,-.3,g);tail.rotation.z=-.7;
                ball(.25,0xffe6cf,-.9,.48,-.3,g);
                parts.leftArm=block(.25,.8,.3,body,-.58,1.5,0,g);
                parts.rightArm=block(.25,.8,.3,body,.58,1.5,0,g);
                parts.leftLeg=block(.3,.45,.35,0x48352a,-.23,.08,0,g);
                parts.rightLeg=block(.3,.45,.35,0x48352a,.23,.08,0,g);
                parts.leftArm.geometry.translate(0,-.35,0);parts.rightArm.geometry.translate(0,-.35,0);
                parts.leftLeg.geometry.translate(0,.18,0);parts.rightLeg.geometry.translate(0,.18,0);
            }else{
                // Buhito sentado: cuerpo compacto, patitas extendidas y alitas descansando a los lados.
                block(1.05,.82,.78,body,0,.78,0,g);
                block(1.0,.9,.82,body,0,1.48,.02,g);
                block(.68,.42,.08,face,0,1.38,.46,g);
                // Plumas sobre la cabeza.
                const tuft1=block(.22,.38,.22,body,-.27,2.02,-.02,g);tuft1.rotation.z=-.35;
                const tuft2=block(.22,.38,.22,body,.27,2.02,-.02,g);tuft2.rotation.z=.35;
                // Ojos grandes y pico.
                for(const ex of [-.23,.23]){
                    ball(.19,0xfff5df,ex,1.62,.43,g);
                    ball(.085,0x211b25,ex,1.62,.59,g);
                    ball(.03,0xffffff,ex-.025,1.67,.66,g);
                }
                block(.14,.18,.12,0xf4a236,0,1.39,.59,g);
                // Patitas visibles hacia delante, para que se note que está sentado.
                const footL=block(.34,.16,.48,0xe6a13a,-.25,.16,.48,g);footL.rotation.x=-.08;
                const footR=block(.34,.16,.48,0xe6a13a,.25,.16,.48,g);footR.rotation.x=-.08;
                // Alas descansando a los costados.
                parts.leftArm=block(.28,.72,.42,0x8061a4,-.57,.88,.12,g);
                parts.rightArm=block(.28,.72,.42,0x8061a4,.57,.88,.12,g);
                parts.leftArm.rotation.z=-.18;parts.rightArm.rotation.z=.18;
                parts.leftLeg=footL;parts.rightLeg=footR;
            }
            g.userData.parts=parts;
            g.position.set(x,0,z);scene.add(g);return g;
        }
        function createCharacters(){
            foxGroup=createBlockyCharacter("fox",5.8,4.2);
            owlGroup=createBlockyCharacter("owl",-5.8,4.2);
            owlGroup.scale.set(1.28,1.28,1.28);
            foxGroup.rotation.y=-.5;owlGroup.rotation.y=.5;
            // El ingrediente elegido se coloca en la mano derecha del zorrito.
            heldItemGroup=new THREE.Group();
            heldItemGroup.position.set(0,-.72,.2);
            heldItemGroup.visible=false;
            foxGroup.userData.parts.rightArm.add(heldItemGroup);
            firstPersonHand=new THREE.Group();
            firstPersonHand.position.set(.48,-.42,-.82);
            firstPersonHand.scale.set(.82,.82,.82);
            camera.add(firstPersonHand);
            scene.add(camera);
        }
        function showHeldIngredient(id){
            heldItemGroup.clear();
            const it=ITEMS.find(x=>x.id===id);
            if(!it)return;
            if(id==="huevos"){
                const egg=ball(.16,0xfff3d8,0,0,0,heldItemGroup);egg.scale.set(.8,1.25,.8);
            }else if(id==="harina"||id==="cafe"){
                block(.27,.34,.22,id==="harina"?0xf7eed7:0x75472b,0,0,0,heldItemGroup);
                block(.29,.07,.24,0xc9a96a,0,.18,0,heldItemGroup);
            }else if(id==="leche"){
                block(.22,.34,.2,0xffffff,0,0,0,heldItemGroup);
                block(.12,.07,.12,0x6c9ab4,0,.2,0,heldItemGroup);
            }else if(id==="limon"){
                const lemon=ball(.17,0xe8d948,0,0,0,heldItemGroup);lemon.scale.set(1.3,.75,.75);
            }else if(id==="arandanos"){
                for(let i=0;i<4;i++)ball(.075,0x5d4e8c,(i%2)*.12-.06,Math.floor(i/2)*.1,0,heldItemGroup);
            }else{
                block(.28,.16,.22,it.color,0,0,0,heldItemGroup);
            }
            heldItemGroup.visible=true;
            if(cameraMode==="first"&&firstPersonHand){
                if(heldItemGroup.parent)heldItemGroup.parent.remove(heldItemGroup);
                firstPersonHand.add(heldItemGroup);
                heldItemGroup.position.set(0,0,0);
            }
        }
        function updateBatter(){
            if(!batterMesh)return;
            batterMesh.visible=addedItems.length>0;
            if(!addedItems.length){batterBits.clear();return;}
            const colors=addedItems.map(id=>ITEMS.find(x=>x.id===id)?.color||0xe8dfc9);
            const color=mixPct>=100?0xf0d99b:(mixPct>=50?0xe8d8ad:colors[colors.length-1]);
            batterMesh.material.color.setHex(color);
            batterMesh.scale.set(.35+Math.min(addedItems.length,5)*.035,.13+mixPct/500,.3+Math.min(addedItems.length,5)*.035);
            batterBits.clear();
            if(mixPct<100){
                addedItems.slice(-6).forEach((id,i)=>{
                    const it=ITEMS.find(x=>x.id===id);
                    const bit=ball(.055,it?it.color:0xc9a96a,-1+(i%3-.9)*.18,2.83+Math.floor(i/3)*.06,1+(i%2-.5)*.22,batterBits);
                });
            }
        }
        function createIngredientObjects(){
            // Repisa baja frontal para que los cuatro ingredientes del segundo grupo no queden flotando.
            block(6.5,.18,1.15,0x9a6843,-6.7,1.48,-2.35);
            for(const x of [-9.5,-3.9])for(const z of [-2.7,-2.0])block(.22,1.35,.22,0x68452f,x,.72,z);
            // Cuatro ingredientes en el estante bajo y cuatro al frente, sobre una superficie baja.
            // Ningún ingrediente queda en el nivel superior: todos son alcanzables desde el suelo.
            const pos=[
                [-9.1,2.08,-4.18],[-7.55,2.08,-4.18],[-6.0,2.08,-4.18],[-4.45,2.08,-4.18],
                [-9.1,1.95,-2.35],[-7.55,1.95,-2.35],[-6.0,1.95,-2.35],[-4.45,1.95,-2.35]
            ];
            ITEMS.forEach((it,i)=>{const g=new THREE.Group();
                if(it.id==="huevos"){ball(.27,it.color,0,0,0,g);ball(.19,0xffffff,0,.02,.08,g)}
                else if(it.id==="harina"){cyl(.3,.25,.55,it.color,0,0,0,g);block(.5,.08,.5,0xd9c8a6,0,.3,0,g)}
                else if(it.id==="leche"){block(.42,.65,.38,it.color,0,0,0,g);block(.2,.12,.2,0x6c9ab4,0,.38,0,g)}
                else if(it.id==="mantequilla"||it.id==="queso_crema")block(.55,.3,.4,it.color,0,0,0,g);
                else if(it.id==="cafe"){cyl(.25,.3,.55,0x75472b,0,0,0,g);cyl(.26,.26,.08,0xd9c6a0,0,.3,0,g)}
                else if(it.id==="limon"){const m=ball(.3,it.color,0,0,0,g);m.scale.set(1.35,.75,.75)}
                else for(let j=0;j<5;j++)ball(.14,it.color,(j%2)*.2-.1,Math.floor(j/2)*.1,0,g);
                const [x,y,z]=pos[i];g.position.set(x,y,z);g.userData={kind:"ingredient",id:it.id};scene.add(g);ingredientObjects.push(g);cyl(.4,.4,.08,0xc9a96a,x,.78,z);
            });
        }
        function createDessert(){dessertGroup=new THREE.Group();dessertGroup.position.set(4,1.15,1);dessertGroup.visible=false;scene.add(dessertGroup);updateDessert()}
        function updateDessert(){
            dessertGroup.clear();cyl(.85,.85,.12,0xf1e8d5,0,0,0,dessertGroup);
            if(!readyToEat){cyl(.45,.45,.05,0xc9a96a,0,.1,0,dessertGroup);return}
            const colors={limon:0xf1d75d,arandano:0x66518f,tiramisu:0x8b5737,queso:0xffe8b7,milhoja:0xe6bd79},c=colors[currentKey];
            if(currentKey==="milhoja"){for(let i=0;i<3;i++)block(.9,.18,.7,i===1?0xfff3d8:c,0,.2+i*.22,0,dessertGroup)}
            else if(currentKey==="tiramisu"){block(.95,.55,.7,0xeed9b8,0,.35,0,dessertGroup);block(.95,.16,.7,0x75452d,0,.55,0,dessertGroup);block(.95,.08,.7,0xead8b7,0,.67,0,dessertGroup)}
            else{cyl(.55,.62,.45,c,0,.35,0,dessertGroup);cyl(.57,.57,.1,0xd49b55,0,.62,0,dessertGroup)}
            if(bitesTaken>0)ball(.2,0x142a21,.4,.7,.25,dessertGroup);if(bitesTaken>1)ball(.17,0x142a21,-.3,.65,.3,dessertGroup);if(bitesTaken>2)ball(.18,0x142a21,.05,.72,-.35,dessertGroup);if(bitesTaken>3)ball(.2,0x142a21,-.4,.55,-.2,dessertGroup);
        }
        function init3D(){
            if(!window.THREE){setStatus("No se pudo cargar el motor 3D. Revisa tu conexión.");return}
            scene=new THREE.Scene();scene.background=new THREE.Color(0xb9d2bd);
            camera=new THREE.PerspectiveCamera(78,1,.1,100);camera.position.set(13,11,16);camera.lookAt(0,1.4,0);
            renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:false});renderer.setPixelRatio(Math.min(window.devicePixelRatio,1.75));renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.18;renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
            scene.add(new THREE.HemisphereLight(0xfff7e8,0x526b55,2.6));const sun=new THREE.DirectionalLight(0xfff1d7,3.1);sun.position.set(-5,12,8);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);scene.add(sun);
            createKitchen();createMixer();createOven();createCharacters();createIngredientObjects();createDessert();
            window.addEventListener("keydown",e=>{if(["ArrowUp","ArrowDown","ArrowLeft","ArrowRight"," "].includes(e.key))e.preventDefault();keysDown[e.key.toLowerCase()]=true;if(e.key==="e"||e.key==="E")interact()});
            window.addEventListener("keyup",e=>{keysDown[e.key.toLowerCase()]=false});
            document.querySelectorAll(".move-key[data-key]").forEach(b=>{
                const k=b.dataset.key.toLowerCase();
                const down=e=>{e.preventDefault();keysDown[k]=true};
                const up=e=>{e.preventDefault();keysDown[k]=false};
                b.addEventListener("pointerdown",down);b.addEventListener("pointerup",up);
                b.addEventListener("pointerleave",up);b.addEventListener("pointercancel",up);
            });
            window.addEventListener("blur",()=>{keysDown={};dragLook=false});
            window.addEventListener("resize",resize3D);resize3D();animate();
        }
        function resize3D(){if(!renderer)return;const w=game.clientWidth,h=game.clientHeight;camera.aspect=w/h;camera.updateProjectionMatrix();renderer.setSize(w,h,false)}
        function distanceXZ(a,x,z){return Math.hypot(a.position.x-x,a.position.z-z)}
        function angleDifference(from,to){
            return Math.atan2(Math.sin(to-from),Math.cos(to-from));
        }
        function updateCamera(delta){
            if(!camera||!foxGroup)return;
            // La cámara tiene su propia orientación: no copia de golpe los giros
            // del zorrito. Tanto el giro como la posición se suavizan por tiempo.
            const positionSmooth=1-Math.exp(-3.0*delta);
            const rotationSmooth=1-Math.exp(-2.35*delta);
            cameraFollowYaw += angleDifference(cameraFollowYaw,foxGroup.rotation.y)*rotationSmooth;
            const forward=new THREE.Vector3(Math.sin(cameraFollowYaw),0,Math.cos(cameraFollowYaw));
            const target=foxGroup.position.clone().add(new THREE.Vector3(0,1.45,0));
            const desired=foxGroup.position.clone()
                .add(forward.clone().multiplyScalar(-6.6))
                .add(new THREE.Vector3(0,3.7,0));
            camera.position.lerp(desired,positionSmooth);
            const lookTarget=target.clone().add(forward.multiplyScalar(1.8));
            camera.lookAt(lookTarget);
            foxGroup.visible=true;
            if(heldItemGroup&&heldItemGroup.parent===firstPersonHand){
                firstPersonHand.remove(heldItemGroup);
                foxGroup.userData.parts.rightArm.add(heldItemGroup);
                heldItemGroup.position.set(0,-.72,.2);
            }
        }
        function startOrToggleCamera(){
            if(!gameStarted){
                gameStarted=true;
                cameraMode="third";
                const btn=document.getElementById("cameraBtn");
                btn.textContent="✓ Cámara siguiendo";
                setStatus("¡A cocinar! La cámara seguirá al zorrito desde atrás.");
            }
        }
        function updatePlayer(delta,t){
            if(!foxGroup||busy)return;
            let dx=0,dz=0;
            if(keysDown["arrowleft"]||keysDown["a"])dx-=1;
            if(keysDown["arrowright"]||keysDown["d"])dx+=1;
            if(keysDown["arrowup"]||keysDown["w"])dz-=1;
            if(keysDown["arrowdown"]||keysDown["s"])dz+=1;
            const moving=dx!==0||dz!==0;
            if(moving){
                const len=Math.hypot(dx,dz);dx/=len;dz/=len;
                foxGroup.position.x=Math.max(-9,Math.min(9,foxGroup.position.x+dx*playerSpeed*delta));
                foxGroup.position.z=Math.max(-6.5,Math.min(7,foxGroup.position.z+dz*playerSpeed*delta));
                const desiredYaw=Math.atan2(dx,dz);
                const turnSmooth=1-Math.exp(-10.5*delta);
                foxGroup.rotation.y += angleDifference(foxGroup.rotation.y,desiredYaw)*turnSmooth;
                const p=foxGroup.userData.parts,step=Math.sin(t*13);
                p.leftLeg.rotation.x=step*.75;p.rightLeg.rotation.x=-step*.75;
                p.leftArm.rotation.x=-step*.45;p.rightArm.rotation.x=heldItemId?-1.0:step*.45;
            }else{
                const p=foxGroup.userData.parts;
                p.leftLeg.rotation.x=0;p.rightLeg.rotation.x=0;
                p.leftArm.rotation.x=0;p.rightArm.rotation.x=heldItemId?-.9:0;
            }
            updateNearbyPrompt();
        }
        function updateNearbyPrompt(){
            if(!foxGroup)return;
            nearbyIngredient=null;
            if(!heldItemId&&!readyToEat){
                let best=1.45;
                ingredientObjects.forEach(obj=>{
                    if(!obj.visible)return;
                    const d=distanceXZ(foxGroup,obj.position.x,obj.position.z);
                    if(d<best){best=d;nearbyIngredient=obj}
                });
            }
            const nearMixer=distanceXZ(foxGroup,-1,1)<1.9;
            const nearOven=distanceXZ(foxGroup,4,1)<1.9;
            const nearOwl=distanceXZ(foxGroup,owlGroup.position.x,owlGroup.position.z)<1.8;
            let msg="Muévete por la cocina y busca los ingredientes.";
            if(heldItemId&&nearMixer)msg="¡Estás junto a la batidora! Pulsa E o INTERACTUAR para agregar "+ITEMS.find(x=>x.id===heldItemId).label+".";
            else if(heldItemId)msg="Llevas "+ITEMS.find(x=>x.id===heldItemId).label+". Camina hasta la batidora.";
            else if(nearbyIngredient)msg="¡Encontraste "+ITEMS.find(x=>x.id===nearbyIngredient.userData.id).label+"! Pulsa E o INTERACTUAR para recogerlo.";
            else if(readyToEat&&dessertHeld&&nearOwl)msg="¡El buhito está aquí! Entrégale el postre con E o INTERACTUAR.";
            else if(readyToEat&&!dessertHeld&&nearOven)msg="El postre está listo. Pulsa E o INTERACTUAR para recogerlo.";
            else if(nearOwl&&dessertHeld)msg="Acércate al buhito y entrégale el postre.";
            else if(nearOven&&mixPct>=100&&!readyToEat)msg="La mezcla está lista. Pulsa HORNEAR.";
            document.getElementById("hint").textContent=msg;
        }
        function animate(){
            requestAnimationFrame(animate);
            const delta=Math.min(clock.getDelta(),.05),t=clock.elapsedTime;
            updatePlayer(delta,t);
            updateCamera(delta);
            if(whisk){if(isMixingNow)whisk.rotation.y+=.3;else whisk.rotation.y=Math.sin(t)*.08}
            if(mixerBowl)mixerBowl.position.y=2.95+(isMixingNow?Math.sin(t*18)*.035:0);
            if(batterMesh&&isMixingNow){batterMesh.rotation.y+=.13;batterMesh.scale.y=.15+Math.sin(t*18)*.025;}
            if(ovenGlow)ovenGlow.material.opacity=isBakingNow ? 0.45+Math.sin(t*8)*0.2 : 0;
            if(owlGroup){
                const p=owlGroup.userData.parts,phase=t*1.8;
                // El buhito permanece sentado; solo mueve suavemente sus alitas.
                owlGroup.position.y=0;
                p.leftArm.rotation.x=Math.sin(phase)*.035;
                if(!dessertGiven)p.rightArm.rotation.x=Math.sin(phase)*.035;
            }
            if(dessertGroup&&readyToEat&&!dessertHeld&&!dessertGiven)dessertGroup.rotation.y=Math.sin(t)*.04;
            renderer.render(scene,camera);
        }
        function renderRecipes(){const menu=document.getElementById("recipeMenu");menu.innerHTML="";Object.entries(RECIPES).forEach(([key,rec])=>{const b=document.createElement("button");b.className="recipe"+(key===currentKey?" active":"");b.textContent=rec.name;b.onclick=()=>{if(busy)return;currentKey=key;resetStation();renderRecipes();document.getElementById("recipeName").textContent="🥧 "+rec.name};menu.appendChild(b)})}
        function renderIngredients(){}
        function setStatus(s){document.getElementById("status").textContent=s;document.getElementById("hint").textContent=s}
        function addItem(id){
            // Los ingredientes ya no se agregan desde una lista: se recogen caminando hasta ellos.
            if(busy||readyToEat||heldItemId)return;
            const obj=ingredientObjects.find(o=>o.userData.id===id&&o.visible);
            if(!obj)return;
            heldItemId=id;
            showHeldIngredient(id);
            obj.visible=false;
            setStatus("Recogiste "+ITEMS.find(x=>x.id===id).label+". Llévalo hasta la batidora.");
            updateNearbyPrompt();
        }
        function interact(){
            if(busy)return;
            if(readyToEat&&dessertHeld&&!dessertGiven&&distanceXZ(foxGroup,owlGroup.position.x,owlGroup.position.z)<2.0){
                giveDessertToOwl();return;
            }
            if(readyToEat&&!dessertHeld&&!dessertGiven&&distanceXZ(foxGroup,4,1)<2.0){
                pickUpDessert();return;
            }
            if(heldItemId){
                if(distanceXZ(foxGroup,-1,1)<2.0){
                    const id=heldItemId;
                    addedItems.push(id);
                    mixPct=Math.max(0,mixPct-15);
                    heldItemId=null;heldItemGroup.visible=false;
                    updateBatter();renderProgress();
                    setStatus("¡Ingrediente añadido! La masa se ve dentro del tazón.");
                }else setStatus("Lleva el ingrediente hasta la batidora para agregarlo.");
                updateNearbyPrompt();return;
            }
            if(nearbyIngredient){
                addItem(nearbyIngredient.userData.id);
                return;
            }
            setStatus("Acércate a un ingrediente, a la batidora o al postre para interactuar.");
        }
        function pickUpDessert(){
            if(!dessertGroup||!readyToEat||dessertHeld)return;
            dessertHeld=true;dessertGroup.visible=true;
            scene.remove(dessertGroup);
            foxGroup.userData.parts.rightArm.add(dessertGroup);
            dessertGroup.position.set(0,-.85,.28);
            dessertGroup.scale.set(.48,.48,.48);
            foxGroup.userData.parts.rightArm.rotation.x=-1.0;
            setStatus("¡Postre en mano! Ahora llévaselo al buhito.");
            updateNearbyPrompt();
        }
        function giveDessertToOwl(){
            if(!dessertHeld||dessertGiven)return;
            dessertHeld=false;dessertGiven=true;
            foxGroup.userData.parts.rightArm.remove(dessertGroup);
            scene.add(dessertGroup);
            owlGroup.userData.parts.rightArm.add(dessertGroup);
            dessertGroup.position.set(0,-.85,.28);
            dessertGroup.scale.set(.42,.42,.42);
            owlGroup.userData.parts.rightArm.rotation.x=-1.35;
            foxGroup.userData.parts.rightArm.rotation.x=0;
            setStatus("¡Le regalaste el postre al buhito! Lo agarra con sus alitas...");
            showInteraction("🎁 ¡Un postre hecho por ti para el buhito! 🦉");
            setTimeout(()=>{
                if(dessertGroup){owlGroup.userData.parts.rightArm.remove(dessertGroup);dessertGroup.visible=false;}
                owlGroup.userData.parts.rightArm.rotation.x=0;
                bitesTaken=4;
                setStatus("¡El buhito recibió su regalo y se lo comió feliz! 💛");
                document.getElementById("hint").textContent="¡Misión cumplida! Preparaste un postre y se lo regalaste al buhito.";
            },2200);
        }
        function renderProgress(){document.getElementById("mixBar").style.width=mixPct+"%";document.getElementById("bakeBar").style.width=bakePct+"%";document.getElementById("bakeBtn").disabled=!(mixPct>=100&&!readyToEat&&!busy)}
        function startMixing(){
            if(busy||readyToEat)return;
            if(addedItems.length===0){setStatus("Primero recoge algunos ingredientes.");return}
            busy=true;isMixingNow=true;document.getElementById("mixBtn").disabled=true;document.getElementById("bakeBtn").disabled=true;setStatus("¡La batidora está trabajando!");
            const iv=setInterval(()=>{mixPct=Math.min(100,mixPct+25);renderProgress();if(mixPct>=100){clearInterval(iv);busy=false;isMixingNow=false;document.getElementById("mixBtn").disabled=false;renderProgress();setStatus("¡Mezcla lista! Ahora puedes hornear.")}},350);
        }
        function startBaking(){
            if(busy||mixPct<100||readyToEat)return;busy=true;isBakingNow=true;bakePct=0;document.getElementById("bakeBtn").disabled=true;renderProgress();setStatus("¡Al horno! Esperemos un poquito...");
            const iv=setInterval(()=>{bakePct=Math.min(100,bakePct+20);renderProgress();if(bakePct>=100){clearInterval(iv);isBakingNow=false;busy=false;readyToEat=true;bitesTaken=0;updateDessert();dessertGroup.position.set(4,1.15,1);dessertGroup.scale.set(1,1,1);dessertGroup.visible=true;renderProgress();setStatus("¡Postre listo! Ve al horno, recógelo y llévaselo al buhito.");showInteraction("¡"+RECIPES[currentKey].name+" está listo! Ve a recogerlo. 🧁")}},500);
        }
        function resetStation(){
            addedItems=[];mixPct=0;bakePct=0;readyToEat=false;bitesTaken=0;busy=false;isMixingNow=false;isBakingNow=false;
            heldItemId=null;dessertHeld=false;dessertGiven=false;nearbyIngredient=null;
            if(heldItemGroup){
                heldItemGroup.clear();heldItemGroup.visible=false;
                if(heldItemGroup.parent)heldItemGroup.parent.remove(heldItemGroup);
                if(foxGroup)foxGroup.userData.parts.rightArm.add(heldItemGroup);
                heldItemGroup.position.set(0,-.72,.2);
            }
            if(batterMesh){batterMesh.visible=false;batterMesh.rotation.y=0;}
            if(batterBits)batterBits.clear();
            if(foxGroup){foxGroup.position.set(5.8,0,4.2);foxGroup.rotation.y=-.5;cameraFollowYaw=-.5;foxGroup.userData.parts.rightArm.rotation.x=0;foxGroup.visible=true;}
            cameraMode="third";dragLook=false;lookYaw=0;lookPitch=0;
            const cameraBtn=document.getElementById("cameraBtn");
            if(cameraBtn)cameraBtn.textContent=gameStarted?"✓ Cámara siguiendo":"▶ Empezar";
            if(owlGroup){owlGroup.position.set(-5.8,0,4.2);owlGroup.userData.parts.rightArm.rotation.x=0;}
            if(dessertGroup){
                if(dessertGroup.parent)dessertGroup.parent.remove(dessertGroup);
                scene.add(dessertGroup);dessertGroup.position.set(4,1.15,1);dessertGroup.scale.set(1,1,1);dessertGroup.visible=false;
            }
            ingredientObjects.forEach(o=>o.visible=true);
            document.getElementById("mixBtn").disabled=false;
            document.getElementById("bakeBtn").disabled=true;
            renderProgress();if(dessertGroup)updateDessert();setStatus("Controla al zorrito y recoge los ingredientes caminando hasta ellos.");
            updateNearbyPrompt();
        }
        function cookNewBatch(){if(busy)return;closeInteraction();resetStation()}
        function showInteraction(msg){document.getElementById("interactionText").textContent=msg;document.getElementById("interaction").style.display="block"}
        function closeInteraction(){document.getElementById("interaction").style.display="none"}
        renderRecipes();init3D();resetStation();
        </script>
        </body>
        </html>
        """

        st.components.v1.html(html_dia12, height=940, scrolling=False)

# =========================
    # DÍA 13 - REFUGIO ACOGEDOR Y AVIONCITOS DE ÁNIMO
    # =========================
    elif dia == 13:

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:2px;">
            DÍA 13: UN RINCÓN PARA DESCANSAR
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Hoy no hay retos ni prisas. Acomoda tu refugio como más te guste y abre tantos avioncitos de ánimo como quieras.
        </p>
        """, unsafe_allow_html=True)

        html_dia13 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: transparent;
                color: #F1E8D5;
                font-family: Georgia, serif;
                text-align: center;
                user-select: none;
                -webkit-user-select: none;
            }

            .wrap {
                max-width: 680px;
                margin: auto;
                padding: 6px;
            }

            .controls-bar {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 8px;
                margin-bottom: 10px;
            }

            .ctrl-btn {
                background: #20392D;
                color: #F1E8D5;
                border: 1.5px solid #C9A96A;
                border-radius: 10px;
                padding: 8px 12px;
                font-family: Georgia, serif;
                font-size: 13px;
                cursor: pointer;
                transition: background 0.2s ease, transform 0.1s ease;
            }

            .ctrl-btn:hover {
                background: #2E5241;
                transform: translateY(-1px);
            }

            .ctrl-btn:active {
                transform: scale(0.97);
            }

            .scene-shell {
                position: relative;
                border: 2.5px solid #C9A96A;
                border-radius: 16px;
                overflow: hidden;
                box-shadow: 0 10px 26px rgba(0, 0, 0, 0.38);
                background: #142A21;
            }

            canvas {
                display: block;
                width: 100%;
                height: auto;
                cursor: pointer;
                touch-action: manipulation;
            }

            .note-overlay {
                position: absolute;
                inset: 0;
                display: none;
                align-items: center;
                justify-content: center;
                padding: 16px;
                background: rgba(12, 24, 19, 0.55);
                backdrop-filter: blur(2px);
                z-index: 10;
            }

            .note-overlay.show {
                display: flex;
                animation: fadeIn 0.25s ease;
            }

            @keyframes fadeIn {
                from { opacity: 0; }
                to { opacity: 1; }
            }

            .paper-card {
                width: 100%;
                max-width: 440px;
                background: linear-gradient(155deg, #FFFDF7, #F5E8CE);
                color: #20392D;
                border: 2px solid #C9A96A;
                border-radius: 16px;
                padding: 22px 20px 18px;
                box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
                position: relative;
                animation: unfoldNote 0.35s cubic-bezier(0.22, 1, 0.36, 1);
            }

            @keyframes unfoldNote {
                0% { transform: scale(0.75) rotate(-3deg); opacity: 0; }
                100% { transform: scale(1) rotate(0deg); opacity: 1; }
            }

            .paper-tag {
                display: inline-block;
                background: #20392D;
                color: #E8D5AE;
                border: 1px solid #C9A96A;
                border-radius: 999px;
                padding: 3px 12px;
                font-size: 11.5px;
                letter-spacing: 1px;
                margin-bottom: 12px;
            }

            .paper-text {
                color: #1F352A;
                font-size: 17px;
                line-height: 1.65;
                margin: 0 0 14px;
            }

            .paper-sign {
                color: #762D3D;
                font-size: 14px;
                font-style: italic;
                margin-bottom: 16px;
            }

            .card-actions {
                display: flex;
                justify-content: center;
                gap: 8px;
                flex-wrap: wrap;
            }

            .btn-main {
                background: #641E28;
                color: #F5E8D3;
                border: 1.5px solid #C9A96A;
                border-radius: 11px;
                padding: 10px 16px;
                font-family: Georgia, serif;
                font-size: 14px;
                font-weight: bold;
                cursor: pointer;
                transition: background 0.2s ease, transform 0.1s ease;
            }

            .btn-main:hover {
                background: #842D38;
                transform: translateY(-1px);
            }

            .btn-soft {
                background: #20392D;
                color: #F1E8D5;
                border: 1.5px solid #806039;
                border-radius: 11px;
                padding: 10px 14px;
                font-family: Georgia, serif;
                font-size: 13.5px;
                cursor: pointer;
            }

            .bottom-bar {
                margin-top: 12px;
                display: flex;
                flex-direction: column;
                align-items: center;
                gap: 6px;
            }

            .hint-line {
                font-size: 13px;
                color: #E8D5AE;
                min-height: 20px;
            }
        </style>
        </head>
        <body>
        <div class="wrap">
            <div class="controls-bar">
                <button class="ctrl-btn" type="button" id="btnWeather" onclick="toggleWeather()">
                    🌙 Ventana: Noche estrellada
                </button>
                <button class="ctrl-btn" type="button" id="btnLamp" onclick="toggleLamp()">
                    💡 Lamparita: Encendida
                </button>
                <button class="ctrl-btn" type="button" id="btnDrink" onclick="cycleDrink()">
                    🍵 Taza: Té con miel
                </button>
            </div>

            <div class="scene-shell">
                <canvas id="refugioCanvas" width="660" height="430"></canvas>

                <div class="note-overlay" id="noteOverlay">
                    <div class="paper-card">
                        <div class="paper-tag" id="noteTag">✦ ÁNIMO · NOTA #1</div>
                        <p class="paper-text" id="noteBody"></p>
                        <div class="paper-sign" id="noteSign"></div>
                        <div class="card-actions">
                            <button class="btn-main" type="button" onclick="launchAnotherFromCard()">
                                ✈️ Otro avioncito
                            </button>
                            <button class="btn-soft" type="button" onclick="closeNote()">
                                Guardar y volver al cuarto
                            </button>
                        </div>
                    </div>
                </div>
            </div>

            <div class="bottom-bar">
                <button class="btn-main" type="button" onclick="triggerPlane()">
                    ✈️ Lanzar avioncito de ánimo
                </button>
                <div class="hint-line" id="statusLine">
                    Toca el frasco de cristal o el botón para que vuele un avioncito hasta ti.
                </div>
            </div>
        </div>

        <script>
        const canvas = document.getElementById("refugioCanvas");
        const ctx = canvas.getContext("2d");

        const NOTAS_BASE = [
            { cat: "APAPACHO", text: "Hoy tu único trabajo es descansar, tapate bien y deja que tu cuerpo recupere fuerzas." },
            { cat: "CUIDADO", text: "Recordatorio: toma agua o algo calientito. Aquí te estoy cuidando a la distancia." },
            { cat: "ÁNIMO", text: "Ve a tu ritmo, puedes con todo mi amor." },
            { cat: "SONRISA", text: "Diagnóstico oficial de hoy: exceso de ser increíble combinado con un poquito de malestar pasajero." },
            { cat: "VALE ESPECIAL", text: "Vale oficial por tu postre o antojo favorito en cuanto te sientas al 100%." },
            { cat: "COMPAÑÍA", text: "Aunque hoy toque estar quietecito, piensa que estoy ahí a tu lado abrazandote y cuidandote." },
            { cat: "ÁNIMO", text: "Hasta los días nublados pasan rápido. Descansa los ojitos un rato cuando lo necesites." },
            { cat: "SONRISA", text: "Recuerda que eres la mejor parte de mi vida y que te amo muchísimo." },
            { cat: "VALE ESPECIAL", text: "Vale por una tarde súper tranquila, con películas, juegos y amor." },
            { cat: "CARIÑO", text: "Eres mi persona favorita incluso cuando estás todo mocoso. Recupérate pronto, mi amor." },
            { cat: "CUIDADO", text: "Acomoda la almohada, baja el ritmo y date permiso absoluto de relajarte." },
            { cat: "ÁNIMO", text: "Un paso suave a la vez ya es avanzar. Mañana te vas a sentir mejor que hoy." },
            { cat: "VALE ESPECIAL", text: "Vale por un café o chocolate caliente juntos para celebrar cuando ya estés completamente sano." },
            { cat: "COMPAÑÍA", text: "Sana sana colita de rana, si no sanas hoy, sanarás mañana." }
        ];

        const CIERRES = [
            "— Con todo mi amor ♥",
            "— Un abrazo suavecito para ti",
            "— Tu buhito acompañándote 🦉",
            "— Sin prisas, a tu ritmo ✨",
            "— Pensando en ti todo el día 💛"
        ];

        const BEBIDAS = [
            { nombre: "Té con miel", colorLiquido: "#D99B38" },
            { nombre: "Chocolate caliente", colorLiquido: "#6B3E26" },
            { nombre: "Caldito calientito", colorLiquido: "#E0B85C" }
        ];

        let deck = [];
        let openedCount = 0;

        function refillDeck() {
            deck = NOTAS_BASE.map((_, i) => i);
            for (let i = deck.length - 1; i > 0; i--) {
                const j = Math.floor(Math.random() * (i + 1));
                [deck[i], deck[j]] = [deck[j], deck[i]];
            }
        }

        function nextNote() {
            if (deck.length === 0) {
                refillDeck();
            }
            const idx = deck.pop();
            openedCount++;
            const item = NOTAS_BASE[idx];
            const sign = CIERRES[Math.floor(Math.random() * CIERRES.length)];
            return {
                tag: `✦ ${item.cat} · AVIONCITO #${openedCount}`,
                text: item.text,
                sign: sign
            };
        }

        refillDeck();

        let isStarryNight = true;
        let lampOn = true;
        let drinkIndex = 0;
        let heartPulse = 0;

        // Partículas de ambiente (estrellas / lluvia / luciérnagas del frasco)
        const rainDrops = Array.from({ length: 28 }, () => ({
            x: 56 + Math.random() * 210,
            y: 66 + Math.random() * 185,
            speed: 2.4 + Math.random() * 1.8,
            len: 9 + Math.random() * 7
        }));

        const jarFireflies = Array.from({ length: 9 }, (_, i) => ({
            phase: i * 0.8,
            rx: 12 + (i % 3) * 5,
            ry: 14 + (i % 4) * 5
        }));

        // Estado de vuelo del avioncito
        let plane = {
            active: false,
            t: 0,
            x: 525,
            y: 255,
            angle: -0.6,
            trail: [],
            pendingNote: null
        };

        const JAR_HITBOX = { x: 492, y: 215, w: 66, h: 72 };

        function toggleWeather() {
            isStarryNight = !isStarryNight;
            document.getElementById("btnWeather").textContent = isStarryNight
                ? "🌙 Ventana: Noche estrellada"
                : "🌧️ Ventana: Lluvia suave";
        }

        function toggleLamp() {
            lampOn = !lampOn;
            document.getElementById("btnLamp").textContent = lampOn
                ? "💡 Lamparita: Encendida"
                : "🕯️ Lamparita: Tenue";
        }

        function cycleDrink() {
            drinkIndex = (drinkIndex + 1) % BEBIDAS.length;
            document.getElementById("btnDrink").textContent =
                `🍵 Taza: ${BEBIDAS[drinkIndex].nombre}`;
        }

        function triggerPlane() {
            if (plane.active) return;
            closeNote();
            plane.active = true;
            plane.t = 0;
            plane.trail = [];
            plane.pendingNote = nextNote();
            document.getElementById("statusLine").textContent = "✈️ Un avioncito de ánimo va en camino...";
        }

        function launchAnotherFromCard() {
            triggerPlane();
        }

        function closeNote() {
            document.getElementById("noteOverlay").classList.remove("show");
        }

        function openNoteCard(note) {
            document.getElementById("noteTag").textContent = note.tag;
            document.getElementById("noteBody").textContent = note.text;
            document.getElementById("noteSign").textContent = note.sign;
            document.getElementById("noteOverlay").classList.add("show");
            document.getElementById("statusLine").textContent =
                `Has abierto ${openedCount} ${openedCount === 1 ? "nota" : "notas"}. Puedes lanzar todas las que quieras.`;
        }

        canvas.addEventListener("pointerdown", (e) => {
            const rect = canvas.getBoundingClientRect();
            const x = (e.clientX - rect.left) * (canvas.width / rect.width);
            const y = (e.clientY - rect.top) * (canvas.height / rect.height);

            // Clic en el frasco
            if (
                x >= JAR_HITBOX.x - 10 && x <= JAR_HITBOX.x + JAR_HITBOX.w + 10 &&
                y >= JAR_HITBOX.y - 10 && y <= JAR_HITBOX.y + JAR_HITBOX.h + 10
            ) {
                triggerPlane();
                return;
            }

            // Clic sobre los personajes (zorrito y buhito) manda un corazoncito
            if (x >= 110 && x <= 325 && y >= 255 && y <= 385) {
                heartPulse = 1.0;
                document.getElementById("statusLine").textContent =
                    "🦊🦉 El zorrito y el buhito te mandan un abrazo calientito.";
            }
        });

        function drawRoom(now) {
            // Pared cálida del refugio
            ctx.fillStyle = lampOn ? "#1B3328" : "#12241C";
            ctx.fillRect(0, 0, canvas.width, 335);

            // Piso de madera cálida
            ctx.fillStyle = "#3B261C";
            ctx.fillRect(0, 335, canvas.width, 95);
            ctx.fillStyle = "#563829";
            ctx.fillRect(0, 335, canvas.width, 5);

            // Alfombra suave en el centro-izquierda
            ctx.fillStyle = "#641E28";
            ctx.beginPath();
            ctx.ellipse(225, 382, 145, 26, 0, 0, Math.PI * 2);
            ctx.fill();
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.stroke();

            // Guirnalda superior de lucecitas cálidas
            ctx.strokeStyle = "#5C472C";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.moveTo(0, 22);
            ctx.quadraticCurveTo(330, 52, 660, 20);
            ctx.stroke();

            for (let i = 0; i < 11; i++) {
                const bx = 35 + i * 59;
                const t = bx / 660;
                const by = (1 - t) * (1 - t) * 22 + 2 * (1 - t) * t * 52 + t * t * 20;
                const glow = 0.65 + 0.35 * Math.sin(now * 0.004 + i);
                ctx.fillStyle = lampOn
                    ? `rgba(255, 224, 130, ${glow.toFixed(2)})`
                    : "rgba(201, 169, 106, 0.35)";
                ctx.beginPath();
                ctx.arc(bx, by + 5, 4.5, 0, Math.PI * 2);
                ctx.fill();
            }

            // Ventana grande a la izquierda
            const wx = 54, wy = 64, ww = 216, wh = 190;
            ctx.fillStyle = isStarryNight ? "#0D1A2B" : "#1C313A";
            ctx.fillRect(wx, wy, ww, wh);

            if (isStarryNight) {
                // Luna creciente suave
                ctx.fillStyle = "#FFF3C4";
                ctx.beginPath();
                ctx.arc(218, 105, 16, 0, Math.PI * 2);
                ctx.fill();
                ctx.fillStyle = "#0D1A2B";
                ctx.beginPath();
                ctx.arc(225, 100, 14, 0, Math.PI * 2);
                ctx.fill();

                // Estrellitas titilando
                const stars = [
                    [88, 96], [135, 88], [172, 118], [96, 152],
                    [150, 175], [225, 162], [118, 212], [195, 218]
                ];
                stars.forEach(([sx, sy], idx) => {
                    const a = 0.45 + 0.55 * Math.abs(Math.sin(now * 0.003 + idx));
                    ctx.fillStyle = `rgba(255, 244, 194, ${a.toFixed(2)})`;
                    ctx.beginPath();
                    ctx.arc(sx, sy, 2.2, 0, Math.PI * 2);
                    ctx.fill();
                });
            } else {
                // Lluvia tranquila dentro del marco de la ventana
                ctx.strokeStyle = "rgba(168, 218, 232, 0.55)";
                ctx.lineWidth = 1.6;
                for (const d of rainDrops) {
                    d.y += d.speed;
                    d.x -= d.speed * 0.25;
                    if (d.y > wy + wh - 8) {
                        d.y = wy + 6;
                        d.x = wx + 10 + Math.random() * (ww - 20);
                    }
                    ctx.beginPath();
                    ctx.moveTo(d.x, d.y);
                    ctx.lineTo(d.x - 3, d.y + d.len);
                    ctx.stroke();
                }
            }

            // Marco de madera de la ventana
            ctx.strokeStyle = "#6E4B32";
            ctx.lineWidth = 7;
            ctx.strokeRect(wx, wy, ww, wh);
            ctx.lineWidth = 4;
            ctx.beginPath();
            ctx.moveTo(wx + ww / 2, wy);
            ctx.lineTo(wx + ww / 2, wy + wh);
            ctx.moveTo(wx, wy + wh / 2);
            ctx.lineTo(wx + ww, wy + wh / 2);
            ctx.stroke();

            // Mesita de noche a la derecha
            ctx.fillStyle = "#6E4730";
            ctx.fillRect(405, 282, 205, 14);
            ctx.fillStyle = "#543523";
            ctx.fillRect(422, 296, 14, 72);
            ctx.fillRect(578, 296, 14, 72);

            // Lamparita cálida sobre la mesita
            if (lampOn) {
                const grad = ctx.createRadialGradient(570, 195, 10, 570, 215, 150);
                grad.addColorStop(0, "rgba(255, 224, 130, 0.36)");
                grad.addColorStop(1, "rgba(255, 224, 130, 0)");
                ctx.fillStyle = grad;
                ctx.beginPath();
                ctx.arc(570, 215, 150, 0, Math.PI * 2);
                ctx.fill();
            }

            // Base y pantalla de la lámpara
            ctx.fillStyle = "#8C6246";
            ctx.fillRect(566, 222, 8, 54);
            ctx.beginPath();
            ctx.ellipse(570, 278, 20, 6, 0, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = lampOn ? "#F6D379" : "#7A6A53";
            ctx.beginPath();
            ctx.moveTo(546, 175);
            ctx.lineTo(594, 175);
            ctx.lineTo(606, 224);
            ctx.lineTo(534, 224);
            ctx.closePath();
            ctx.fill();
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.stroke();

            // Taza humeante en la mesita
            const drink = BEBIDAS[drinkIndex];
            ctx.fillStyle = "#FFF7E8";
            ctx.fillRect(428, 250, 34, 32);
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.strokeRect(428, 250, 34, 32);
            ctx.beginPath();
            ctx.arc(462, 266, 8, -Math.PI / 2, Math.PI / 2);
            ctx.stroke();

            ctx.fillStyle = drink.colorLiquido;
            ctx.fillRect(431, 253, 28, 5);

            // Vaporcito animado sobre la taza
            const steamOffset = Math.sin(now * 0.004) * 3;
            ctx.strokeStyle = "rgba(241, 232, 213, 0.65)";
            ctx.lineWidth = 1.8;
            for (let s = 0; s < 2; s++) {
                const sx = 439 + s * 12;
                ctx.beginPath();
                ctx.moveTo(sx, 244);
                ctx.quadraticCurveTo(sx + steamOffset, 235, sx - steamOffset, 226);
                ctx.stroke();
            }

            // Frasco de cristal con notas brillantes (centro de la mesita)
            const jx = JAR_HITBOX.x, jy = JAR_HITBOX.y;
            ctx.fillStyle = "rgba(214, 240, 236, 0.22)";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2.2;
            ctx.beginPath();
            ctx.roundRect(jx + 8, jy + 12, 46, 55, 10);
            ctx.fill();
            ctx.stroke();

            // Tapa de corcho/dorada del frasco
            ctx.fillStyle = "#B5894C";
            ctx.fillRect(jx + 13, jy + 4, 36, 9);

            // Estrellitas / papelitos flotando dentro del frasco
            jarFireflies.forEach((f, idx) => {
                const fx = jx + 31 + Math.cos(now * 0.0025 + f.phase) * f.rx;
                const fy = jy + 42 + Math.sin(now * 0.003 + f.phase) * f.ry;
                ctx.fillStyle = idx % 2 === 0 ? "#F6DF7E" : "#FFF6D6";
                ctx.beginPath();
                ctx.arc(fx, fy, 2.6, 0, Math.PI * 2);
                ctx.fill();
            });

            ctx.fillStyle = "#E8D5AE";
            ctx.font = "bold 11px Georgia, serif";
            ctx.textAlign = "center";
            ctx.fillText("Frasco ∞", jx + 31, jy + 82);
        }

        function drawCozyCharacters(now) {
            const breathe = Math.sin(now * 0.003) * 1.6;

            // Almohadón grande acogedor
            ctx.fillStyle = "#294A3B";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.ellipse(218, 352, 88, 34, 0, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            // Zorrito descansando (izquierda)
            ctx.save();
            ctx.translate(182, 316 + breathe);
            // Orejas
            ctx.fillStyle = "#E87A3E";
            ctx.beginPath();
            ctx.moveTo(-22, -10); ctx.lineTo(-26, -34); ctx.lineTo(-6, -20); ctx.fill();
            ctx.beginPath();
            ctx.moveTo(22, -10); ctx.lineTo(26, -34); ctx.lineTo(6, -20); ctx.fill();
            // Cabeza
            ctx.fillStyle = "#F28544";
            ctx.beginPath();
            ctx.ellipse(0, -4, 26, 21, 0, 0, Math.PI * 2);
            ctx.fill();
            // Mejillas claras
            ctx.fillStyle = "#FFF7EB";
            ctx.beginPath();
            ctx.ellipse(-12, 3, 11, 8, 0, 0, Math.PI * 2);
            ctx.ellipse(12, 3, 11, 8, 0, 0, Math.PI * 2);
            ctx.fill();
            // Ojitos cerrados felices
            ctx.strokeStyle = "#2B1810";
            ctx.lineWidth = 2.2;
            ctx.beginPath();
            ctx.arc(-10, -4, 4, 0.15 * Math.PI, 0.85 * Math.PI);
            ctx.stroke();
            ctx.beginPath();
            ctx.arc(10, -4, 4, 0.15 * Math.PI, 0.85 * Math.PI);
            ctx.stroke();
            // Naricita
            ctx.fillStyle = "#2B1810";
            ctx.beginPath();
            ctx.arc(0, 2, 3, 0, Math.PI * 2);
            ctx.fill();
            ctx.restore();

            // Buhito acompañando (derecha)
            ctx.save();
            ctx.translate(254, 318 - breathe * 0.8);
            ctx.fillStyle = "#9B7EBD";
            ctx.beginPath();
            ctx.ellipse(0, -3, 23, 23, 0, 0, Math.PI * 2);
            ctx.fill();
            // Ojos grandes tiernos
            ctx.fillStyle = "#FFFDF7";
            ctx.beginPath();
            ctx.arc(-8, -6, 7.5, 0, Math.PI * 2);
            ctx.arc(8, -6, 7.5, 0, Math.PI * 2);
            ctx.fill();
            ctx.fillStyle = "#271A33";
            ctx.beginPath();
            ctx.arc(-7, -6, 3.6, 0, Math.PI * 2);
            ctx.arc(7, -6, 3.6, 0, Math.PI * 2);
            ctx.fill();
            // Piquito
            ctx.fillStyle = "#F4A236";
            ctx.beginPath();
            ctx.moveTo(0, -2); ctx.lineTo(-4, 4); ctx.lineTo(4, 4); ctx.fill();
            ctx.restore();

            // Cobijita cálida cubriendo a ambos
            ctx.fillStyle = "#7D2835";
            ctx.strokeStyle = "#E8D5AE";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.moveTo(142, 326);
            ctx.quadraticCurveTo(218, 314, 294, 326);
            ctx.quadraticCurveTo(304, 358, 286, 372);
            ctx.quadraticCurveTo(218, 380, 150, 372);
            ctx.quadraticCurveTo(132, 358, 142, 326);
            ctx.closePath();
            ctx.fill();
            ctx.stroke();

            // Corazoncito flotante si tocan a los personajes
            if (heartPulse > 0.02) {
                ctx.save();
                ctx.globalAlpha = heartPulse;
                ctx.fillStyle = "#F6DF7E";
                ctx.font = "24px Georgia, serif";
                ctx.textAlign = "center";
                ctx.fillText("♥", 218, 272 - (1 - heartPulse) * 28);
                ctx.restore();
                heartPulse *= 0.965;
            }
        }

        function drawPaperPlane() {
            if (!plane.active) return;

            // Estela dorada suave
            plane.trail.forEach((pt, i) => {
                const alpha = ((i + 1) / plane.trail.length) * 0.45;
                ctx.fillStyle = `rgba(246, 223, 126, ${alpha.toFixed(2)})`;
                ctx.beginPath();
                ctx.arc(pt.x, pt.y, 2.5, 0, Math.PI * 2);
                ctx.fill();
            });

            ctx.save();
            ctx.translate(plane.x, plane.y);
            ctx.rotate(plane.angle);

            // Ala superior
            ctx.fillStyle = "#FFFDF7";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 1.5;
            ctx.beginPath();
            ctx.moveTo(22, 0);
            ctx.lineTo(-16, -13);
            ctx.lineTo(-8, 0);
            ctx.closePath();
            ctx.fill();
            ctx.stroke();

            // Ala inferior con sombra cálida
            ctx.fillStyle = "#EADBC0";
            ctx.beginPath();
            ctx.moveTo(22, 0);
            ctx.lineTo(-8, 0);
            ctx.lineTo(-16, 13);
            ctx.closePath();
            ctx.fill();
            ctx.stroke();

            ctx.restore();
        }

        function updatePlane() {
            if (!plane.active) return;

            plane.t += 0.018;
            const t = Math.min(1, plane.t);

            // Curva Bézier cúbica con bucle suave desde el frasco (523, 245) hacia el centro (330, 200)
            const p0 = { x: 523, y: 245 };
            const p1 = { x: 470, y: 65 };
            const p2 = { x: 210, y: 85 };
            const p3 = { x: 330, y: 205 };

            const u = 1 - t;
            const x = u*u*u*p0.x + 3*u*u*t*p1.x + 3*u*t*t*p2.x + t*t*t*p3.x;
            const y = u*u*u*p0.y + 3*u*u*t*p1.y + 3*u*t*t*p2.y + t*t*t*p3.y;

            const dx = x - plane.x;
            const dy = y - plane.y;
            if (Math.hypot(dx, dy) > 0.1) {
                plane.angle = Math.atan2(dy, dx);
            }

            plane.x = x;
            plane.y = y;
            plane.trail.push({ x, y });
            if (plane.trail.length > 18) plane.trail.shift();

            if (t >= 1) {
                plane.active = false;
                openNoteCard(plane.pendingNote);
            }
        }

        function loop(now) {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            drawRoom(now);
            drawCozyCharacters(now);
            updatePlane();
            drawPaperPlane();
            requestAnimationFrame(loop);
        }

        requestAnimationFrame(loop);
        </script>
        </body>
        </html>
        """

        st.components.v1.html(html_dia13, height=620, scrolling=False)

#------------------------------
    # =========================
    # DÍA 14 - SIMULADOR DE PIZZA DESDE CERO + CORTE + CENA CON EL BUHITO
    # =========================
    elif dia == 14:

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:2px;">
            DÍA 14: PIZZAAA
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Es hora de que por fin me cocines una pizza. PD: no se que ingredientes lleva la masa, ahí te puse varios.
        </p>
        """, unsafe_allow_html=True)

        html_dia14 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: transparent;
                color: #F1E8D5;
                font-family: Georgia, serif;
                text-align: center;
                user-select: none;
                -webkit-user-select: none;
            }

            .wrap {
                max-width: 680px;
                margin: auto;
                padding: 4px 6px 14px;
            }

            .hud {
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 8px;
                background: linear-gradient(145deg, #20392D, #142A21);
                border: 2px solid #C9A96A;
                border-radius: 12px;
                padding: 9px 14px;
                margin-bottom: 8px;
                font-size: 13px;
                color: #E8D5AE;
            }

            .step-badge {
                background: #641E28;
                color: #F5E8D3;
                border: 1px solid #C9A96A;
                border-radius: 999px;
                padding: 4px 12px;
                font-size: 11.5px;
                font-weight: bold;
                letter-spacing: 0.4px;
            }

            .canvas-box {
                position: relative;
                border: 2.5px solid #C9A96A;
                border-radius: 16px;
                overflow: hidden;
                background: #1A120D;
                box-shadow: 0 10px 26px rgba(0, 0, 0, 0.42);
            }

            canvas {
                display: block;
                width: 100%;
                height: auto;
                touch-action: none;
                cursor: grab;
            }

            canvas:active {
                cursor: grabbing;
            }

            .action-bar {
                margin-top: 9px;
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 9px;
            }

            .btn-sim {
                background: #641E28;
                color: #F5E8D3;
                border: 1.5px solid #C9A96A;
                border-radius: 11px;
                padding: 9px 15px;
                font-family: Georgia, serif;
                font-size: 13.5px;
                font-weight: bold;
                cursor: pointer;
                transition: background 0.18s ease, transform 0.1s ease;
            }

            .btn-sim:hover:not(:disabled) {
                background: #842D38;
                transform: translateY(-1px);
            }

            .btn-sim:disabled {
                opacity: 0.42;
                cursor: not-allowed;
            }

            .btn-alt {
                background: #20392D;
                color: #F1E8D5;
            }

            .btn-alt:hover:not(:disabled) {
                background: #2F5342;
            }

            .guide-box {
                margin-top: 9px;
                min-height: 40px;
                display: flex;
                align-items: center;
                justify-content: center;
                background: #20392D;
                border: 1.5px solid #C9A96A;
                border-radius: 12px;
                padding: 8px 14px;
                font-size: 13.5px;
                line-height: 1.45;
                color: #F1E8D5;
            }

            .photo-preview {
                display: none;
                margin-top: 10px;
                background: #182C23;
                border: 1.5px solid #C9A96A;
                border-radius: 13px;
                padding: 10px;
            }

            .photo-preview.show {
                display: block;
            }

            .photo-preview img {
                max-width: 240px;
                width: 100%;
                border-radius: 10px;
                border: 1.5px solid #C9A96A;
                display: block;
                margin: 6px auto 2px;
            }

            .finish-card {
                display: none;
                margin-top: 10px;
                background: linear-gradient(155deg, #FFFDF7, #F5E8CE);
                color: #20392D;
                border: 2px solid #C9A96A;
                border-radius: 15px;
                padding: 15px 16px;
                box-shadow: 0 10px 24px rgba(0, 0, 0, 0.36);
                animation: cardIn 0.35s ease;
            }

            .finish-card.show {
                display: block;
            }

            @keyframes cardIn {
                from { opacity: 0; transform: translateY(8px); }
                to { opacity: 1; transform: translateY(0); }
            }

            .finish-card h3 {
                margin: 2px 0 6px;
                color: #641E28;
                font-size: 19px;
            }

            .finish-card p {
                margin: 0 0 6px;
                color: #20392D;
                font-size: 14px;
                line-height: 1.5;
            }
        </style>
        </head>
        <body>
        <div class="wrap">
            <div class="hud">
                <span class="step-badge" id="stepBadge">1 · MASA</span>
                <span id="hudProgress">Progreso: <b>0%</b></span>
                <span id="hudExtra">Base: <b>Vacía al inicio</b></span>
            </div>

            <div class="canvas-box">
                <canvas id="simCanvas" width="660" height="420"></canvas>
            </div>

            <div class="action-bar">
                <button class="btn-sim" type="button" id="btnAction" onclick="handleMainAction()" disabled>
                    Continuar →
                </button>
                <button class="btn-sim btn-alt" type="button" onclick="takePizzaPhoto()">
                    📸 Tomar y guardar foto
                </button>
                <button class="btn-sim btn-alt" type="button" onclick="resetSim()">
                    ↻ Empezar de nuevo
                </button>
            </div>

            <div class="guide-box" id="guideBox">
                La mesa está limpia al centro: toca o arrastra sobre la harina, los huevos, el agua y la mantequilla para llevarlos y amasar desde cero.
            </div>

            <div class="photo-preview" id="photoPreview">
                <div style="font-size:12.5px; color:#E8D5AE;">Foto guardada de tu pizza:</div>
                <img id="photoImg" alt="Foto de la pizza" />
            </div>

            <div class="finish-card" id="finishCard">
                <h3>¡Qué buena pizza!</h3>
                <p id="finishSummary">
                    Se que pronto llegará el día donde cocinemos juntos una pizza, mi amor.
                </p>
                <p style="font-style:italic; color:#762D3D; margin-bottom:0;">
                    Para mientras, cuando nos veamos debemos comer una pizza juntos y tomar café, obvio microbio.
                </p>
            </div>
        </div>

        <script>
        const canvas = document.getElementById("simCanvas");
        const ctx = canvas.getContext("2d");

        // Etapas:
        // "dough" -> "sauce" -> "cheese" -> "pepperoni" -> "baking" -> "baked_ready" -> "cutting" -> "dinner" -> "done"
        let stage = "dough";
        let timeTick = 0;

        const PANTRY = {
            flour:  { x: 105, y: 68, r: 34, added: false, label: "Harina" },
            egg:    { x: 245, y: 68, r: 30, added: false, label: "Huevos" },
            water:  { x: 405, y: 68, r: 30, added: false, label: "Agua" },
            butter: { x: 550, y: 68, r: 32, added: false, label: "Mantequilla" }
        };

        const DOUGH_CX = 330;
        const DOUGH_CY = 266;
        let kneadProgress = 0;
        let lastPointer = null;
        let flourDust = [];

        let sauceProgress = 0;
        let sauceStrokes = [];

        let cheeseProgress = 0;
        let cheeseShreds = [];

        const MAX_PEP = 15;
        let pepperonis = [];

        let bakeProgress = 0;
        let steamPuffs = [];

        // Cortes con cortapizzas (3 líneas = 6 porciones)
        let cutLines = 0;
        const TARGET_CUTS = 3;
        let activeCutProgress = 0;
        let cutterPos = { x: 470, y: 175 };

        // Cena con el buhito y comer
        const TOTAL_SLICES = 6;
        let slicesEaten = 0;
        let owlHappyTimer = 0;
        let hearts = [];

        function setGuide(msg) {
            document.getElementById("guideBox").textContent = msg;
        }

        function takePizzaPhoto() {
            const dataUrl = canvas.toDataURL("image/png");
            const img = document.getElementById("photoImg");
            img.src = dataUrl;
            document.getElementById("photoPreview").classList.add("show");

            const link = document.createElement("a");
            link.href = dataUrl;
            link.download = "mi-pizza-dia-14.png";
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);

            setGuide("¡Foto tomada y guardada! También quedó aquí abajo por si quieres verla.");
        }

        function updateHud() {
            const badge = document.getElementById("stepBadge");
            const prog = document.getElementById("hudProgress");
            const extra = document.getElementById("hudExtra");
            const btn = document.getElementById("btnAction");

            if (stage === "dough") {
                const addedCount = Object.values(PANTRY).filter(p => p.added).length;
                badge.textContent = "1 · MASA DESDE CERO";
                prog.innerHTML = `Masa: <b>${Math.round(kneadProgress)}%</b>`;
                extra.innerHTML = `Ingredientes: <b>${addedCount}/4</b>`;
                btn.disabled = kneadProgress < 100;
                btn.textContent = "Untar salsa →";
            } else if (stage === "sauce") {
                badge.textContent = "2 · SALSA DE TOMATE";
                prog.innerHTML = `Salsa: <b>${Math.round(sauceProgress)}%</b>`;
                extra.innerHTML = `Acción: <b>Arrastra en el centro</b>`;
                btn.disabled = sauceProgress < 100;
                btn.textContent = "Poner queso →";
            } else if (stage === "cheese") {
                badge.textContent = "3 · QUESO";
                prog.innerHTML = `Queso: <b>${Math.round(cheeseProgress)}%</b>`;
                extra.innerHTML = `Rallado: <b>${Math.round(cheeseProgress)}%</b>`;
                btn.disabled = cheeseProgress < 100;
                btn.textContent = "Añadir pepperoni →";
            } else if (stage === "pepperoni") {
                badge.textContent = "4 · PEPPERONI";
                prog.innerHTML = `Pepperoni: <b>${pepperonis.length}/${MAX_PEP}</b>`;
                extra.innerHTML = `Acción: <b>Toca o arrastra</b>`;
                btn.disabled = pepperonis.length < MAX_PEP;
                btn.textContent = "Meter al horno →";
            } else if (stage === "baking") {
                badge.textContent = "5 · EN EL HORNO";
                prog.innerHTML = `Horneado: <b>${Math.round(bakeProgress)}%</b>`;
                extra.innerHTML = `Estado: <b>Dorándose</b>`;
                btn.disabled = true;
                btn.textContent = "Horneando...";
            } else if (stage === "baked_ready") {
                badge.textContent = "6 · LISTA PARA SACAR";
                prog.innerHTML = `Horneado: <b>100%</b>`;
                extra.innerHTML = `Vapor: <b>Calientita</b>`;
                btn.disabled = false;
                btn.textContent = "Sacar pizza →";
            } else if (stage === "cutting") {
                badge.textContent = "7 · CORTAR PIZZA";
                prog.innerHTML = `Cortes: <b>${cutLines}/${TARGET_CUTS}</b>`;
                extra.innerHTML = `Herramienta: <b>Cortapizzas</b>`;
                btn.disabled = cutLines < TARGET_CUTS;
                btn.textContent = "Servir cena con el buhito →";
            } else if (stage === "dinner") {
                badge.textContent = "8 · CENA CON EL BUHITO";
                prog.innerHTML = `Porciones: <b>${TOTAL_SLICES - slicesEaten}/${TOTAL_SLICES}</b>`;
                extra.innerHTML = `Ambiente: <b>Acogedor</b>`;
                btn.disabled = false;
                btn.textContent = slicesEaten < TOTAL_SLICES ? "🍕 Comer una porción juntos" : "Ver mensaje final →";
            } else {
                badge.textContent = "LISTO";
                prog.innerHTML = `Porciones: <b>${TOTAL_SLICES - slicesEaten}/${TOTAL_SLICES}</b>`;
                extra.innerHTML = `Pepperoni: <b>${pepperonis.length}</b>`;
                btn.disabled = true;
                btn.textContent = "¡Qué buena!";
            }
        }

        function handleMainAction() {
            if (stage === "dough" && kneadProgress >= 100) {
                stage = "sauce";
                updateHud();
                setGuide("Arrastra el dedo o ratón sobre la masa para extender la salsa de tomate.");
            } else if (stage === "sauce" && sauceProgress >= 100) {
                stage = "cheese";
                updateHud();
                setGuide("Arrastra o toca sobre la pizza para esparcir el queso rallado.");
            } else if (stage === "cheese" && cheeseProgress >= 100) {
                stage = "pepperoni";
                updateHud();
                setGuide("Toca o arrastra sobre la pizza para poner rodajas de pepperoni.");
            } else if (stage === "pepperoni" && pepperonis.length >= MAX_PEP) {
                stage = "baking";
                bakeProgress = 0;
                updateHud();
                setGuide("La pizza se está horneando con calor suave...");
            } else if (stage === "baked_ready") {
                stage = "cutting";
                cutLines = 0;
                activeCutProgress = 0;
                updateHud();
                setGuide("Sacaste la pizza del horno. Arrastra o toca sobre la pizza con el cortapizzas para hacer 3 cortes.");
            } else if (stage === "cutting" && cutLines >= TARGET_CUTS) {
                stage = "dinner";
                slicesEaten = 0;
                hearts = [];
                updateHud();
                setGuide("Están en su mesita cálida con el buhito al frente. Pulsa «Comer una porción juntos» o toca la pizza.");
            } else if (stage === "dinner") {
                eatNextSlice();
            }
        }

        function eatNextSlice() {
            if (stage !== "dinner") return;
            if (slicesEaten < TOTAL_SLICES) {
                slicesEaten++;
                owlHappyTimer = 55;
                for (let i = 0; i < 4; i++) {
                    hearts.push({
                        x: (i % 2 === 0 ? 330 : 210) + (Math.random() - 0.5) * 40,
                        y: (i % 2 === 0 ? 145 : 225),
                        vy: -0.9 - Math.random() * 0.5,
                        a: 1
                    });
                }
                updateHud();
                if (slicesEaten < TOTAL_SLICES) {
                    setGuide(`Una porción menos (${slicesEaten}/${TOTAL_SLICES}). ¡Sigue comiendo con calma!`);
                } else {
                    setGuide("¡Listo! Pulsa el botón para ver el mensaje final.");
                    document.getElementById("btnAction").textContent = "Ver mensaje final →";
                }
            } else {
                stage = "done";
                updateHud();
                setGuide("Puedes tomar y guardar una foto de la escena si quieres.");
                document.getElementById("finishCard").classList.add("show");
            }
        }

        function resetSim() {
            stage = "dough";
            Object.values(PANTRY).forEach(p => { p.added = false; });
            kneadProgress = 0;
            lastPointer = null;
            flourDust = [];
            sauceProgress = 0;
            sauceStrokes = [];
            cheeseProgress = 0;
            cheeseShreds = [];
            pepperonis = [];
            bakeProgress = 0;
            steamPuffs = [];
            cutLines = 0;
            activeCutProgress = 0;
            cutterPos = { x: 485, y: 175 };
            slicesEaten = 0;
            owlHappyTimer = 0;
            hearts = [];
            document.getElementById("finishCard").classList.remove("show");
            document.getElementById("photoPreview").classList.remove("show");
            updateHud();
            setGuide("La mesa está limpia al centro: toca o arrastra sobre la harina, los huevos, el agua y la mantequilla para llevarlos y amasar desde cero.");
        }

        function drawWoodenTable(showPantry) {
            const grad = ctx.createLinearGradient(0, 0, 0, canvas.height);
            grad.addColorStop(0, "#4A2E1B");
            grad.addColorStop(0.5, "#3B2314");
            grad.addColorStop(1, "#29170C");
            ctx.fillStyle = grad;
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            ctx.strokeStyle = "rgba(255, 214, 160, 0.045)";
            ctx.lineWidth = 2;
            for (let y = 14; y < canvas.height; y += 22) {
                ctx.beginPath();
                ctx.moveTo(0, y);
                ctx.bezierCurveTo(220, y + Math.sin(y * 0.1) * 4, 440, y - Math.cos(y * 0.1) * 4, canvas.width, y);
                ctx.stroke();
            }

            if (showPantry) {
                ctx.fillStyle = "rgba(18, 10, 5, 0.36)";
                ctx.fillRect(0, 0, canvas.width, 122);
                ctx.strokeStyle = "rgba(201, 169, 106, 0.35)";
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.moveTo(0, 122);
                ctx.lineTo(canvas.width, 122);
                ctx.stroke();
            }
        }

        function drawPantryItem(key, item) {
            ctx.save();
            ctx.translate(item.x, item.y);

            ctx.fillStyle = "rgba(0, 0, 0, 0.35)";
            ctx.beginPath();
            ctx.ellipse(0, 20, 30, 9, 0, 0, Math.PI * 2);
            ctx.fill();

            ctx.globalAlpha = item.added ? 0.35 : 1;

            if (key === "flour") {
                const g = ctx.createRadialGradient(-5, -6, 3, 0, 4, 30);
                g.addColorStop(0, "#FFFFFF");
                g.addColorStop(0.75, "#EFE8D8");
                g.addColorStop(1, "#C9BEA8");
                ctx.fillStyle = g;
                ctx.beginPath();
                ctx.moveTo(-28, 13);
                ctx.quadraticCurveTo(-9, -18, 0, -16);
                ctx.quadraticCurveTo(10, -17, 28, 13);
                ctx.closePath();
                ctx.fill();
            } else if (key === "egg") {
                [[-11, 4, -0.2], [11, 5, 0.25]].forEach(([ex, ey, rot]) => {
                    ctx.save();
                    ctx.translate(ex, ey);
                    ctx.rotate(rot);
                    const eg = ctx.createRadialGradient(-3, -4, 2, 0, 0, 15);
                    eg.addColorStop(0, "#FFF9EE");
                    eg.addColorStop(0.8, "#EBD8BA");
                    eg.addColorStop(1, "#B89B72");
                    ctx.fillStyle = eg;
                    ctx.beginPath();
                    ctx.ellipse(0, 0, 11, 15, 0, 0, Math.PI * 2);
                    ctx.fill();
                    ctx.restore();
                });
            } else if (key === "water") {
                ctx.fillStyle = "rgba(175, 224, 240, 0.25)";
                ctx.strokeStyle = "rgba(235, 248, 255, 0.75)";
                ctx.lineWidth = 2;
                ctx.beginPath();
                ctx.roundRect(-15, -15, 30, 32, 6);
                ctx.fill();
                ctx.stroke();

                ctx.beginPath();
                ctx.arc(16, 0, 8, -Math.PI / 2, Math.PI / 2);
                ctx.stroke();

                const wg = ctx.createLinearGradient(0, -4, 0, 15);
                wg.addColorStop(0, "rgba(96, 185, 224, 0.78)");
                wg.addColorStop(1, "rgba(44, 126, 173, 0.92)");
                ctx.fillStyle = wg;
                ctx.beginPath();
                ctx.roundRect(-13, -4, 26, 19, [0, 0, 5, 5]);
                ctx.fill();
            } else if (key === "butter") {
                const bg = ctx.createLinearGradient(-20, -10, 20, 14);
                bg.addColorStop(0, "#FFE566");
                bg.addColorStop(0.6, "#F4C430");
                bg.addColorStop(1, "#BA8814");
                ctx.fillStyle = bg;
                ctx.strokeStyle = "#8A620C";
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.roundRect(-20, -7, 40, 22, 5);
                ctx.fill();
                ctx.stroke();
            }

            ctx.globalAlpha = 1;
            ctx.fillStyle = item.added ? "#9E8D70" : "#F1E8D5";
            ctx.font = "bold 11px Georgia, serif";
            ctx.textAlign = "center";
            ctx.fillText(item.added ? `✓ ${item.label}` : item.label, 0, 37);
            ctx.restore();
        }

        function drawPizzaOnTable(cx, cy, radius, bakedAmt = 0, eatenCount = 0) {
            if (stage === "dough" && kneadProgress <= 0.5) {
                ctx.save();
                ctx.strokeStyle = "rgba(232, 213, 174, 0.25)";
                ctx.setLineDash([6, 6]);
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.arc(cx, cy, 78, 0, Math.PI * 2);
                ctx.stroke();
                ctx.setLineDash([]);
                ctx.fillStyle = "rgba(241, 232, 213, 0.55)";
                ctx.font = "italic 12px Georgia, serif";
                ctx.textAlign = "center";
                ctx.fillText("Toca los ingredientes arriba y amasa aquí", cx, cy + 4);
                ctx.restore();
                return;
            }

            ctx.fillStyle = "rgba(0, 0, 0, 0.4)";
            ctx.beginPath();
            ctx.ellipse(cx + 3, cy + 8, radius + 2, radius * 0.94, 0, 0, Math.PI * 2);
            ctx.fill();

            for (const d of flourDust) {
                ctx.fillStyle = `rgba(255, 250, 240, ${d.a})`;
                ctx.beginPath();
                ctx.arc(cx + d.x, cy + d.y, d.r, 0, Math.PI * 2);
                ctx.fill();
            }

            const stretchFactor = stage === "dough" ? (0.28 + (kneadProgress / 100) * 0.72) : 1;
            const r = radius * stretchFactor;
            const sliceAngle = (Math.PI * 2) / TOTAL_SLICES;

            for (let s = 0; s < TOTAL_SLICES; s++) {
                if (s < eatenCount) continue;

                const a0 = s * sliceAngle - Math.PI / 2;
                const a1 = a0 + sliceAngle;

                ctx.save();
                ctx.beginPath();
                ctx.moveTo(cx, cy);
                ctx.arc(cx, cy, r, a0, a1);
                ctx.closePath();
                ctx.clip();

                const crustGrad = ctx.createRadialGradient(cx - r * 0.2, cy - r * 0.2, r * 0.1, cx, cy, r);
                if (bakedAmt > 0.3) {
                    crustGrad.addColorStop(0, "#E3A857");
                    crustGrad.addColorStop(0.75, "#C88132");
                    crustGrad.addColorStop(1, "#8F5219");
                } else {
                    const mixTone = kneadProgress / 100;
                    crustGrad.addColorStop(0, mixTone > 0.35 ? "#F5DEB3" : "#FAF5EA");
                    crustGrad.addColorStop(0.8, mixTone > 0.35 ? "#E3BE86" : "#EAE2D0");
                    crustGrad.addColorStop(1, "#B58954");
                }

                ctx.fillStyle = crustGrad;
                ctx.beginPath();
                ctx.arc(cx, cy, r, 0, Math.PI * 2);
                ctx.fill();

                const sauceR = r * 0.82 * Math.min(1, sauceProgress / 75);
                if (sauceR > 3) {
                    ctx.fillStyle = "#BD271A";
                    ctx.beginPath();
                    ctx.arc(cx, cy, sauceR, 0, Math.PI * 2);
                    ctx.fill();
                }

                if (cheeseProgress > 2) {
                    const melt = Math.min(1, bakedAmt * 1.25);
                    ctx.fillStyle = melt > 0.25 ? "rgba(255, 214, 82, 0.85)" : "rgba(255, 243, 176, 0.72)";
                    ctx.beginPath();
                    ctx.arc(cx, cy, r * 0.77, 0, Math.PI * 2);
                    ctx.fill();
                }

                ctx.restore();

                ctx.strokeStyle = bakedAmt > 0.35 ? "#6E3B10" : "#8C6539";
                ctx.lineWidth = 2;
                ctx.beginPath();
                ctx.moveTo(cx, cy);
                ctx.lineTo(cx + Math.cos(a0) * r, cy + Math.sin(a0) * r);
                ctx.stroke();
            }

            const visibleShreds = Math.floor((cheeseProgress / 100) * cheeseShreds.length);
            for (let i = 0; i < visibleShreds; i++) {
                const sh = cheeseShreds[i];
                const ang = Math.atan2(sh.y, sh.x);
                const normAng = ((ang + Math.PI / 2) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2);
                const sliceIdx = Math.floor(normAng / sliceAngle);
                if (sliceIdx < eatenCount) continue;

                ctx.save();
                ctx.translate(cx + sh.x * stretchFactor, cy + sh.y * stretchFactor);
                ctx.rotate(sh.angle);
                ctx.fillStyle = bakedAmt > 0.3 ? "rgba(255, 205, 60, 0.78)" : "#FFF3B0";
                ctx.fillRect(-sh.len / 2, -1.8, sh.len, 3.6);
                ctx.restore();
            }

            for (const pep of pepperonis) {
                const px = cx + pep.x * stretchFactor;
                const py = cy + pep.y * stretchFactor;
                const ang = Math.atan2(pep.y, pep.x);
                const normAng = ((ang + Math.PI / 2) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2);
                const sliceIdx = Math.floor(normAng / sliceAngle);
                if (sliceIdx < eatenCount) continue;

                const pr = 14 * stretchFactor;
                ctx.save();
                ctx.translate(px, py);
                ctx.fillStyle = bakedAmt > 0.4 ? "#B52116" : "#C42B22";
                ctx.strokeStyle = "#6E100B";
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.arc(0, 0, pr, 0, Math.PI * 2);
                ctx.fill();
                ctx.stroke();

                ctx.fillStyle = "rgba(255, 195, 175, 0.55)";
                for (const [gx, gy] of pep.spots) {
                    ctx.beginPath();
                    ctx.arc(gx * stretchFactor, gy * stretchFactor, 1.6 * stretchFactor, 0, Math.PI * 2);
                    ctx.fill();
                }
                ctx.restore();
            }

            for (let c = 0; c < cutLines; c++) {
                const angle = (c * Math.PI) / TARGET_CUTS;
                const dx = Math.cos(angle) * r;
                const dy = Math.sin(angle) * r;
                ctx.strokeStyle = "#3D1F0B";
                ctx.lineWidth = 2.5;
                ctx.beginPath();
                ctx.moveTo(cx - dx, cy - dy);
                ctx.lineTo(cx + dx, cy + dy);
                ctx.stroke();
            }
        }

        function drawPizzaCutter(x, y) {
            ctx.save();
            ctx.translate(x, y);
            ctx.rotate(-0.45);

            ctx.fillStyle = "#641E28";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.roundRect(10, -6, 42, 12, 6);
            ctx.fill();
            ctx.stroke();

            ctx.strokeStyle = "#E8D5AE";
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.moveTo(10, 0);
            ctx.lineTo(-4, 0);
            ctx.stroke();

            ctx.fillStyle = "#D8DFE3";
            ctx.strokeStyle = "#6B767D";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.arc(-14, 0, 15, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            ctx.restore();
        }

        function drawOvenScene() {
            const heatRatio = bakeProgress / 100;
            const bg = ctx.createLinearGradient(0, 0, 0, canvas.height);
            bg.addColorStop(0, "#24130C");
            bg.addColorStop(1, "#120905");
            ctx.fillStyle = bg;
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            const glow = ctx.createRadialGradient(330, 220, 25, 330, 220, 250);
            glow.addColorStop(0, `rgba(255, 145, 45, ${(0.18 + heatRatio * 0.24).toFixed(2)})`);
            glow.addColorStop(1, "rgba(0, 0, 0, 0)");
            ctx.fillStyle = glow;
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            ctx.fillStyle = "#5C3B24";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2.5;
            ctx.beginPath();
            ctx.roundRect(150, 95, 360, 245, 18);
            ctx.fill();
            ctx.stroke();

            ctx.save();
            ctx.translate(330, 222);
            ctx.scale(1, 0.78);
            drawPizzaOnTable(0, 0, 106, heatRatio, 0);
            ctx.restore();

            if (heatRatio > 0.25 && Math.random() < 0.28) {
                steamPuffs.push({
                    x: 240 + Math.random() * 180,
                    y: 175 + Math.random() * 45,
                    r: 8 + Math.random() * 10,
                    a: 0.35
                });
            }

            for (let i = steamPuffs.length - 1; i >= 0; i--) {
                const s = steamPuffs[i];
                s.y -= 0.75;
                s.x += Math.sin(timeTick * 0.04 + i) * 0.4;
                s.r += 0.12;
                s.a -= 0.004;
                if (s.a <= 0) {
                    steamPuffs.splice(i, 1);
                    continue;
                }
                ctx.fillStyle = `rgba(255, 245, 225, ${s.a.toFixed(2)})`;
                ctx.beginPath();
                ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
                ctx.fill();
            }
        }

        function drawCozyDinnerScene() {
            const room = ctx.createLinearGradient(0, 0, 0, canvas.height);
            room.addColorStop(0, "#192E24");
            room.addColorStop(0.55, "#261A12");
            room.addColorStop(1, "#3B2213");
            ctx.fillStyle = room;
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            const candleGlow = ctx.createRadialGradient(330, 210, 12, 330, 210, 250);
            candleGlow.addColorStop(0, "rgba(255, 210, 120, 0.26)");
            candleGlow.addColorStop(1, "rgba(0, 0, 0, 0)");
            ctx.fillStyle = candleGlow;
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            const owlBounce = owlHappyTimer > 0 ? Math.sin(owlHappyTimer * 0.35) * 4 : Math.sin(timeTick * 0.04) * 1.5;
            ctx.save();
            ctx.translate(330, 118 + owlBounce);

            ctx.fillStyle = "#9B7EBD";
            ctx.strokeStyle = "#2E1F3D";
            ctx.lineWidth = 2.5;
            ctx.beginPath();
            ctx.ellipse(0, 8, 34, 40, 0, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            ctx.beginPath();
            ctx.moveTo(-24, -22); ctx.lineTo(-14, -42); ctx.lineTo(-4, -28);
            ctx.moveTo(24, -22); ctx.lineTo(14, -42); ctx.lineTo(4, -28);
            ctx.fill();
            ctx.stroke();

            ctx.fillStyle = "#F5E8CE";
            ctx.beginPath();
            ctx.ellipse(0, 18, 21, 22, 0, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#FFFDF7";
            ctx.beginPath();
            ctx.arc(-11, -6, 9, 0, Math.PI * 2);
            ctx.arc(11, -6, 9, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#241730";
            ctx.beginPath();
            ctx.arc(-11, -6, 4.2, 0, Math.PI * 2);
            ctx.arc(11, -6, 4.2, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#F4A236";
            ctx.beginPath();
            ctx.moveTo(0, -1); ctx.lineTo(-6, 6); ctx.lineTo(6, 6);
            ctx.closePath();
            ctx.fill();

            ctx.restore();

            const tableGrad = ctx.createLinearGradient(0, 175, 0, canvas.height);
            tableGrad.addColorStop(0, "#5C3820");
            tableGrad.addColorStop(1, "#361E0F");
            ctx.fillStyle = tableGrad;
            ctx.beginPath();
            ctx.moveTo(40, 182);
            ctx.lineTo(620, 182);
            ctx.lineTo(660, 420);
            ctx.lineTo(0, 420);
            ctx.closePath();
            ctx.fill();

            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.stroke();

            const flicker = Math.sin(timeTick * 0.22) * 2;
            ctx.fillStyle = "#FFF5DC";
            ctx.fillRect(156, 232, 14, 24);
            ctx.fillStyle = "#FFAE34";
            ctx.beginPath();
            ctx.ellipse(163, 223 + flicker * 0.4, 5, 9, 0, 0, Math.PI * 2);
            ctx.fill();

            ctx.save();
            ctx.translate(330, 292);
            ctx.scale(1, 0.82);
            drawPizzaOnTable(0, 0, 96, 1, slicesEaten);
            ctx.restore();

            for (let i = hearts.length - 1; i >= 0; i--) {
                const h = hearts[i];
                h.y += h.vy;
                h.a -= 0.012;
                if (h.a <= 0) {
                    hearts.splice(i, 1);
                    continue;
                }
                ctx.save();
                ctx.globalAlpha = Math.max(0, h.a);
                ctx.fillStyle = "#E85D75";
                ctx.font = "bold 18px Georgia, serif";
                ctx.textAlign = "center";
                ctx.fillText("♥", h.x, h.y);
                ctx.restore();
            }
        }

        function getCanvasPos(e) {
            const rect = canvas.getBoundingClientRect();
            return {
                x: (e.clientX - rect.left) * (canvas.width / rect.width),
                y: (e.clientY - rect.top) * (canvas.height / rect.height)
            };
        }

        function checkPantryTap(pos) {
            for (const [key, item] of Object.entries(PANTRY)) {
                if (!item.added && Math.hypot(pos.x - item.x, pos.y - item.y) <= item.r + 14) {
                    item.added = true;
                    kneadProgress = Math.min(100, kneadProgress + 12);
                    for (let i = 0; i < 7; i++) {
                        const ang = Math.random() * Math.PI * 2;
                        const dist = 20 + Math.random() * 95;
                        flourDust.push({
                            x: Math.cos(ang) * dist,
                            y: Math.sin(ang) * dist * 0.85,
                            r: 1.5 + Math.random() * 2.2,
                            a: (0.18 + Math.random() * 0.25).toFixed(2)
                        });
                    }
                    updateHud();
                    const left = Object.values(PANTRY).filter(p => !p.added).length;
                    setGuide(
                        left > 0
                            ? `Agregaste ${item.label}. ¡Arrastra en el centro para ir formando y amasando la masa!`
                            : "¡Todos los ingredientes base están listos! Sigue amasando hasta estirar la masa."
                    );
                    return true;
                }
            }
            return false;
        }

        function addCheeseCluster(cx, cy) {
            for (let i = 0; i < 6; i++) {
                cheeseShreds.push({
                    x: cx + (Math.random() - 0.5) * 26,
                    y: cy + (Math.random() - 0.5) * 24,
                    len: 10 + Math.random() * 8,
                    angle: Math.random() * Math.PI
                });
            }
            cheeseProgress = Math.min(100, cheeseProgress + 6);
            updateHud();
            if (cheeseProgress >= 100) {
                setGuide("¡Queso listo! Pulsa «Añadir pepperoni →».");
            }
        }

        function tryPlacePepperoni(pos) {
            if (pepperonis.length >= MAX_PEP) return;
            const dx = pos.x - DOUGH_CX;
            const dy = pos.y - DOUGH_CY;
            if (Math.hypot(dx, dy) <= 92) {
                const tooClose = pepperonis.some(p => Math.hypot(p.x - dx, p.y - dy) < 22);
                if (!tooClose) {
                    pepperonis.push({
                        x: dx,
                        y: dy,
                        spots: [[-5, -4], [5, -2], [-2, 6], [6, 5], [0, -7]]
                    });
                    updateHud();
                    if (pepperonis.length >= MAX_PEP) {
                        setGuide(`¡${MAX_PEP} rodajas de pepperoni listas! Pulsa «Meter al horno →».`);
                    }
                }
            }
        }

        function advanceCutOnPizza(pos) {
            if (cutLines >= TARGET_CUTS) return;
            cutterPos = { x: pos.x, y: pos.y };
            if (Math.hypot(pos.x - DOUGH_CX, pos.y - DOUGH_CY) <= 125) {
                activeCutProgress += 18;
                if (activeCutProgress >= 100) {
                    activeCutProgress = 0;
                    cutLines++;
                    updateHud();
                    if (cutLines >= TARGET_CUTS) {
                        setGuide("¡Pizza cortada en 6 porciones! Pulsa «Servir cena con el buhito →».");
                    } else {
                        setGuide(`Corte ${cutLines}/${TARGET_CUTS} hecho con el cortapizzas. ¡Haz otro corte!`);
                    }
                }
            }
        }

        canvas.addEventListener("pointerdown", (e) => {
            const pos = getCanvasPos(e);
            lastPointer = pos;

            if (stage === "dough") {
                checkPantryTap(pos);
            } else if (stage === "cheese") {
                const dx = pos.x - DOUGH_CX;
                const dy = pos.y - DOUGH_CY;
                if (Math.hypot(dx, dy) <= 105) addCheeseCluster(dx, dy);
            } else if (stage === "pepperoni") {
                tryPlacePepperoni(pos);
            } else if (stage === "cutting") {
                advanceCutOnPizza(pos);
            } else if (stage === "dinner") {
                eatNextSlice();
            }
        });

        canvas.addEventListener("pointermove", (e) => {
            if (e.buttons === 0 && e.pointerType === "mouse") return;
            const pos = getCanvasPos(e);

            if (stage === "cutting") {
                cutterPos = { x: pos.x, y: pos.y };
            }

            if (stage === "dough") {
                if (checkPantryTap(pos)) {
                    lastPointer = pos;
                    return;
                }
                const addedCount = Object.values(PANTRY).filter(p => p.added).length;
                if (lastPointer && addedCount > 0) {
                    const moveDist = Math.hypot(pos.x - lastPointer.x, pos.y - lastPointer.y);
                    const nearCenter = Math.hypot(pos.x - DOUGH_CX, pos.y - DOUGH_CY) <= 135;
                    if (moveDist > 2 && nearCenter) {
                        kneadProgress = Math.min(100, kneadProgress + moveDist * 0.16);
                        updateHud();
                        if (kneadProgress >= 100) {
                            setGuide("¡Masa formada y estirada! Pulsa «Untar salsa →».");
                        }
                    }
                }
            } else if (stage === "sauce") {
                if (lastPointer) {
                    const moveDist = Math.hypot(pos.x - lastPointer.x, pos.y - lastPointer.y);
                    const dx = pos.x - DOUGH_CX;
                    const dy = pos.y - DOUGH_CY;
                    if (moveDist > 2 && Math.hypot(dx, dy) <= 105) {
                        sauceProgress = Math.min(100, sauceProgress + moveDist * 0.17);
                        updateHud();
                        if (sauceProgress >= 100) {
                            setGuide("¡Salsa lista! Pulsa «Poner queso →».");
                        }
                    }
                }
            } else if (stage === "cheese") {
                if (lastPointer) {
                    const moveDist = Math.hypot(pos.x - lastPointer.x, pos.y - lastPointer.y);
                    const dx = pos.x - DOUGH_CX;
                    const dy = pos.y - DOUGH_CY;
                    if (moveDist > 12 && Math.hypot(dx, dy) <= 105) {
                        addCheeseCluster(dx, dy);
                    }
                }
            } else if (stage === "pepperoni") {
                tryPlacePepperoni(pos);
            } else if (stage === "cutting") {
                if (lastPointer && Math.hypot(pos.x - lastPointer.x, pos.y - lastPointer.y) > 4) {
                    advanceCutOnPizza(pos);
                }
            }

            lastPointer = pos;
        });

        window.addEventListener("pointerup", () => {
            lastPointer = null;
        });

        function tick() {
            timeTick++;
            if (owlHappyTimer > 0) owlHappyTimer--;
            ctx.clearRect(0, 0, canvas.width, canvas.height);

            if (stage === "baking") {
                bakeProgress = Math.min(100, bakeProgress + 0.45);
                updateHud();
                drawOvenScene();
                if (bakeProgress >= 100) {
                    stage = "baked_ready";
                    updateHud();
                    setGuide("¡La pizza ya está horneada! Pulsa «Sacar pizza →» para llevarla a la mesa.");
                }
            } else if (stage === "baked_ready") {
                drawOvenScene();
            } else if (stage === "dinner" || stage === "done") {
                drawCozyDinnerScene();
            } else {
                const showPantry = stage === "dough";
                drawWoodenTable(showPantry);
                if (showPantry) {
                    for (const [k, v] of Object.entries(PANTRY)) {
                        drawPantryItem(k, v);
                    }
                }
                drawPizzaOnTable(DOUGH_CX, DOUGH_CY, 108, 0, 0);
                if (stage === "cutting") {
                    drawPizzaCutter(cutterPos.x, cutterPos.y);
                }
            }

            requestAnimationFrame(tick);
        }

        resetSim();
        tick();
        </script>
        </body>
        </html>
        """

        st.components.v1.html(html_dia14, height=940, scrolling=False)

# =========================
    # =========================
    # DÍA 15 - TALLER DE 6 ESFERAS + ÁRBOL EN SALA + CONTROL LED DE SISTEMAS + FOTO
    # =========================
    elif dia == 15:

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:2px;">
            DÍA 15: NUESTRO ÁRBOLITO DE NAVIDAD
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Pinta tus 6 esferas, cuélgalas en el árbol, configura las luces y toma una foto.
        </p>
        """, unsafe_allow_html=True)

        html_dia15 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: transparent;
                color: #F1E8D5;
                font-family: Georgia, serif;
                text-align: center;
                user-select: none;
                -webkit-user-select: none;
            }

            .wrap {
                max-width: 700px;
                margin: auto;
                padding: 4px 6px 14px;
            }

            .hud {
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 8px;
                background: linear-gradient(145deg, #20392D, #142A21);
                border: 2px solid #C9A96A;
                border-radius: 12px;
                padding: 9px 14px;
                margin-bottom: 8px;
                font-size: 13px;
                color: #E8D5AE;
            }

            .step-badge {
                background: #641E28;
                color: #F5E8D3;
                border: 1px solid #C9A96A;
                border-radius: 999px;
                padding: 4px 12px;
                font-size: 11.5px;
                font-weight: bold;
                letter-spacing: 0.4px;
            }

            /* PANEL DE PINTURA DE LAS 6 ESFERAS */
            .paint-stage {
                background: linear-gradient(155deg, #1E362B, #13251D);
                border: 2.5px solid #C9A96A;
                border-radius: 16px;
                padding: 14px 12px;
                box-shadow: 0 10px 26px rgba(0, 0, 0, 0.42);
            }

            .sphere-tabs {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 7px;
                margin-bottom: 10px;
            }

            .sp-tab {
                background: #142A21;
                color: #E8D5AE;
                border: 1.5px solid #806039;
                border-radius: 10px;
                padding: 6px 11px;
                font-family: Georgia, serif;
                font-size: 12.5px;
                cursor: pointer;
                transition: all 0.15s ease;
            }

            .sp-tab.active {
                background: #641E28;
                color: #FFF6E0;
                border-color: #C9A96A;
                font-weight: bold;
            }

            .paint-area {
                display: flex;
                flex-direction: column;
                align-items: center;
                gap: 10px;
            }

            #paintCanvas {
                border-radius: 50%;
                border: 2.5px solid #C9A96A;
                box-shadow: 0 8px 22px rgba(0, 0, 0, 0.48);
                touch-action: none;
                cursor: crosshair;
                background: #C9303E;
            }

            .palette-row {
                display: flex;
                justify-content: center;
                align-items: center;
                flex-wrap: wrap;
                gap: 8px;
            }

            .swatch {
                width: 28px;
                height: 28px;
                border-radius: 50%;
                border: 2px solid #E8D5AE;
                cursor: pointer;
                transition: transform 0.12s ease;
            }

            .swatch.selected {
                transform: scale(1.18);
                box-shadow: 0 0 0 2.5px #FFF5DC;
            }

            .base-btn, .tool-btn {
                background: #142A21;
                color: #F1E8D5;
                border: 1px solid #C9A96A;
                border-radius: 8px;
                padding: 5px 10px;
                font-family: Georgia, serif;
                font-size: 12px;
                cursor: pointer;
            }

            .base-btn:hover, .tool-btn:hover {
                background: #284B3B;
            }

            /* ESCENA DE SALA Y ÁRBOL */
            .tree-stage {
                display: none;
            }

            .tree-selector {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 8px;
                margin-bottom: 8px;
            }

            .tree-pill {
                background: #1A2F25;
                color: #E8D5AE;
                border: 1.5px solid #806039;
                border-radius: 10px;
                padding: 6px 12px;
                font-family: Georgia, serif;
                font-size: 12.5px;
                cursor: pointer;
                transition: all 0.15s ease;
            }

            .tree-pill.active {
                background: #641E28;
                color: #FFF5DC;
                border-color: #C9A96A;
                font-weight: bold;
            }

            .canvas-box {
                position: relative;
                border: 2.5px solid #C9A96A;
                border-radius: 16px;
                overflow: hidden;
                background: #13221B;
                box-shadow: 0 10px 26px rgba(0, 0, 0, 0.42);
            }

            #treeCanvas {
                display: block;
                width: 100%;
                height: auto;
                touch-action: none;
                cursor: grab;
            }

            #treeCanvas:active {
                cursor: grabbing;
            }

            /* CONSOLA DE LUCES DE INGENIERÍA */
            .led-console {
                margin-top: 8px;
                background: linear-gradient(155deg, #101D17, #172A21);
                border: 1.5px solid #C9A96A;
                border-radius: 12px;
                padding: 8px 12px;
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 8px;
                font-family: "Courier New", monospace;
                font-size: 12px;
                color: #A6F0C6;
            }

            .led-tag {
                color: #F7D36B;
                font-weight: bold;
            }

            .led-controls {
                display: flex;
                flex-wrap: wrap;
                gap: 6px;
                justify-content: center;
            }

            .led-btn {
                background: #1D362A;
                color: #E8F8EE;
                border: 1px solid #6BBF92;
                border-radius: 7px;
                padding: 4px 9px;
                font-family: "Courier New", monospace;
                font-size: 11.5px;
                cursor: pointer;
            }

            .led-btn.active {
                background: #641E28;
                border-color: #F7D36B;
                color: #FFF5DC;
                font-weight: bold;
            }

            .action-bar {
                margin-top: 9px;
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 8px;
            }

            .btn-ui {
                background: #641E28;
                color: #F5E8D3;
                border: 1.5px solid #C9A96A;
                border-radius: 11px;
                padding: 9px 14px;
                font-family: Georgia, serif;
                font-size: 13px;
                font-weight: bold;
                cursor: pointer;
                transition: background 0.16s ease, transform 0.1s ease;
            }

            .btn-ui:hover:not(:disabled) {
                background: #842D38;
                transform: translateY(-1px);
            }

            .btn-sec {
                background: #20392D;
                color: #F1E8D5;
            }

            .btn-sec:hover:not(:disabled) {
                background: #2F5342;
            }

            .guide-box {
                margin-top: 9px;
                min-height: 40px;
                display: flex;
                align-items: center;
                justify-content: center;
                background: #20392D;
                border: 1.5px solid #C9A96A;
                border-radius: 12px;
                padding: 8px 14px;
                font-size: 13.5px;
                line-height: 1.45;
                color: #F1E8D5;
            }

            .photo-preview {
                display: none;
                margin-top: 10px;
                background: #182C23;
                border: 1.5px solid #C9A96A;
                border-radius: 13px;
                padding: 10px;
            }

            .photo-preview.show {
                display: block;
            }

            .photo-preview img {
                max-width: 260px;
                width: 100%;
                border-radius: 10px;
                border: 1.5px solid #C9A96A;
                display: block;
                margin: 6px auto 2px;
            }

            .finish-card {
                display: none;
                margin-top: 10px;
                background: linear-gradient(155deg, #FFFDF7, #F5E8CE);
                color: #20392D;
                border: 2px solid #C9A96A;
                border-radius: 15px;
                padding: 16px;
                box-shadow: 0 10px 24px rgba(0, 0, 0, 0.36);
                animation: cardIn 0.35s ease;
            }

            .finish-card.show {
                display: block;
            }

            @keyframes cardIn {
                from { opacity: 0; transform: translateY(8px); }
                to { opacity: 1; transform: translateY(0); }
            }

            .finish-card h3 {
                margin: 2px 0 6px;
                color: #641E28;
                font-size: 19px;
            }

            .finish-card p {
                margin: 0 0 6px;
                color: #20392D;
                font-size: 14px;
                line-height: 1.5;
            }
        </style>
        </head>
        <body>
        <div class="wrap">
            <div class="hud">
                <span class="step-badge" id="stepBadge">1 · PINTA TUS 6 ESFERAS</span>
                <span id="hudMiddle">Esfera activa: <b>#1 de 6</b></span>
                <span id="hudRight">Diseño personalizado</span>
            </div>

            <!-- FASE 1: TALLER DE PINTURA DE LAS 6 ESFERAS -->
            <div class="paint-stage" id="paintStage">
                <div class="sphere-tabs" id="sphereTabs"></div>

                <div class="paint-area">
                    <canvas id="paintCanvas" width="180" height="180"></canvas>

                    <div class="palette-row">
                        <span style="font-size:12px; color:#E8D5AE;">Fondo esfera:</span>
                        <button class="base-btn" type="button" onclick="setSphereBase('#C9303E')">Rojo</button>
                        <button class="base-btn" type="button" onclick="setSphereBase('#D9A438')">Dorado</button>
                        <button class="base-btn" type="button" onclick="setSphereBase('#235F82')">Azul</button>
                        <button class="base-btn" type="button" onclick="setSphereBase('#246346')">Verde</button>
                        <button class="base-btn" type="button" onclick="setSphereBase('#F3E5C8')">Crema</button>
                    </div>

                    <div class="palette-row" id="brushPalette">
                        <span style="font-size:12px; color:#E8D5AE;">Pincel:</span>
                        <div class="swatch selected" style="background:#FFF8E7;" onclick="pickBrush('#FFF8E7', this)"></div>
                        <div class="swatch" style="background:#F7D36B;" onclick="pickBrush('#F7D36B', this)"></div>
                        <div class="swatch" style="background:#9E1B28;" onclick="pickBrush('#9E1B28', this)"></div>
                        <div class="swatch" style="background:#1D4E38;" onclick="pickBrush('#1D4E38', this)"></div>
                        <div class="swatch" style="background:#66C7F4;" onclick="pickBrush('#66C7F4', this)"></div>
                        <div class="swatch" style="background:#2A1A2E;" onclick="pickBrush('#2A1A2E', this)"></div>
                        <button class="tool-btn" type="button" onclick="toggleBrushSize()" id="sizeBtn">Grosor: Medio</button>
                        <button class="tool-btn" type="button" onclick="clearCurrentSphere()">Limpiar esfera</button>
                    </div>

                    <div class="action-bar">
                        <button class="btn-ui" type="button" onclick="goToTreeRoom()">
                            Guardar mis 6 esferas e ir al árbol →
                        </button>
                    </div>
                </div>
            </div>

            <!-- FASE 2: SALA NAVIDEÑA Y DECORACIÓN DEL ÁRBOL -->
            <div class="tree-stage" id="treeStage">
                <div class="tree-selector">
                    <button class="tree-pill active" type="button" id="pillClassic" onclick="selectTree('classic')">
                        🌲 Pino Frondoso
                    </button>
                    <button class="tree-pill" type="button" id="pillSnowy" onclick="selectTree('snowy')">
                        ❄️ Abeto Nevado
                    </button>
                    <button class="tree-pill" type="button" id="pillTall" onclick="selectTree('tall')">
                        ✨ Pino Esbelto
                    </button>
                </div>

                <div class="canvas-box">
                    <canvas id="treeCanvas" width="680" height="450"></canvas>
                </div>

                <!-- CONSOLA DE INGENIERÍA EN SISTEMAS PARA LUCES -->
                <div class="led-console">
                    <span class="led-tag">SYS_LED_DRIVER // PWM: <span id="pwmReadout">ONDA_SUAVE</span></span>
                    <div class="led-controls">
                        <button class="led-btn active" type="button" id="patWave" onclick="setLedPattern('wave')">ONDA</button>
                        <button class="led-btn" type="button" id="patBinary" onclick="setLedPattern('binary')">01_BINARIO</button>
                        <button class="led-btn" type="button" id="patPulse" onclick="setLedPattern('pulse')">SYNC</button>
                        <button class="led-btn" type="button" id="patOff" onclick="setLedPattern('off')">OFF</button>
                        <button class="led-btn" type="button" id="colorModeBtn" onclick="toggleLedSpectrum()">RGB / CÁLIDO</button>
                        <button class="led-btn" type="button" id="hzBtn" onclick="cycleLedHz()">CLK: 1Hz</button>
                    </div>
                </div>

                <div class="action-bar">
                    <button class="btn-ui btn-sec" type="button" onclick="backToPaint()">
                        🎨 Editar esferas
                    </button>
                    <button class="btn-ui btn-sec" type="button" onclick="undoOrnament()">
                        ↩ Quitar última
                    </button>
                    <button class="btn-ui" type="button" onclick="finishTree()">
                        ✨ Terminar árbol
                    </button>
                    <button class="btn-ui btn-sec" type="button" onclick="takeTreePhoto()">
                        📸 Tomar y guardar foto
                    </button>
                </div>
            </div>

            <div class="guide-box" id="guideBox">
                Dibuja con el dedo o ratón sobre cada una de tus 6 esferas (rayas, puntos, estrellas o lo que quieras) y luego pásalas al árbol.
            </div>

            <div class="photo-preview" id="photoPreview">
                <div style="font-size:12.5px; color:#E8D5AE;">Foto guardada de tu árbol:</div>
                <img id="photoImg" alt="Foto del árbol navideño" />
            </div>

            <div class="finish-card" id="finishCard">
                <h3>HO HO HO</h3>
                <p id="finishSummary">
                    El espíritu navideño llegó a nuestro calendario. Espero lo disfrutes.
                </p>
                <p style="font-style:italic; color:#762D3D; margin-bottom:0;">
                    Puedes tomar y guardar una foto de tu árbol cuando quieras.
                </p>
            </div>
        </div>

        <script>
        // ==========================================
        // 1. TALLER DE PINTURA DE LAS 6 ESFERAS
        // ==========================================
        const paintCanvas = document.getElementById("paintCanvas");
        const pctx = paintCanvas.getContext("2d");

        const DEFAULT_BASES = ["#C9303E", "#D9A438", "#235F82", "#246346", "#8B263E", "#C9303E"];
        const spheres = [];
        let currentSphereIdx = 0;
        let brushColor = "#FFF8E7";
        let brushSize = 6;
        let isPainting = false;
        let lastPaintPos = null;

        function createSphereBuffers() {
            for (let i = 0; i < 6; i++) {
                const off = document.createElement("canvas");
                off.width = 180;
                off.height = 180;
                const octx = off.getContext("2d");
                spheres.push({
                    id: i,
                    baseColor: DEFAULT_BASES[i],
                    canvas: off,
                    ctx: octx,
                    strokes: 0
                });
                paintBaseOnBuffer(i, DEFAULT_BASES[i], true);
            }
        }

        function paintBaseOnBuffer(idx, color, addStarterPattern) {
            const sp = spheres[idx];
            sp.baseColor = color;
            const c = sp.ctx;
            c.clearRect(0, 0, 180, 180);

            const grad = c.createRadialGradient(62, 54, 14, 90, 90, 92);
            grad.addColorStop(0, lightenHex(color, 55));
            grad.addColorStop(0.55, color);
            grad.addColorStop(1, darkenHex(color, 55));
            c.fillStyle = grad;
            c.fillRect(0, 0, 180, 180);

            if (addStarterPattern) {
                c.strokeStyle = "rgba(255, 248, 225, 0.32)";
                c.lineWidth = 3;
                c.beginPath();
                c.arc(90, 90, 56, 0.2, Math.PI - 0.2);
                c.stroke();
            }
        }

        function lightenHex(hex, amt) {
            const num = parseInt(hex.slice(1), 16);
            const r = Math.min(255, (num >> 16) + amt);
            const g = Math.min(255, ((num >> 8) & 0x00FF) + amt);
            const b = Math.min(255, (num & 0x0000FF) + amt);
            return `rgb(${r},${g},${b})`;
        }

        function darkenHex(hex, amt) {
            const num = parseInt(hex.slice(1), 16);
            const r = Math.max(0, (num >> 16) - amt);
            const g = Math.max(0, ((num >> 8) & 0x00FF) - amt);
            const b = Math.max(0, (num & 0x0000FF) - amt);
            return `rgb(${r},${g},${b})`;
        }

        function renderSphereEditor() {
            const sp = spheres[currentSphereIdx];
            pctx.clearRect(0, 0, 180, 180);
            pctx.drawImage(sp.canvas, 0, 0);

            const gloss = pctx.createRadialGradient(60, 50, 4, 64, 54, 42);
            gloss.addColorStop(0, "rgba(255, 255, 255, 0.55)");
            gloss.addColorStop(1, "rgba(255, 255, 255, 0)");
            pctx.fillStyle = gloss;
            pctx.beginPath();
            pctx.arc(64, 54, 42, 0, Math.PI * 2);
            pctx.fill();
        }

        function buildSphereTabs() {
            const box = document.getElementById("sphereTabs");
            box.innerHTML = "";
            for (let i = 0; i < 6; i++) {
                const btn = document.createElement("button");
                btn.type = "button";
                btn.className = "sp-tab" + (i === currentSphereIdx ? " active" : "");
                btn.textContent = `Esfera #${i + 1}`;
                btn.onclick = () => {
                    currentSphereIdx = i;
                    buildSphereTabs();
                    renderSphereEditor();
                    document.getElementById("hudMiddle").innerHTML = `Esfera activa: <b>#${i + 1} de 6</b>`;
                };
                box.appendChild(btn);
            }
        }

        function setSphereBase(col) {
            paintBaseOnBuffer(currentSphereIdx, col, false);
            renderSphereEditor();
        }

        function pickBrush(col, el) {
            brushColor = col;
            document.querySelectorAll(".swatch").forEach(s => s.classList.remove("selected"));
            el.classList.add("selected");
        }

        function toggleBrushSize() {
            if (brushSize === 6) {
                brushSize = 11;
                document.getElementById("sizeBtn").textContent = "Grosor: Grueso";
            } else if (brushSize === 11) {
                brushSize = 3;
                document.getElementById("sizeBtn").textContent = "Grosor: Fino";
            } else {
                brushSize = 6;
                document.getElementById("sizeBtn").textContent = "Grosor: Medio";
            }
        }

        function clearCurrentSphere() {
            paintBaseOnBuffer(currentSphereIdx, spheres[currentSphereIdx].baseColor, false);
            renderSphereEditor();
        }

        function getPaintPos(e) {
            const rect = paintCanvas.getBoundingClientRect();
            return {
                x: (e.clientX - rect.left) * (paintCanvas.width / rect.width),
                y: (e.clientY - rect.top) * (paintCanvas.height / rect.height)
            };
        }

        function drawBrushStroke(p0, p1) {
            const sp = spheres[currentSphereIdx];
            const c = sp.ctx;
            c.save();
            c.strokeStyle = brushColor;
            c.fillStyle = brushColor;
            c.lineWidth = brushSize;
            c.lineCap = "round";
            c.lineJoin = "round";
            c.beginPath();
            c.moveTo(p0.x, p0.y);
            c.lineTo(p1.x, p1.y);
            c.stroke();
            c.restore();
            sp.strokes++;
            renderSphereEditor();
        }

        paintCanvas.addEventListener("pointerdown", (e) => {
            isPainting = true;
            const pos = getPaintPos(e);
            lastPaintPos = pos;
            drawBrushStroke(pos, { x: pos.x + 0.1, y: pos.y + 0.1 });
        });

        paintCanvas.addEventListener("pointermove", (e) => {
            if (!isPainting) return;
            const pos = getPaintPos(e);
            if (lastPaintPos) drawBrushStroke(lastPaintPos, pos);
            lastPaintPos = pos;
        });

        window.addEventListener("pointerup", () => {
            isPainting = false;
            lastPaintPos = null;
        });

        // ==========================================
        // 2. ESCENA DE SALA, ÁRBOL REALISTA Y LUCES LED
        // ==========================================
        const treeCanvas = document.getElementById("treeCanvas");
        const ctx = treeCanvas.getContext("2d");

        let selectedTree = "classic";
        let ledPattern = "wave";
        let ledSpectrum = "warm";
        let ledHz = 1;
        let timeTick = 0;
        let isFinished = false;
        let owlCelebrate = 0;

        const BOX_SLOTS = [
            { idx: 0, x: 468, y: 344 },
            { idx: 1, x: 528, y: 344 },
            { idx: 2, x: 588, y: 344 },
            { idx: 3, x: 468, y: 394 },
            { idx: 4, x: 528, y: 394 },
            { idx: 5, x: 588, y: 394 }
        ];

        let selectedSphereForTree = 0;
        let draggingItem = null;
        let placedOrnaments = [];
        let sparkles = [];

        const GARLAND_BULBS = [
            [-14, -225], [12, -218],
            [-36, -182], [-8, -174], [22, -168], [44, -160],
            [-62, -130], [-30, -122], [4, -114], [38, -106], [68, -98],
            [-86, -74], [-48, -66], [-10, -58], [28, -50], [64, -42], [92, -34],
            [-108, -12], [-66, -4], [-22, 4], [22, 12], [66, 20], [108, 28]
        ];

        function setGuide(msg) {
            document.getElementById("guideBox").textContent = msg;
        }

        function goToTreeRoom() {
            document.getElementById("paintStage").style.display = "none";
            document.getElementById("treeStage").style.display = "block";
            document.getElementById("stepBadge").textContent = "2 · SALA Y ÁRBOL";
            updateTreeHud();
            setGuide("Agarra o toca una de tus 6 esferas pintadas en la caja para colgarla en el árbol, y prueba el controlador LED.");
        }

        function backToPaint() {
            document.getElementById("treeStage").style.display = "none";
            document.getElementById("paintStage").style.display = "block";
            document.getElementById("stepBadge").textContent = "1 · PINTA TUS 6 ESFERAS";
            document.getElementById("hudMiddle").innerHTML = `Esfera activa: <b>#${currentSphereIdx + 1} de 6</b>`;
            document.getElementById("hudRight").textContent = "Diseño personalizado";
            renderSphereEditor();
        }

        function updateTreeHud() {
            document.getElementById("hudMiddle").innerHTML = `Esferas colgadas: <b>${placedOrnaments.length}</b>`;
            document.getElementById("hudRight").innerHTML = `Regalos al pie: <b>${Math.min(4, Math.floor(placedOrnaments.length / 2))}</b>`;
        }

        function selectTree(type) {
            selectedTree = type;
            ["classic", "snowy", "tall"].forEach(k => {
                const el = document.getElementById("pill" + k.charAt(0).toUpperCase() + k.slice(1));
                if (el) el.classList.toggle("active", k === type);
            });
        }

        function setLedPattern(pat) {
            ledPattern = pat;
            ["patWave", "patBinary", "patPulse", "patOff"].forEach(id => {
                document.getElementById(id).classList.remove("active");
            });
            const map = { wave: "patWave", binary: "patBinary", pulse: "patPulse", off: "patOff" };
            document.getElementById(map[pat]).classList.add("active");
            const labels = {
                wave: "ONDA_SUAVE",
                binary: "0101_BINARIO",
                pulse: "SYNC_CLOCK",
                off: "LOW_POWER_OFF"
            };
            document.getElementById("pwmReadout").textContent = labels[pat];
        }

        function toggleLedSpectrum() {
            ledSpectrum = ledSpectrum === "warm" ? "rgb" : "warm";
            document.getElementById("colorModeBtn").textContent =
                ledSpectrum === "warm" ? "ESPECTRO: CÁLIDO" : "ESPECTRO: RGB";
        }

        function cycleLedHz() {
            ledHz = ledHz === 1 ? 2 : ledHz === 2 ? 4 : 1;
            document.getElementById("hzBtn").textContent = `CLK: ${ledHz}Hz`;
        }

        function undoOrnament() {
            if (placedOrnaments.length === 0) return;
            placedOrnaments.pop();
            updateTreeHud();
        }

        function finishTree() {
            isFinished = true;
            if (ledPattern === "off") setLedPattern("wave");
            owlCelebrate = 90;
            document.getElementById("finishSummary").textContent =
                "El espíritu navideño llegó a nuestro calendario. Espero que hayas disfrutado decorar el árbol.";
            document.getElementById("finishCard").classList.add("show");
            setGuide("Puedes tomar y guardar una foto para conservarlo.");
        }

        function takeTreePhoto() {
            const dataUrl = treeCanvas.toDataURL("image/png");
            const img = document.getElementById("photoImg");
            img.src = dataUrl;
            document.getElementById("photoPreview").classList.add("show");

            const link = document.createElement("a");
            link.href = dataUrl;
            link.download = "mi-arbol-dia-15.png";
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);

            setGuide("¡Foto tomada y guardada! También quedó visible aquí abajo.");
        }

        const TREE_CX = 228;
        const TREE_BASE_Y = 382;

        function drawDetailedLivingRoom() {
            const wall = ctx.createLinearGradient(0, 0, 0, 355);
            wall.addColorStop(0, "#1D3429");
            wall.addColorStop(0.65, "#162920");
            wall.addColorStop(1, "#0F1D17");
            ctx.fillStyle = wall;
            ctx.fillRect(0, 0, treeCanvas.width, 355);

            ctx.fillStyle = "#3A2212";
            ctx.fillRect(0, 344, treeCanvas.width, 12);

            const floor = ctx.createLinearGradient(0, 355, 0, treeCanvas.height);
            floor.addColorStop(0, "#4F311D");
            floor.addColorStop(1, "#2A170B");
            ctx.fillStyle = floor;
            ctx.fillRect(0, 355, treeCanvas.width, 95);

            ctx.fillStyle = "rgba(100, 30, 40, 0.78)";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.ellipse(TREE_CX, 396, 152, 26, 0, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            ctx.fillStyle = "#0F2033";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2.5;
            ctx.beginPath();
            ctx.roundRect(30, 36, 108, 134, 12);
            ctx.fill();
            ctx.stroke();

            ctx.fillStyle = "#FFF5D6";
            ctx.beginPath();
            ctx.arc(110, 64, 11, 0, Math.PI * 2);
            ctx.fill();

            ctx.beginPath();
            ctx.moveTo(84, 36); ctx.lineTo(84, 170);
            ctx.moveTo(30, 103); ctx.lineTo(138, 103);
            ctx.stroke();

            const bounce = owlCelebrate > 0 ? Math.sin(owlCelebrate * 0.3) * 4 : Math.sin(timeTick * 0.04) * 1.4;
            ctx.save();
            ctx.translate(545, 224 + bounce);

            ctx.fillStyle = "#4A2C18";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 1.5;
            ctx.beginPath();
            ctx.roundRect(-45, 34, 90, 10, 4);
            ctx.fill();
            ctx.stroke();

            ctx.fillStyle = "#9B7EBD";
            ctx.strokeStyle = "#2B1C3A";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.ellipse(0, 6, 26, 30, 0, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            ctx.fillStyle = "#B82937";
            ctx.beginPath();
            ctx.moveTo(-16, -18);
            ctx.lineTo(4, -40);
            ctx.lineTo(16, -18);
            ctx.closePath();
            ctx.fill();
            ctx.fillStyle = "#FFFDF7";
            ctx.beginPath();
            ctx.arc(4, -41, 4.5, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#F5E8CE";
            ctx.beginPath();
            ctx.ellipse(0, 14, 16, 17, 0, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#FFFDF7";
            ctx.beginPath();
            ctx.arc(-8, -4, 7, 0, Math.PI * 2);
            ctx.arc(8, -4, 7, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#22152E";
            ctx.beginPath();
            ctx.arc(-8, -4, 3.2, 0, Math.PI * 2);
            ctx.arc(8, -4, 3.2, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#F4A236";
            ctx.beginPath();
            ctx.moveTo(0, 0); ctx.lineTo(-4.5, 5); ctx.lineTo(4.5, 5);
            ctx.closePath();
            ctx.fill();
            ctx.restore();
        }

        function drawRealisticPineTree() {
            ctx.save();
            ctx.translate(TREE_CX, TREE_BASE_Y);

            ctx.fillStyle = "#641E28";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.moveTo(-34, -18);
            ctx.lineTo(34, -18);
            ctx.lineTo(27, 14);
            ctx.lineTo(-27, 14);
            ctx.closePath();
            ctx.fill();
            ctx.stroke();

            const trunkGrad = ctx.createLinearGradient(-14, 0, 14, 0);
            trunkGrad.addColorStop(0, "#382112");
            trunkGrad.addColorStop(0.5, "#593620");
            trunkGrad.addColorStop(1, "#2E1A0E");
            ctx.fillStyle = trunkGrad;
            ctx.fillRect(-13, -44, 26, 28);

            const tiers = selectedTree === "tall"
                ? [
                    { y: -36, w: 126, h: 72 },
                    { y: -88, w: 106, h: 68 },
                    { y: -138, w: 84, h: 64 },
                    { y: -186, w: 62, h: 58 },
                    { y: -230, w: 40, h: 52 }
                ]
                : [
                    { y: -32, w: 142, h: 70 },
                    { y: -82, w: 118, h: 66 },
                    { y: -130, w: 94, h: 62 },
                    { y: -176, w: 68, h: 56 },
                    { y: -218, w: 42, h: 50 }
                ];

            for (let t = 0; t < tiers.length; t++) {
                const tier = tiers[t];
                const g = ctx.createLinearGradient(-tier.w, tier.y - tier.h, tier.w * 0.7, tier.y + 8);
                if (selectedTree === "snowy") {
                    g.addColorStop(0, "#2C634B");
                    g.addColorStop(0.6, "#1B4231");
                    g.addColorStop(1, "#0F291E");
                } else {
                    g.addColorStop(0, "#296144");
                    g.addColorStop(0.55, "#19422D");
                    g.addColorStop(1, "#0E291B");
                }

                ctx.fillStyle = g;
                ctx.strokeStyle = "#0A1D13";
                ctx.lineWidth = 1.8;

                ctx.beginPath();
                ctx.moveTo(0, tier.y - tier.h);
                const steps = 6;
                for (let s = 1; s <= steps; s++) {
                    const frac = s / steps;
                    const px = -tier.w * frac;
                    const py = (tier.y - tier.h) + tier.h * frac;
                    ctx.lineTo(px - 6, py);
                    ctx.lineTo(px + 8, py + 5);
                }
                for (let s = steps; s >= 1; s--) {
                    const frac = s / steps;
                    const px = tier.w * frac;
                    const py = (tier.y - tier.h) + tier.h * frac;
                    ctx.lineTo(px - 8, py + 5);
                    ctx.lineTo(px + 6, py);
                }
                ctx.closePath();
                ctx.fill();
                ctx.stroke();

                if (selectedTree === "snowy") {
                    ctx.fillStyle = "rgba(248, 252, 255, 0.82)";
                    ctx.beginPath();
                    ctx.moveTo(0, tier.y - tier.h);
                    ctx.lineTo(-tier.w * 0.46, tier.y - tier.h * 0.45);
                    ctx.quadraticCurveTo(0, tier.y - tier.h * 0.56, tier.w * 0.46, tier.y - tier.h * 0.45);
                    ctx.closePath();
                    ctx.fill();
                }
            }

            ctx.strokeStyle = "rgba(18, 35, 24, 0.85)";
            ctx.lineWidth = 2;
            ctx.beginPath();
            GARLAND_BULBS.forEach(([gx, gy], idx) => {
                if (idx === 0) ctx.moveTo(gx, gy);
                else ctx.lineTo(gx, gy);
            });
            ctx.stroke();

            const rgbCols = ["#FF5E73", "#FFD15C", "#5CE1E6", "#8CF59B"];
            GARLAND_BULBS.forEach(([gx, gy], idx) => {
                let on = false;
                let alpha = 0.2;
                const phase = (timeTick * 0.06 * ledHz) + idx * 0.55;

                if (ledPattern === "wave") {
                    alpha = 0.45 + 0.55 * Math.sin(phase);
                    on = alpha > 0.35;
                } else if (ledPattern === "binary") {
                    const bit = Math.floor(timeTick * 0.04 * ledHz + idx) % 2;
                    on = bit === 1;
                    alpha = on ? 1 : 0.15;
                } else if (ledPattern === "pulse") {
                    alpha = 0.3 + 0.7 * Math.abs(Math.sin(timeTick * 0.045 * ledHz));
                    on = true;
                } else {
                    on = false;
                    alpha = 0.18;
                }

                const bulbCol = ledSpectrum === "warm"
                    ? (idx % 2 === 0 ? "#FFE28A" : "#FFC847")
                    : rgbCols[idx % rgbCols.length];

                ctx.save();
                ctx.globalAlpha = alpha;
                ctx.fillStyle = on ? bulbCol : "#3D4F45";
                if (on) {
                    ctx.shadowColor = bulbCol;
                    ctx.shadowBlur = 12;
                }
                ctx.beginPath();
                ctx.arc(gx, gy, 4.6, 0, Math.PI * 2);
                ctx.fill();
                ctx.restore();
            });

            const topTier = tiers[tiers.length - 1];
            const starY = topTier.y - topTier.h - 10;
            drawStar(0, starY, 16, isFinished ? 1.15 : 1);

            ctx.restore();
        }

        function drawStar(cx, cy, r, scale = 1) {
            ctx.save();
            ctx.translate(cx, cy);
            ctx.scale(scale, scale);
            ctx.fillStyle = "#F7D36B";
            ctx.strokeStyle = "#8C6218";
            ctx.lineWidth = 1.5;
            if (ledPattern !== "off") {
                ctx.shadowColor = "#FFE484";
                ctx.shadowBlur = 14;
            }
            ctx.beginPath();
            for (let i = 0; i < 10; i++) {
                const rad = i % 2 === 0 ? r : r * 0.45;
                const ang = (i * Math.PI) / 5 - Math.PI / 2;
                const x = Math.cos(ang) * rad;
                const y = Math.sin(ang) * rad;
                if (i === 0) ctx.moveTo(x, y);
                else ctx.lineTo(x, y);
            }
            ctx.closePath();
            ctx.fill();
            ctx.stroke();
            ctx.restore();
        }

        function drawGiftsUnderTree() {
            const giftCount = Math.min(4, Math.floor(placedOrnaments.length / 2));
            const gifts = [
                { x: 118, y: 374, w: 34, h: 26, box: "#9E2434", rib: "#F7D36B" },
                { x: 158, y: 380, w: 28, h: 22, box: "#235F82", rib: "#FFF5DC" },
                { x: 274, y: 378, w: 32, h: 24, box: "#D9A438", rib: "#641E28" },
                { x: 312, y: 373, w: 36, h: 28, box: "#246346", rib: "#F7D36B" }
            ];
            for (let i = 0; i < giftCount; i++) {
                const g = gifts[i];
                ctx.fillStyle = g.box;
                ctx.strokeStyle = "#1B110B";
                ctx.lineWidth = 1.5;
                ctx.beginPath();
                ctx.roundRect(g.x, g.y, g.w, g.h, 4);
                ctx.fill();
                ctx.stroke();

                ctx.fillStyle = g.rib;
                ctx.fillRect(g.x + g.w / 2 - 2.5, g.y, 5, g.h);
                ctx.fillRect(g.x, g.y + g.h / 2 - 2.5, g.w, 5);
            }
        }

        function drawCustomSphere(x, y, sphereIdx, radius, swingAngle = 0) {
            const sp = spheres[sphereIdx];
            if (!sp) return;

            ctx.save();
            ctx.translate(x, y);
            ctx.rotate(swingAngle);

            ctx.strokeStyle = "#E8D5AE";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.arc(0, -radius - 3, 3.5, 0, Math.PI * 2);
            ctx.stroke();

            ctx.beginPath();
            ctx.arc(0, 0, radius, 0, Math.PI * 2);
            ctx.clip();

            ctx.drawImage(sp.canvas, -radius, -radius, radius * 2, radius * 2);

            const gloss = ctx.createRadialGradient(-radius * 0.35, -radius * 0.35, 2, -radius * 0.3, -radius * 0.3, radius * 0.7);
            gloss.addColorStop(0, "rgba(255, 255, 255, 0.5)");
            gloss.addColorStop(1, "rgba(255, 255, 255, 0)");
            ctx.fillStyle = gloss;
            ctx.beginPath();
            ctx.arc(0, 0, radius, 0, Math.PI * 2);
            ctx.fill();

            ctx.restore();

            ctx.save();
            ctx.translate(x, y);
            ctx.strokeStyle = "rgba(25, 16, 10, 0.65)";
            ctx.lineWidth = 1.4;
            ctx.beginPath();
            ctx.arc(0, 0, radius, 0, Math.PI * 2);
            ctx.stroke();
            ctx.restore();
        }

        function drawCustomSphereBox() {
            ctx.save();
            ctx.fillStyle = "#5C371E";
            ctx.strokeStyle = "#C9A96A";
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.roundRect(422, 294, 224, 134, 13);
            ctx.fill();
            ctx.stroke();

            ctx.fillStyle = "#29160B";
            ctx.beginPath();
            ctx.roundRect(430, 314, 208, 106, 9);
            ctx.fill();

            ctx.fillStyle = "#E8D5AE";
            ctx.font = "bold 11px Georgia, serif";
            ctx.textAlign = "center";
            ctx.fillText("TUS 6 ESFERAS PINTADAS", 534, 308);

            for (const slot of BOX_SLOTS) {
                if (selectedSphereForTree === slot.idx) {
                    ctx.strokeStyle = "#F7D36B";
                    ctx.lineWidth = 2;
                    ctx.beginPath();
                    ctx.arc(slot.x, slot.y, 19, 0, Math.PI * 2);
                    ctx.stroke();
                }
                drawCustomSphere(slot.x, slot.y, slot.idx, 15, 0);
            }
            ctx.restore();
        }

        function getTreePos(e) {
            const rect = treeCanvas.getBoundingClientRect();
            return {
                x: (e.clientX - rect.left) * (treeCanvas.width / rect.width),
                y: (e.clientY - rect.top) * (treeCanvas.height / rect.height)
            };
        }

        function spawnSparkles(x, y) {
            for (let i = 0; i < 8; i++) {
                const ang = (Math.PI * 2 * i) / 8;
                sparkles.push({
                    x,
                    y,
                    vx: Math.cos(ang) * 1.4,
                    vy: Math.sin(ang) * 1.4,
                    life: 26
                });
            }
        }

        treeCanvas.addEventListener("pointerdown", (e) => {
            const pos = getTreePos(e);

            for (const slot of BOX_SLOTS) {
                if (Math.hypot(pos.x - slot.x, pos.y - slot.y) <= 21) {
                    selectedSphereForTree = slot.idx;
                    draggingItem = { sphereIdx: slot.idx, x: pos.x, y: pos.y };
                    setGuide(`Agarraste tu Esfera #${slot.idx + 1}. Arrástrala hacia una rama del árbol.`);
                    return;
                }
            }

            for (let i = placedOrnaments.length - 1; i >= 0; i--) {
                const item = placedOrnaments[i];
                if (Math.hypot(pos.x - item.x, pos.y - item.y) <= 17) {
                    placedOrnaments.splice(i, 1);
                    draggingItem = { sphereIdx: item.sphereIdx, x: pos.x, y: pos.y };
                    updateTreeHud();
                    return;
                }
            }

            if (pos.x > 85 && pos.x < 375 && pos.y > 105 && pos.y < 368) {
                placedOrnaments.push({
                    sphereIdx: selectedSphereForTree,
                    x: pos.x,
                    y: pos.y,
                    phase: Math.random() * Math.PI * 2
                });
                spawnSparkles(pos.x, pos.y);
                owlCelebrate = 35;
                updateTreeHud();
            }
        });

        treeCanvas.addEventListener("pointermove", (e) => {
            if (!draggingItem) return;
            const pos = getTreePos(e);
            draggingItem.x = pos.x;
            draggingItem.y = pos.y;
        });

        window.addEventListener("pointerup", () => {
            if (draggingItem) {
                if (draggingItem.x > 80 && draggingItem.x < 380 && draggingItem.y > 100 && draggingItem.y < 372) {
                    placedOrnaments.push({
                        sphereIdx: draggingItem.sphereIdx,
                        x: draggingItem.x,
                        y: draggingItem.y,
                        phase: Math.random() * Math.PI * 2
                    });
                    spawnSparkles(draggingItem.x, draggingItem.y);
                    owlCelebrate = 35;
                    updateTreeHud();
                }
                draggingItem = null;
            }
        });

        function renderTreeLoop() {
            timeTick++;
            if (owlCelebrate > 0) owlCelebrate--;

            if (document.getElementById("treeStage").style.display === "block") {
                ctx.clearRect(0, 0, treeCanvas.width, treeCanvas.height);
                drawDetailedLivingRoom();
                drawRealisticPineTree();
                drawGiftsUnderTree();
                drawCustomSphereBox();

                for (const item of placedOrnaments) {
                    const swing = Math.sin(timeTick * 0.045 + item.phase) * 0.09;
                    drawCustomSphere(item.x, item.y, item.sphereIdx, 13.5, swing);
                }

                for (let i = sparkles.length - 1; i >= 0; i--) {
                    const s = sparkles[i];
                    s.x += s.vx;
                    s.y += s.vy;
                    s.life--;
                    if (s.life <= 0) {
                        sparkles.splice(i, 1);
                        continue;
                    }
                    ctx.fillStyle = `rgba(255, 232, 133, ${(s.life / 26).toFixed(2)})`;
                    ctx.beginPath();
                    ctx.arc(s.x, s.y, 2.5, 0, Math.PI * 2);
                    ctx.fill();
                }

                if (draggingItem) {
                    drawCustomSphere(draggingItem.x, draggingItem.y, draggingItem.sphereIdx, 16, 0);
                }
            }

            requestAnimationFrame(renderTreeLoop);
        }

        createSphereBuffers();
        buildSphereTabs();
        renderSphereEditor();
        renderTreeLoop();
        </script>
        </body>
        </html>
        """

        st.components.v1.html(html_dia15, height=960, scrolling=False)

# =========================
    # =========================
    # DÍA 16 - ROMPECABEZAS DE 100 PIEZAS (10x10) CON ESCALA EXACTA Y ENCAJE CÓMODO
    # =========================
    elif dia == 16:

        import base64
        from pathlib import Path

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:2px;">
            DÍA 16: ROMPECABEZAS DE 100 PIEZAS
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Arma las 100 piezas con forma de rompecabezas del buhito y el zorrito y guarda tu foto al terminarlo.
        </p>
        """, unsafe_allow_html=True)

        b64_image_1 = ""
        for candidate in (Path("image_1.webp"), Path("static/image_1.webp"), Path("assets/image_1.webp")):
            if candidate.exists():
                b64_image_1 = base64.b64encode(candidate.read_bytes()).decode("utf-8")
                break

        html_dia16 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: transparent;
                color: #F1E8D5;
                font-family: Georgia, serif;
                text-align: center;
                user-select: none;
            }

            .wrap {
                width: 100%;
                max-width: 740px;
                margin: 0 auto;
                padding: 2px 6px 10px;
            }

            .hud {
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 6px;
                background: linear-gradient(145deg, #20392D, #142A21);
                border: 2px solid #C9A96A;
                border-radius: 12px;
                padding: 7px 12px;
                margin-bottom: 8px;
                font-size: 12.5px;
                color: #E8D5AE;
            }

            .step-badge {
                background: #641E28;
                color: #F5E8D3;
                border: 1px solid #C9A96A;
                border-radius: 999px;
                padding: 3px 10px;
                font-size: 11px;
                font-weight: bold;
                letter-spacing: 0.4px;
            }

            .layout-row {
                display: flex;
                flex-direction: row;
                align-items: flex-start;
                justify-content: center;
                gap: 10px;
                width: 100%;
            }

            .left-tray {
                flex: 0 0 210px;
                width: 210px;
                background: linear-gradient(155deg, #1E362B, #13251D);
                border: 2px solid #C9A96A;
                border-radius: 14px;
                padding: 8px;
                text-align: left;
            }

            .tray-head {
                display: flex;
                justify-content: space-between;
                align-items: center;
                font-size: 12px;
                font-weight: bold;
                color: #E8D5AE;
                margin-bottom: 6px;
            }

            .filter-bar {
                display: flex;
                gap: 4px;
                margin-bottom: 7px;
            }

            .flt-btn {
                flex: 1;
                background: #142A21;
                color: #E8D5AE;
                border: 1px solid #806039;
                border-radius: 6px;
                padding: 3px 4px;
                font-family: Georgia, serif;
                font-size: 10.5px;
                cursor: pointer;
            }

            .flt-btn.active {
                background: #641E28;
                color: #FFF6E0;
                border-color: #C9A96A;
                font-weight: bold;
            }

            .pieces-scroll {
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 4px;
                max-height: 392px;
                overflow-y: auto;
                padding-right: 2px;
            }

            .pieces-scroll::-webkit-scrollbar {
                width: 5px;
            }

            .pieces-scroll::-webkit-scrollbar-thumb {
                background: #806039;
                border-radius: 999px;
            }

            .mini-card {
                background: #101E17;
                border: 1px solid #5B4528;
                border-radius: 6px;
                padding: 2px;
                cursor: grab;
                transition: transform 0.1s ease, border-color 0.12s ease;
            }

            .mini-card:hover {
                border-color: #F7D36B;
                transform: scale(1.06);
            }

            .mini-card canvas {
                display: block;
                width: 100%;
                height: auto;
                pointer-events: none;
            }

            .right-board {
                flex: 0 0 auto;
            }

            .board-frame {
                display: inline-block;
                border: 2.5px solid #C9A96A;
                border-radius: 15px;
                overflow: hidden;
                background: #12211A;
                box-shadow: 0 10px 24px rgba(0, 0, 0, 0.42);
            }

            #boardCanvas {
                display: block;
                width: 420px;
                height: 420px;
                max-width: 100%;
            }

            .action-bar {
                margin-top: 8px;
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 7px;
            }

            .btn-ui {
                background: #641E28;
                color: #F5E8D3;
                border: 1.5px solid #C9A96A;
                border-radius: 10px;
                padding: 8px 13px;
                font-family: Georgia, serif;
                font-size: 12.5px;
                font-weight: bold;
                cursor: pointer;
                transition: background 0.15s ease, transform 0.1s ease;
            }

            .btn-ui:hover {
                background: #842D38;
                transform: translateY(-1px);
            }

            .btn-sec {
                background: #20392D;
                color: #F1E8D5;
            }

            .btn-sec:hover {
                background: #2F5342;
            }

            .guide-box {
                margin-top: 8px;
                background: #20392D;
                border: 1.5px solid #C9A96A;
                border-radius: 11px;
                padding: 7px 12px;
                font-size: 13px;
                line-height: 1.4;
                color: #F1E8D5;
            }

            .photo-preview {
                display: none;
                margin-top: 9px;
                background: #182C23;
                border: 1.5px solid #C9A96A;
                border-radius: 13px;
                padding: 9px;
            }

            .photo-preview.show {
                display: block;
            }

            .photo-preview img {
                max-width: 240px;
                width: 100%;
                border-radius: 10px;
                border: 1.5px solid #C9A96A;
                display: block;
                margin: 6px auto 2px;
            }

            .finish-card {
                display: none;
                margin-top: 9px;
                background: linear-gradient(155deg, #FFFDF7, #F5E8CE);
                color: #20392D;
                border: 2px solid #C9A96A;
                border-radius: 14px;
                padding: 14px;
                box-shadow: 0 10px 22px rgba(0, 0, 0, 0.35);
            }

            .finish-card.show {
                display: block;
            }

            .finish-card h3 {
                margin: 2px 0 5px;
                color: #641E28;
                font-size: 18px;
            }

            .finish-card p {
                margin: 0 0 5px;
                color: #20392D;
                font-size: 13.5px;
                line-height: 1.45;
            }
        </style>
        </head>
        <body>
        <div class="wrap">
            <div class="hud">
                <span class="step-badge">10×10 · 100 PIEZAS</span>
                <span id="hudPlaced">Colocadas: <b>0 / 100</b></span>
                <span id="hudTime">Tiempo: <b>0:00</b></span>
            </div>

            <div class="layout-row">
                <aside class="left-tray">
                    <div class="tray-head">
                        <span>Piezas</span>
                        <span id="hudFree" style="color:#F7D36B; font-size:11px;">100 libres</span>
                    </div>
                    <div class="filter-bar">
                        <button class="flt-btn active" type="button" id="fltAll" onclick="setFilter('all')">Todas</button>
                        <button class="flt-btn" type="button" id="fltEdge" onclick="setFilter('edge')">Bordes</button>
                        <button class="flt-btn" type="button" id="fltMid" onclick="setFilter('mid')">Centro</button>
                    </div>
                    <div class="pieces-scroll" id="piecesScroll"></div>
                </aside>

                <div class="right-board">
                    <div class="board-frame">
                        <canvas id="boardCanvas" width="420" height="420"></canvas>
                    </div>
                </div>
            </div>

            <div class="action-bar">
                <button class="btn-ui btn-sec" type="button" onclick="toggleGuide()">
                    💡 Guía tenue
                </button>
                <button class="btn-ui btn-sec" type="button" onclick="resetPuzzle()">
                    ↻ Mezclar de nuevo
                </button>
                <button class="btn-ui" type="button" onclick="savePhoto()">
                    📸 Tomar y guardar foto
                </button>
            </div>

            <div class="guide-box" id="guideBox">
                Arrastra una pieza de la izquierda hacia su casilla en el tablero. Clic derecho en una pieza colocada la regresa a la lista.
            </div>

            <div class="photo-preview" id="photoPreview">
                <div style="font-size:12px; color:#E8D5AE;">Foto guardada de tu rompecabezas:</div>
                <img id="photoImg" alt="Foto del rompecabezas del Día 16" />
            </div>

            <div class="finish-card" id="finishCard">
                <h3>¡Rompecabezas completado!</h3>
                <p id="finishText">
                    Armaste las 100 piezas del buhito y el zorrito en su rincón invernal.
                </p>
                <p style="font-style:italic; color:#762D3D; margin-bottom:0;">
                    Guarda tu foto cuando quieras para tener el recuerdo del Día 16.
                </p>
            </div>
        </div>

        <script>
        const EMBEDDED_B64 = "__B64_IMAGE_1__";
        const boardCanvas = document.getElementById("boardCanvas");
        const ctx = boardCanvas.getContext("2d");

        const GRID = 10;
        const TOTAL = GRID * GRID;
        const TAB = 7;
        const PAD = TAB + 2;
        const BOARD_PX = 420;
        const CELL = (BOARD_PX - PAD * 2) / GRID; // 40.2px exactos
        const STEP = Math.ceil(CELL + PAD * 2);

        const artCanvas = document.createElement("canvas");
        artCanvas.width = BOARD_PX;
        artCanvas.height = BOARD_PX;
        const actx = artCanvas.getContext("2d");

        let hEdges = [];
        let vEdges = [];

        function generateEdges() {
            hEdges = Array.from({ length: GRID + 1 }, (_, r) =>
                Array.from({ length: GRID }, (_, c) => {
                    if (r === 0 || r === GRID) return 0;
                    return ((r * 7 + c * 13) % 2 === 0) ? 1 : -1;
                })
            );
            vEdges = Array.from({ length: GRID }, (_, r) =>
                Array.from({ length: GRID + 1 }, (_, c) => {
                    if (c === 0 || c === GRID) return 0;
                    return ((r * 11 + c * 5) % 2 === 0) ? -1 : 1;
                })
            );
        }

        function createJigsawPath(row, col) {
            const p = new Path2D();
            const x0 = PAD;
            const y0 = PAD;
            const x1 = x0 + CELL;
            const y1 = y0 + CELL;

            const top = -hEdges[row][col];
            const bottom = hEdges[row + 1][col];
            const left = -vEdges[row][col];
            const right = vEdges[row][col + 1];

            p.moveTo(x0, y0);

            if (top !== 0) {
                const dir = top;
                const mx = x0 + CELL * 0.5;
                p.lineTo(mx - TAB * 0.8, y0);
                p.bezierCurveTo(mx - TAB * 0.9, y0 + dir * TAB * 1.1, mx + TAB * 0.9, y0 + dir * TAB * 1.1, mx + TAB * 0.8, y0);
            }
            p.lineTo(x1, y0);

            if (right !== 0) {
                const dir = right;
                const my = y0 + CELL * 0.5;
                p.lineTo(x1, my - TAB * 0.8);
                p.bezierCurveTo(x1 + dir * TAB * 1.1, my - TAB * 0.9, x1 + dir * TAB * 1.1, my + TAB * 0.9, x1, my + TAB * 0.8);
            }
            p.lineTo(x1, y1);

            if (bottom !== 0) {
                const dir = bottom;
                const mx = x0 + CELL * 0.5;
                p.lineTo(mx + TAB * 0.8, y1);
                p.bezierCurveTo(mx + TAB * 0.9, y1 + dir * TAB * 1.1, mx - TAB * 0.9, y1 + dir * TAB * 1.1, mx - TAB * 0.8, y1);
            }
            p.lineTo(x0, y1);

            if (left !== 0) {
                const dir = left;
                const my = y0 + CELL * 0.5;
                p.lineTo(x0, my + TAB * 0.8);
                p.bezierCurveTo(x0 + dir * TAB * 1.1, my + TAB * 0.9, x0 + dir * TAB * 1.1, my - TAB * 0.9, x0, my - TAB * 0.8);
            }
            p.closePath();
            return p;
        }

        const pieces = [];
        let placedCount = 0;
        let filterMode = "all";
        let showGuide = true;
        let dragging = null;
        let nearTarget = false;
        let sparkles = [];
        let startTs = Date.now();
        let completed = false;

        function setGuide(txt) {
            document.getElementById("guideBox").textContent = txt;
        }

        function updateHud() {
            const free = pieces.filter(p => !p.placed).length;
            document.getElementById("hudPlaced").innerHTML = `Colocadas: <b>${placedCount} / ${TOTAL}</b>`;
            document.getElementById("hudFree").textContent = `${free} libres`;
        }

        function fmtTime(sec) {
            const m = Math.floor(sec / 60);
            const s = sec % 60;
            return `${m}:${String(s).padStart(2, "0")}`;
        }

        setInterval(() => {
            if (!completed) {
                const sec = Math.floor((Date.now() - startTs) / 1000);
                document.getElementById("hudTime").innerHTML = `Tiempo: <b>${fmtTime(sec)}</b>`;
            }
        }, 1000);

        function buildPieces() {
            generateEdges();
            pieces.length = 0;

            const ids = Array.from({ length: TOTAL }, (_, i) => i);
            for (let i = ids.length - 1; i > 0; i--) {
                const j = Math.floor(Math.random() * (i + 1));
                [ids[i], ids[j]] = [ids[j], ids[i]];
            }

            for (const id of ids) {
                const col = id % GRID;
                const row = Math.floor(id / GRID);
                const path = createJigsawPath(row, col);

                const pCan = document.createElement("canvas");
                pCan.width = STEP;
                pCan.height = STEP;
                const pctx = pCan.getContext("2d");

                pctx.save();
                pctx.clip(path);
                const srcX = PAD - col * CELL;
                const srcY = PAD - row * CELL;
                pctx.drawImage(artCanvas, srcX, srcY);

                pctx.strokeStyle = "rgba(255, 248, 224, 0.35)";
                pctx.lineWidth = 2;
                pctx.stroke(path);
                pctx.restore();

                pctx.strokeStyle = "rgba(22, 14, 9, 0.72)";
                pctx.lineWidth = 1.25;
                pctx.stroke(path);

                const isEdge = row === 0 || row === GRID - 1 || col === 0 || col === GRID - 1;
                pieces.push({
                    id,
                    row,
                    col,
                    isEdge,
                    targetX: PAD + col * CELL,
                    targetY: PAD + row * CELL,
                    x: 0,
                    y: 0,
                    placed: false,
                    canvas: pCan
                });
            }
        }

        function setFilter(mode) {
            filterMode = mode;
            ["fltAll", "fltEdge", "fltMid"].forEach(id => {
                document.getElementById(id).classList.remove("active");
            });
            const map = { all: "fltAll", edge: "fltEdge", mid: "fltMid" };
            document.getElementById(map[mode]).classList.add("active");
            renderTray();
        }

        function renderTray() {
            const box = document.getElementById("piecesScroll");
            box.innerHTML = "";
            const list = pieces.filter(p => {
                if (p.placed) return false;
                if (filterMode === "edge") return p.isEdge;
                if (filterMode === "mid") return !p.isEdge;
                return true;
            });

            for (const p of list) {
                const card = document.createElement("div");
                card.className = "mini-card";
                card.title = `Pieza #${p.id + 1}`;
                const c = document.createElement("canvas");
                c.width = STEP;
                c.height = STEP;
                c.getContext("2d").drawImage(p.canvas, 0, 0);
                card.appendChild(c);

                card.addEventListener("pointerdown", (e) => {
                    e.preventDefault();
                    const rect = boardCanvas.getBoundingClientRect();
                    const scaleX = BOARD_PX / (rect.width || BOARD_PX);
                    const scaleY = BOARD_PX / (rect.height || BOARD_PX);
                    const bx = (rect.width > 0 && e.clientX >= rect.left && e.clientX <= rect.right)
                        ? (e.clientX - rect.left) * scaleX
                        : BOARD_PX * 0.5;
                    const by = (rect.height > 0 && e.clientY >= rect.top && e.clientY <= rect.bottom)
                        ? (e.clientY - rect.top) * scaleY
                        : BOARD_PX * 0.5;
                    dragging = p;
                    p.x = bx - STEP / 2;
                    p.y = by - STEP / 2;
                    checkNearTarget();
                });

                box.appendChild(card);
            }
        }

        function toggleGuide() {
            showGuide = !showGuide;
            setGuide(showGuide ? "Guía tenue visible." : "Guía tenue oculta.");
        }

        function resetPuzzle() {
            placedCount = 0;
            completed = false;
            dragging = null;
            nearTarget = false;
            sparkles = [];
            startTs = Date.now();
            document.getElementById("finishCard").classList.remove("show");
            document.getElementById("photoPreview").classList.remove("show");
            buildPieces();
            renderTray();
            updateHud();
            setGuide("Piezas mezcladas nuevamente. ¡A armarlo!");
        }

        function spawnSparkles(x, y) {
            for (let i = 0; i < 8; i++) {
                const a = (Math.PI * 2 * i) / 8;
                sparkles.push({ x, y, vx: Math.cos(a) * 1.5, vy: Math.sin(a) * 1.5, life: 18 });
            }
        }

        function getBoardCoords(e) {
            const rect = boardCanvas.getBoundingClientRect();
            return {
                x: (e.clientX - rect.left) * (BOARD_PX / rect.width),
                y: (e.clientY - rect.top) * (BOARD_PX / rect.height)
            };
        }

        function checkNearTarget() {
            if (!dragging) {
                nearTarget = false;
                return;
            }
            const pieceLeft = dragging.x + PAD;
            const pieceTop = dragging.y + PAD;
            const dist = Math.hypot(pieceLeft - dragging.targetX, pieceTop - dragging.targetY);
            nearTarget = dist <= CELL * 0.85;
        }

        boardCanvas.addEventListener("pointerdown", (e) => {
            if (completed) return;
            const pos = getBoardCoords(e);

            if (e.button === 2) {
                for (const p of pieces) {
                    if (p.placed && pos.x >= p.targetX && pos.x <= p.targetX + CELL && pos.y >= p.targetY && pos.y <= p.targetY + CELL) {
                        p.placed = false;
                        placedCount = Math.max(0, placedCount - 1);
                        renderTray();
                        updateHud();
                        return;
                    }
                }
                return;
            }

            for (const p of pieces) {
                if (p.placed && pos.x >= p.targetX && pos.x <= p.targetX + CELL && pos.y >= p.targetY && pos.y <= p.targetY + CELL) {
                    p.placed = false;
                    placedCount = Math.max(0, placedCount - 1);
                    p.x = pos.x - STEP / 2;
                    p.y = pos.y - STEP / 2;
                    dragging = p;
                    checkNearTarget();
                    renderTray();
                    updateHud();
                    return;
                }
            }
        });

        boardCanvas.addEventListener("contextmenu", (e) => e.preventDefault());

        window.addEventListener("pointermove", (e) => {
            if (!dragging) return;
            const rect = boardCanvas.getBoundingClientRect();
            if (rect.width === 0) return;
            const x = (e.clientX - rect.left) * (BOARD_PX / rect.width);
            const y = (e.clientY - rect.top) * (BOARD_PX / rect.height);
            dragging.x = x - STEP / 2;
            dragging.y = y - STEP / 2;
            checkNearTarget();
        });

        window.addEventListener("pointerup", (e) => {
            if (!dragging) return;
            const p = dragging;
            dragging = null;
            nearTarget = false;

            const rect = boardCanvas.getBoundingClientRect();
            const inside = e.clientX >= rect.left && e.clientX <= rect.right && e.clientY >= rect.top && e.clientY <= rect.bottom;
            if (!inside) {
                renderTray();
                return;
            }

            const pieceLeft = p.x + PAD;
            const pieceTop = p.y + PAD;
            const dist = Math.hypot(pieceLeft - p.targetX, pieceTop - p.targetY);

            if (dist <= CELL * 0.85) {
                p.placed = true;
                placedCount++;
                spawnSparkles(p.targetX + CELL / 2, p.targetY + CELL / 2);
                renderTray();
                updateHud();

                if (placedCount === TOTAL && !completed) {
                    completed = true;
                    const sec = Math.floor((Date.now() - startTs) / 1000);
                    document.getElementById("finishText").textContent =
                        `Completaste las 100 piezas del buhito y el zorrito en ${fmtTime(sec)}.`;
                    document.getElementById("finishCard").classList.add("show");
                    setGuide("¡Completaste las 100 piezas! Puedes tomar y guardar una foto.");
                }
            } else {
                renderTray();
            }
        });

        function savePhoto() {
            const dataUrl = boardCanvas.toDataURL("image/png");
            const imgEl = document.getElementById("photoImg");
            imgEl.src = dataUrl;
            document.getElementById("photoPreview").classList.add("show");

            const a = document.createElement("a");
            a.href = dataUrl;
            a.download = "mi-rompecabezas-100-dia-16.png";
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);

            setGuide("¡Foto tomada y guardada! También quedó visible aquí abajo.");
        }

        function drawBoard() {
            ctx.clearRect(0, 0, BOARD_PX, BOARD_PX);

            if (showGuide && !completed) {
                ctx.save();
                ctx.globalAlpha = 0.22;
                ctx.drawImage(artCanvas, 0, 0);
                ctx.restore();
            } else if (completed) {
                ctx.drawImage(artCanvas, 0, 0);
            }

            if (!completed) {
                ctx.strokeStyle = "rgba(232, 213, 174, 0.26)";
                ctx.lineWidth = 1;
                for (let r = 0; r < GRID; r++) {
                    for (let c = 0; c < GRID; c++) {
                        ctx.save();
                        ctx.translate(PAD + c * CELL - PAD, PAD + r * CELL - PAD);
                        ctx.stroke(createJigsawPath(r, c));
                        ctx.restore();
                    }
                }
            }

            if (dragging && nearTarget) {
                ctx.save();
                ctx.translate(dragging.targetX - PAD, dragging.targetY - PAD);
                ctx.fillStyle = "rgba(247, 211, 107, 0.28)";
                ctx.strokeStyle = "#F7D36B";
                ctx.lineWidth = 2;
                const tp = createJigsawPath(dragging.row, dragging.col);
                ctx.fill(tp);
                ctx.stroke(tp);
                ctx.restore();
            }

            for (const p of pieces) {
                if (p.placed) {
                    ctx.drawImage(p.canvas, p.targetX - PAD, p.targetY - PAD);
                }
            }

            if (dragging) {
                ctx.save();
                ctx.shadowColor = "rgba(0, 0, 0, 0.55)";
                ctx.shadowBlur = 10;
                ctx.drawImage(dragging.canvas, dragging.x, dragging.y);
                ctx.restore();
            }

            for (let i = sparkles.length - 1; i >= 0; i--) {
                const s = sparkles[i];
                s.x += s.vx;
                s.y += s.vy;
                s.life--;
                if (s.life <= 0) {
                    sparkles.splice(i, 1);
                    continue;
                }
                ctx.fillStyle = `rgba(255, 232, 133, ${(s.life / 18).toFixed(2)})`;
                ctx.beginPath();
                ctx.arc(s.x, s.y, 2.5, 0, Math.PI * 2);
                ctx.fill();
            }

            requestAnimationFrame(drawBoard);
        }

        const img = new Image();
        img.onload = () => {
            actx.drawImage(img, PAD, PAD, BOARD_PX - PAD * 2, BOARD_PX - PAD * 2);
            buildPieces();
            renderTray();
            updateHud();
            drawBoard();
        };
        img.onerror = () => {
            actx.fillStyle = "#1E362B";
            actx.fillRect(0, 0, BOARD_PX, BOARD_PX);
            buildPieces();
            renderTray();
            updateHud();
            drawBoard();
        };

        if (EMBEDDED_B64) {
            img.src = "data:image/webp;base64," + EMBEDDED_B64;
        } else {
            img.src = "image_1.webp";
        }
        </script>
        </body>
        </html>
        """.replace("__B64_IMAGE_1__", b64_image_1)

        st.components.v1.html(html_dia16, height=720, scrolling=False)


# =========================
    # =========================
    # DÍA 17 - ESCAPE ROOM EN LA CABAÑA CON PISTAS Y CERRADURA (imagen_17)
    # =========================
    elif dia == 17:

        import base64
        from pathlib import Path

        st.markdown("""
        <h2 style="text-align:center; color:#E8D5AE; font-family:Georgia,serif; letter-spacing:2px;">
            DÍA 17: EL ENIGMA DE LA CABAÑA
        </h2>
        <p style="text-align:center; color:#F1E8D5; line-height:1.6;">
            Lee las pistas de la habitación, encuentra la llave, descifra la cerradura del cofre y enciende la lámpara.
        </p>
        """, unsafe_allow_html=True)

        b64_imagen_17 = ""
        mime_imagen_17 = "image/webp"
        candidates = [
            Path("imagen_17.webp"), Path("imagen_17.png"), Path("imagen_17.jpg"), Path("imagen_17"),
            Path("static/imagen_17.webp"), Path("static/imagen_17.png"), Path("static/imagen_17.jpg"),
            Path("assets/imagen_17.webp"), Path("assets/imagen_17.png"), Path("assets/imagen_17.jpg"),
        ]
        for cand in candidates:
            if cand.exists() and cand.is_file():
                b64_imagen_17 = base64.b64encode(cand.read_bytes()).decode("utf-8")
                ext = cand.suffix.lower()
                if ext == ".png":
                    mime_imagen_17 = "image/png"
                elif ext in (".jpg", ".jpeg"):
                    mime_imagen_17 = "image/jpeg"
                else:
                    mime_imagen_17 = "image/webp"
                break

        html_dia17 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: transparent;
                color: #F1E8D5;
                font-family: Georgia, serif;
                text-align: center;
                user-select: none;
            }

            .wrap {
                width: 100%;
                max-width: 820px;
                margin: 0 auto;
                padding: 4px 6px 14px;
            }

            .hud {
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 8px;
                background: linear-gradient(145deg, #20392D, #142A21);
                border: 2px solid #C9A96A;
                border-radius: 12px;
                padding: 8px 14px;
                margin-bottom: 8px;
                font-size: 13px;
                color: #E8D5AE;
            }

            .badge-17 {
                background: #641E28;
                color: #F5E8D3;
                border: 1px solid #C9A96A;
                border-radius: 999px;
                padding: 3px 11px;
                font-size: 11.5px;
                font-weight: bold;
                letter-spacing: 0.4px;
            }

            .scene-frame {
                position: relative;
                border: 2.5px solid #C9A96A;
                border-radius: 16px;
                overflow: hidden;
                background: #12211A;
                box-shadow: 0 12px 28px rgba(0, 0, 0, 0.48);
            }

            #cabinCanvas {
                display: block;
                width: 100%;
                height: auto;
                cursor: pointer;
            }

            .lock-modal {
                display: none;
                margin-top: 8px;
                background: linear-gradient(155deg, #241911, #18110C);
                border: 2px solid #C9A96A;
                border-radius: 13px;
                padding: 12px 14px;
            }

            .lock-modal.show {
                display: block;
            }

            .lock-title {
                font-size: 13.5px;
                color: #F7D36B;
                font-weight: bold;
                margin-bottom: 8px;
            }

            .dials-row {
                display: flex;
                justify-content: center;
                gap: 12px;
                flex-wrap: wrap;
                margin-bottom: 10px;
            }

            .dial-btn {
                background: #20392D;
                color: #FFF6E0;
                border: 1.5px solid #C9A96A;
                border-radius: 10px;
                padding: 8px 14px;
                font-family: Georgia, serif;
                font-size: 14px;
                font-weight: bold;
                cursor: pointer;
                min-width: 115px;
            }

            .dial-btn:hover {
                background: #2F5342;
            }

            .lock-actions {
                display: flex;
                justify-content: center;
                gap: 8px;
                flex-wrap: wrap;
            }

            .btn-unlock {
                background: #641E28;
                color: #F5E8D3;
                border: 1.5px solid #C9A96A;
                border-radius: 9px;
                padding: 7px 14px;
                font-family: Georgia, serif;
                font-size: 12.5px;
                font-weight: bold;
                cursor: pointer;
            }

            .btn-unlock:hover {
                background: #842D38;
            }

            .inv-bar {
                margin-top: 8px;
                display: flex;
                align-items: center;
                justify-content: space-between;
                flex-wrap: wrap;
                gap: 8px;
                background: linear-gradient(155deg, #1E362B, #13251D);
                border: 1.5px solid #C9A96A;
                border-radius: 12px;
                padding: 8px 12px;
            }

            .inv-slots {
                display: flex;
                align-items: center;
                gap: 8px;
                flex-wrap: wrap;
            }

            .inv-label {
                font-size: 12px;
                color: #E8D5AE;
                font-weight: bold;
            }

            .slot-pill {
                display: inline-flex;
                align-items: center;
                gap: 6px;
                background: #101E17;
                border: 1px dashed #7D623B;
                border-radius: 9px;
                padding: 5px 10px;
                font-size: 12px;
                color: #A89F8D;
                cursor: default;
                transition: all 0.15s ease;
            }

            .slot-pill.unlocked {
                border-style: solid;
                border-color: #C9A96A;
                color: #FFF6E0;
                background: #1B3328;
                cursor: pointer;
            }

            .slot-pill.selected {
                background: #641E28;
                border-color: #F7D36B;
                box-shadow: 0 0 10px rgba(247, 211, 107, 0.45);
            }

            .btn-reset17 {
                background: #20392D;
                color: #F1E8D5;
                border: 1.5px solid #C9A96A;
                border-radius: 10px;
                padding: 7px 12px;
                font-family: Georgia, serif;
                font-size: 12px;
                font-weight: bold;
                cursor: pointer;
            }

            .btn-reset17:hover {
                background: #2F5342;
            }

            .clue-box {
                margin-top: 8px;
                background: #20392D;
                border: 1.5px solid #C9A96A;
                border-radius: 12px;
                padding: 8px 14px;
                font-size: 13.5px;
                line-height: 1.45;
                color: #F1E8D5;
            }

            .win-card {
                display: none;
                margin-top: 10px;
                background: linear-gradient(155deg, #FFFDF7, #F5E8CE);
                color: #20392D;
                border: 2px solid #C9A96A;
                border-radius: 15px;
                padding: 16px;
                box-shadow: 0 10px 24px rgba(0, 0, 0, 0.38);
            }

            .win-card.show {
                display: block;
            }

            .win-card h3 {
                margin: 2px 0 6px;
                color: #641E28;
                font-size: 19px;
            }

            .win-card p {
                margin: 0;
                color: #20392D;
                font-size: 14px;
                line-height: 1.5;
            }
        </style>
        </head>
        <body>
        <div class="wrap">
            <div class="hud">
                <span class="badge-17">DÍA 17 · ENIGMA DE LA CABAÑA</span>
                <span id="hudPistas">Retos resueltos: <b>0 / 4</b></span>
                <span id="hudEstado">Estado: <b>Investigando</b></span>
            </div>

            <div class="scene-frame">
                <canvas id="cabinCanvas" width="800" height="450"></canvas>
            </div>

            <div class="lock-modal" id="lockModal">
                <div class="lock-title">Cerradura del cofre — Elige los 3 símbolos en orden (1 → 2 → 3):</div>
                <div class="dials-row">
                    <button class="dial-btn" type="button" id="dial0" onclick="cycleDial(0)">1: ❄️ Nieve</button>
                    <button class="dial-btn" type="button" id="dial1" onclick="cycleDial(1)">2: ❄️ Nieve</button>
                    <button class="dial-btn" type="button" id="dial2" onclick="cycleDial(2)">3: ❄️ Nieve</button>
                </div>
                <div class="lock-actions">
                    <button class="btn-unlock" type="button" onclick="tryUnlockChest()">Abrir cofre</button>
                    <button class="btn-reset17" type="button" onclick="closeLockModal()">Cerrar panel</button>
                </div>
            </div>

            <div class="inv-bar">
                <div class="inv-slots">
                    <span class="inv-label">Inventario:</span>
                    <button class="slot-pill" type="button" id="slotKey" onclick="selectItem('key')">
                        🗝️ Llave antigua
                    </button>
                    <button class="slot-pill" type="button" id="slotGem" onclick="selectItem('gem')">
                        ✨ Gema de luz
                    </button>
                </div>
                <button class="btn-reset17" type="button" onclick="resetCabin()">
                    ↻ Reiniciar enigma
                </button>
            </div>

            <div class="clue-box" id="clueBox">
                Pista inicial: revisa los libros atados y la ventana nevada antes de buscar la llave.
            </div>

            <div class="win-card" id="winCard">
                <h3>¡Enigma resuelto en la cabaña!</h3>
                <p>
                    Esoooo, amoooooooooor. WUWUWUWUWU Te amo, te amoo muchísimo.
                </p>
            </div>
        </div>

        <script>
        const B64_DATA = "__B64_IMAGEN_17__";
        const MIME_TYPE = "__MIME_IMAGEN_17__";

        const canvas = document.getElementById("cabinCanvas");
        const ctx = canvas.getContext("2d");
        const W = canvas.width;
        const H = canvas.height;

        const ZONES = {
            window:  { x: 0.16, y: 0.34, r: 0.11, label: "Ventana nevada" },
            table:   { x: 0.41, y: 0.60, r: 0.07, label: "Mesita auxiliar" },
            vase:    { x: 0.45, y: 0.24, r: 0.06, label: "Jarrón en la repisa" },
            chest:   { x: 0.56, y: 0.27, r: 0.07, label: "Cofre antiguo" },
            lantern: { x: 0.68, y: 0.25, r: 0.06, label: "Lámpara de aceite" },
            books:   { x: 0.79, y: 0.28, r: 0.07, label: "Libros atados" },
            hearth:  { x: 0.67, y: 0.68, r: 0.12, label: "Fuego de la chimenea" }
        };

        const SYMBOLS = [
            { id: "snow", label: "❄️ Nieve" },
            { id: "pine", label: "🌲 Pino" },
            { id: "fire", label: "🔥 Llama" },
            { id: "star", label: "⭐ Estrella" }
        ];

        // Clave secreta: 1 = Nieve (ventana), 2 = Llama (chimenea), 3 = Pino (ramas/jarrón)
        const SECRET_CODE = ["snow", "fire", "pine"];

        let bgImg = new Image();
        let bgLoaded = false;

        let readBooks = false;
        let movedVase = false;
        let hasKey = false;
        let chestOpen = false;
        let hasGem = false;
        let lanternLit = false;
        let selectedItem = null;

        let dialIdx = [0, 0, 0];
        let hoverZone = null;
        let particles = [];
        let pulse = 0;

        function setClue(msg) {
            document.getElementById("clueBox").textContent = msg;
        }

        function updateHud() {
            const done = (readBooks ? 1 : 0) + (hasKey ? 1 : 0) + (chestOpen ? 1 : 0) + (lanternLit ? 1 : 0);
            document.getElementById("hudPistas").innerHTML = `Retos resueltos: <b>${done} / 4</b>`;
            document.getElementById("hudEstado").innerHTML = lanternLit
                ? `Estado: <b style="color:#F7D36B;">Iluminada</b>`
                : `Estado: <b>Investigando</b>`;

            document.getElementById("slotKey").classList.toggle("unlocked", hasKey);
            document.getElementById("slotKey").classList.toggle("selected", selectedItem === "key");

            document.getElementById("slotGem").classList.toggle("unlocked", hasGem);
            document.getElementById("slotGem").classList.toggle("selected", selectedItem === "gem");

            for (let i = 0; i < 3; i++) {
                const sym = SYMBOLS[dialIdx[i]];
                document.getElementById("dial" + i).textContent = `${i + 1}: ${sym.label}`;
            }
        }

        function cycleDial(pos) {
            dialIdx[pos] = (dialIdx[pos] + 1) % SYMBOLS.length;
            updateHud();
        }

        function closeLockModal() {
            document.getElementById("lockModal").classList.remove("show");
        }

        function tryUnlockChest() {
            const current = [SYMBOLS[dialIdx[0]].id, SYMBOLS[dialIdx[1]].id, SYMBOLS[dialIdx[2]].id];
            const ok = current[0] === SECRET_CODE[0] && current[1] === SECRET_CODE[1] && current[2] === SECRET_CODE[2];
            if (ok) {
                chestOpen = true;
                hasGem = true;
                selectedItem = "gem";
                closeLockModal();
                spawnBurst(ZONES.chest.x, ZONES.chest.y, 24);
                updateHud();
                setClue("¡Clic! La cerradura cedió y hallaste la gema de luz. Selecciónala y haz clic en la lámpara.");
            } else {
                spawnBurst(ZONES.chest.x, ZONES.chest.y, 8);
                setClue("Esa combinación no abre el cofre. Revisa la ventana (1), la chimenea (2) y las ramas junto al jarrón (3).");
            }
        }

        function selectItem(item) {
            if (item === "key" && !hasKey) return;
            if (item === "gem" && !hasGem) return;
            if ((item === "key" && chestOpen) || (item === "gem" && lanternLit)) return;

            selectedItem = (selectedItem === item) ? null : item;
            updateHud();
            if (selectedItem === "key") {
                setClue("Llave lista. Haz clic en el cofre de la repisa para insertar la llave y ver la cerradura.");
            } else if (selectedItem === "gem") {
                setClue("Gema lista. Haz clic en la lámpara de aceite para colocarla y encenderla.");
            }
        }

        function spawnBurst(nx, ny, count = 16) {
            const cx = nx * W;
            const cy = ny * H;
            for (let i = 0; i < count; i++) {
                const ang = (Math.PI * 2 * i) / count + Math.random() * 0.3;
                const spd = 0.8 + Math.random() * 2.0;
                particles.push({
                    x: cx, y: cy,
                    vx: Math.cos(ang) * spd,
                    vy: Math.sin(ang) * spd - 0.5,
                    r: 2 + Math.random() * 2.4,
                    alpha: 1,
                    decay: 0.02 + Math.random() * 0.015
                });
            }
        }

        function seedAmbientDust() {
            particles = [];
            for (let i = 0; i < 28; i++) {
                particles.push({
                    x: Math.random() * W,
                    y: Math.random() * H,
                    vx: (Math.random() - 0.5) * 0.25,
                    vy: -0.15 - Math.random() * 0.25,
                    r: 1.4 + Math.random() * 1.8,
                    alpha: 0.25 + Math.random() * 0.45,
                    decay: 0,
                    ambient: true
                });
            }
        }

        function resetCabin() {
            readBooks = false;
            movedVase = false;
            hasKey = false;
            chestOpen = false;
            hasGem = false;
            lanternLit = false;
            selectedItem = null;
            dialIdx = [0, 0, 0];
            closeLockModal();
            document.getElementById("winCard").classList.remove("show");
            seedAmbientDust();
            updateHud();
            setClue("Enigma reiniciado. Empieza revisando los libros atados en la repisa.");
        }

        function findZone(mx, my) {
            const nx = mx / W;
            const ny = my / H;
            for (const [key, z] of Object.entries(ZONES)) {
                const dx = (nx - z.x) * (W / H);
                const dy = (ny - z.y);
                if (Math.hypot(dx, dy) <= z.r) {
                    return key;
                }
            }
            return null;
        }

        canvas.addEventListener("pointermove", (e) => {
            const rect = canvas.getBoundingClientRect();
            if (!rect.width) return;
            const mx = (e.clientX - rect.left) * (W / rect.width);
            const my = (e.clientY - rect.top) * (H / rect.height);
            hoverZone = findZone(mx, my);
            canvas.style.cursor = hoverZone ? "pointer" : "default";
        });

        canvas.addEventListener("pointerdown", (e) => {
            const rect = canvas.getBoundingClientRect();
            if (!rect.width) return;
            const mx = (e.clientX - rect.left) * (W / rect.width);
            const my = (e.clientY - rect.top) * (H / rect.height);
            const z = findZone(mx, my);
            if (!z) return;

            if (z === "books") {
                readBooks = true;
                spawnBurst(ZONES.books.x, ZONES.books.y, 12);
                updateHud();
                setClue("Nota en los libros: 'La llave duerme tras el jarrón. Para el cofre: 1º lo que cae del cielo, 2º lo que arde, 3º la aguja verde'.");
            } else if (z === "window") {
                setClue("Por la ventana cae nieve suave. Símbolo #1 confirmado: ❄️ Nieve.");
            } else if (z === "hearth") {
                setClue("El fuego crepita en la chimenea. Símbolo #2 confirmado: 🔥 Llama.");
            } else if (z === "table") {
                setClue("En la mesita hay una taza tibia y un cajón cerrado sin cerradura. La llave está en la repisa.");
            } else if (z === "vase") {
                if (!movedVase) {
                    movedVase = true;
                    spawnBurst(ZONES.vase.x, ZONES.vase.y, 12);
                    setClue("Moviste el jarrón (símbolo #3: 🌲 Pino). ¡Detrás asoma una llave antigua! Haz clic otra vez para tomarla.");
                } else if (!hasKey) {
                    hasKey = true;
                    selectedItem = "key";
                    spawnBurst(ZONES.vase.x, ZONES.vase.y, 18);
                    updateHud();
                    setClue("Tomaste la llave antigua. Selecciónala o haz clic en el cofre para probar la cerradura.");
                } else {
                    setClue("Ya tomaste la llave de detrás del jarrón.");
                }
            } else if (z === "chest") {
                if (chestOpen) {
                    setClue("El cofre ya está abierto.");
                } else if (hasKey || selectedItem === "key") {
                    document.getElementById("lockModal").classList.add("show");
                    setClue("Insertaste la llave. Ajusta los 3 símbolos de la cerradura y pulsa 'Abrir cofre'.");
                } else {
                    setClue("El cofre tiene cerradura y necesitas encontrar la llave primero.");
                }
            } else if (z === "lantern") {
                if (lanternLit) {
                    spawnBurst(ZONES.lantern.x, ZONES.lantern.y, 12);
                    setClue("La lámpara de aceite mantiene iluminada toda la cabaña.");
                } else if (hasGem || selectedItem === "gem") {
                    lanternLit = true;
                    selectedItem = null;
                    spawnBurst(ZONES.lantern.x, ZONES.lantern.y, 34);
                    updateHud();
                    document.getElementById("winCard").classList.add("show");
                    setClue("¡La gema encendió la lámpara y llenó de luz dorada toda la cabaña!");
                } else {
                    setClue("La lámpara necesita la gema de luz escondida dentro del cofre.");
                }
            }
        });

        function drawFallbackCabin() {
            const grad = ctx.createLinearGradient(0, 0, 0, H);
            grad.addColorStop(0, "#1E362B");
            grad.addColorStop(1, "#2A180D");
            ctx.fillStyle = grad;
            ctx.fillRect(0, 0, W, H);
            ctx.fillStyle = "#E8D5AE";
            ctx.font = "20px Georgia, serif";
            ctx.textAlign = "center";
            ctx.fillText("Guarda la ilustración como imagen_17", W / 2, H / 2);
        }

        function render() {
            pulse += 0.04;
            ctx.clearRect(0, 0, W, H);

            if (bgLoaded) {
                ctx.drawImage(bgImg, 0, 0, W, H);
            } else {
                drawFallbackCabin();
            }

            if (!lanternLit) {
                ctx.fillStyle = "rgba(8, 15, 19, 0.28)";
                ctx.fillRect(0, 0, W, H);
            } else {
                const warmGlow = ctx.createRadialGradient(
                    ZONES.lantern.x * W, ZONES.lantern.y * H, 15,
                    W * 0.55, H * 0.45, W * 0.65
                );
                warmGlow.addColorStop(0, "rgba(255, 224, 130, 0.35)");
                warmGlow.addColorStop(0.55, "rgba(245, 185, 90, 0.12)");
                warmGlow.addColorStop(1, "rgba(255, 200, 110, 0)");
                ctx.fillStyle = warmGlow;
                ctx.fillRect(0, 0, W, H);
            }

            if (hoverZone && ZONES[hoverZone]) {
                const z = ZONES[hoverZone];
                const zx = z.x * W;
                const zy = z.y * H;
                const rad = z.r * W * (0.92 + Math.sin(pulse * 2) * 0.05);
                const halo = ctx.createRadialGradient(zx, zy, 4, zx, zy, rad);
                halo.addColorStop(0, "rgba(247, 211, 107, 0.34)");
                halo.addColorStop(1, "rgba(247, 211, 107, 0)");
                ctx.fillStyle = halo;
                ctx.beginPath();
                ctx.arc(zx, zy, rad, 0, Math.PI * 2);
                ctx.fill();
            }

            if (movedVase && !hasKey) {
                const kx = (ZONES.vase.x + 0.03) * W;
                const ky = (ZONES.vase.y + 0.02) * H;
                ctx.fillStyle = "#F7D36B";
                ctx.beginPath();
                ctx.arc(kx, ky, 4.5 + Math.sin(pulse * 4) * 1.2, 0, Math.PI * 2);
                ctx.fill();
            }

            if (lanternLit) {
                const lx = ZONES.lantern.x * W;
                const ly = ZONES.lantern.y * H;
                const flameR = 13 + Math.sin(pulse * 4) * 2.5;
                const flameGrad = ctx.createRadialGradient(lx, ly, 1, lx, ly, flameR * 2.4);
                flameGrad.addColorStop(0, "rgba(255, 250, 210, 0.95)");
                flameGrad.addColorStop(0.45, "rgba(255, 196, 77, 0.55)");
                flameGrad.addColorStop(1, "rgba(255, 170, 50, 0)");
                ctx.fillStyle = flameGrad;
                ctx.beginPath();
                ctx.arc(lx, ly, flameR * 2.4, 0, Math.PI * 2);
                ctx.fill();
            }

            for (let i = particles.length - 1; i >= 0; i--) {
                const pt = particles[i];
                pt.x += pt.vx;
                pt.y += pt.vy;

                if (pt.ambient) {
                    if (pt.y < 0) pt.y = H;
                    if (pt.x < 0) pt.x = W;
                    if (pt.x > W) pt.x = 0;
                    ctx.fillStyle = lanternLit
                        ? `rgba(255, 232, 145, ${pt.alpha})`
                        : `rgba(232, 213, 174, ${(pt.alpha * 0.55).toFixed(2)})`;
                    ctx.beginPath();
                    ctx.arc(pt.x, pt.y, pt.r, 0, Math.PI * 2);
                    ctx.fill();
                } else {
                    pt.alpha -= pt.decay;
                    if (pt.alpha <= 0) {
                        particles.splice(i, 1);
                        continue;
                    }
                    ctx.fillStyle = `rgba(255, 226, 122, ${pt.alpha.toFixed(2)})`;
                    ctx.beginPath();
                    ctx.arc(pt.x, pt.y, pt.r, 0, Math.PI * 2);
                    ctx.fill();
                }
            }

            requestAnimationFrame(render);
        }

        seedAmbientDust();
        updateHud();

        bgImg.onload = () => {
            bgLoaded = true;
            render();
        };
        bgImg.onerror = () => {
            bgLoaded = false;
            render();
        };

        if (B64_DATA) {
            bgImg.src = `data:${MIME_TYPE};base64,${B64_DATA}`;
        } else {
            bgImg.src = "imagen_17.webp";
        }
        render();
        </script>
        </body>
        </html>
        """.replace("__B64_IMAGEN_17__", b64_imagen_17).replace("__MIME_IMAGEN_17__", mime_imagen_17)

        st.components.v1.html(html_dia17, height=740, scrolling=False)

# ==============================================================================
    # ==============================================================================
    # BLOQUE UNIFICADO FINAL PARA app.py · DÍAS 18, 19 Y 20 (COPIA ÚNICA)
    # ==============================================================================

    elif dia in (18, 19, 20):
        import base64
        import json
        from pathlib import Path

        def _load_asset_b64(candidates, default_mime):
            for cand in candidates:
                p = Path(cand)
                if not p.is_absolute():
                    p = base / p
                if p.exists() and p.is_file():
                    ext = p.suffix.lower()
                    mime = {
                        ".png": "image/png",
                        ".jpg": "image/jpeg",
                        ".jpeg": "image/jpeg",
                        ".webp": "image/webp",
                        ".mp3": "audio/mpeg",
                        ".wav": "audio/wav",
                        ".ogg": "audio/ogg",
                        ".m4a": "audio/mp4",
                    }.get(ext, default_mime)
                    return base64.b64encode(p.read_bytes()).decode("utf-8"), mime
            return "", default_mime

        img18_b64, img18_mime = _load_asset_b64([
            "assets/endgame/imagen_18.jpg", "static/imagen_18.jpg", "imagen_18.jpg",
            "imagen_18.jpeg", "imagen_18.webp", "imagen_18.png", "imagen_18",
        ], "image/jpeg")

        aud19_a_b64, aud19_a_mime = _load_asset_b64([
            "assets/endgame/musica_19.mp3", "static/musica_19.mp3", "musica_19.mp3",
            "musica_19.wav", "musica_19.ogg", "musica_19.m4a", "musica_19",
        ], "audio/mpeg")

        aud19_b_b64, aud19_b_mime = _load_asset_b64([
            "assets/endgame/musica_19_b.mp3", "static/musica_19_b.mp3", "musica_19_b.mp3",
            "musica_19_b.wav", "musica_19_b.ogg", "musica_19_b.m4a", "musica_19_b",
        ], "audio/mpeg")

        aud19_c_b64, aud19_c_mime = _load_asset_b64([
            "assets/endgame/musica_19_c.mp3", "static/musica_19_c.mp3", "musica_19_c.mp3",
            "musica_19_c.wav", "musica_19_c.ogg", "musica_19_c.m4a", "musica_19_c",
        ], "audio/mpeg")

        carta_dia_20 = (
            "Amor, te amo con toda mi alma. Eres la persona mas fuerte y valiente que conozco. "
            "Con un corazón muy valioso y real. Eres lo mejor que me ha pasado y se que este año "
            "que viene será muy bonito porque te tengo en mi vida y no pienso alejarme de ti en "
            "ningun momento. Te amo, nunca olvides eso. Cuentas conmigo en todo, cuando los días "
            "se sientan pesados, yo estaré para ti. Confío enormemente en ti y estoy orgullosa "
            "de lo que fuiste, eres y serás. Te amo."
        )

        payload = {
            "dia": int(dia),
            "img18": {"b64": img18_b64, "mime": img18_mime},
            "tracks19": [
                {"id": "harp",   "instrument": "Harp",   "title": "Headpats and Praise",           "b64": aud19_a_b64, "mime": aud19_a_mime},
                {"id": "violin", "instrument": "Violin", "title": "Where the Blue-Moon Weed Grows", "b64": aud19_b_b64, "mime": aud19_b_mime},
                {"id": "flute",  "instrument": "Flute",  "title": "The Precious Moments We Share",  "b64": aud19_c_b64, "mime": aud19_c_mime},
            ],
            "carta20": carta_dia_20,
            "sorpresa20": (
                "Sorpresa final: guardé este rincón para cuando terminaras las seis constelaciones. "
                "No importa qué tan largo sea el camino ni cuánto cambie el calendario: mi lugar "
                "favorito siempre va a ser a tu lado, cuidándote y celebrando cada paso tuyo."
            ),
        }

        html_final = r"""<!DOCTYPE html>
    <html lang="es">
    <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <style>
      :root {
        --panel: rgba(14, 22, 19, 0.96);
        --line: rgba(212, 184, 122, 0.36);
        --gold: #d4b87a;
        --gold-soft: #f5e8c8;
        --ink: #f4efe6;
        --muted: #b8b2a6;
        --wine: #6f232e;
      }
      * { box-sizing: border-box; }
      html, body {
        margin: 0; padding: 0; background: transparent; color: var(--ink);
        font-family: "Cormorant Garamond", Georgia, "Times New Roman", serif;
        -webkit-font-smoothing: antialiased;
      }
      .wrap { max-width: 1100px; margin: 0 auto; padding: 12px 14px 44px; }
      .head { border-bottom: 1px solid var(--line); padding-bottom: 12px; margin-bottom: 16px; }
      .kicker {
        font-family: ui-sans-serif, system-ui, sans-serif;
        font-size: 10.5px; letter-spacing: 0.22em; text-transform: uppercase; color: var(--gold);
      }
      .title { margin: 4px 0; font-size: clamp(26px, 3.5vw, 37px); font-weight: 500; color: var(--gold-soft); }
      .sub { margin: 0; font-size: 17px; line-height: 1.55; color: var(--muted); }
      .surface {
        background: var(--panel); border: 1px solid var(--line); border-radius: 8px;
        padding: 18px; box-shadow: 0 24px 60px rgba(0, 0, 0, 0.62);
      }
      .bar {
        display: flex; flex-wrap: wrap; gap: 10px; justify-content: space-between; align-items: center;
        padding-bottom: 12px; margin-bottom: 14px; border-bottom: 1px solid rgba(212, 184, 122, 0.18);
        font-family: ui-sans-serif, system-ui, sans-serif; font-size: 11.5px; color: var(--gold);
      }
      .pills { display: flex; flex-wrap: wrap; gap: 7px; }
      .pill {
        padding: 5px 11px; border: 1px solid rgba(212, 184, 122, 0.28); border-radius: 999px;
        color: var(--muted); text-transform: uppercase; letter-spacing: 0.08em; font-size: 10px;
        background: transparent; cursor: pointer;
      }
      .pill.active { border-color: var(--gold); color: var(--gold-soft); background: rgba(212, 184, 122, 0.16); }
      .pill.done { border-color: rgba(154, 212, 178, 0.65); color: #d8efe2; }
      .grid {
        display: grid; grid-template-columns: minmax(0, 1.44fr) minmax(285px, 0.85fr);
        gap: 18px; align-items: start;
      }
      @media (max-width: 860px) { .grid { grid-template-columns: 1fr; } }
      .box {
        background: #060a08; border: 1px solid rgba(212, 184, 122, 0.3);
        border-radius: 6px; overflow: hidden;
      }
      canvas { display: block; width: 100%; height: auto; touch-action: none; }
      .side {
        background: rgba(8, 13, 10, 0.84); border: 1px solid rgba(212, 184, 122, 0.24);
        border-radius: 6px; padding: 15px; display: flex; flex-direction: column; gap: 12px;
      }
      .side label {
        display: block; font-family: ui-sans-serif, system-ui, sans-serif;
        font-size: 10px; letter-spacing: 0.18em; text-transform: uppercase; color: var(--gold);
        margin-bottom: 5px;
      }
      .side input[type="range"] { width: 100%; }
      .meter { height: 6px; background: rgba(255,255,255,0.08); border-radius: 999px; overflow: hidden; }
      .meter > i { display: block; height: 100%; width: 0%; background: linear-gradient(90deg, #9a7b3e, #ebd297); }
      .btn {
        appearance: none; background: rgba(212, 184, 122, 0.13); color: var(--gold-soft);
        border: 1px solid var(--gold); border-radius: 4px; padding: 8px 12px;
        font-family: ui-sans-serif, system-ui, sans-serif; font-size: 10.5px;
        letter-spacing: 0.12em; text-transform: uppercase; cursor: pointer;
      }
      .btn:hover:not(:disabled) { background: rgba(212, 184, 122, 0.25); }
      .btn.primary { background: var(--wine); color: #fbf4e6; }
      .btn:disabled { opacity: 0.42; cursor: not-allowed; }
      .hint { font-family: ui-sans-serif, system-ui, sans-serif; font-size: 11.5px; color: var(--muted); line-height: 1.5; }
      .track-card {
        padding: 9px 11px; border: 1px solid rgba(212, 184, 122, 0.24); border-radius: 5px;
        display: flex; flex-direction: column; gap: 6px;
      }
      .track-card.on { border-color: var(--gold); background: rgba(212, 184, 122, 0.14); }
      .track-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
      .track-name { font-size: 15.5px; color: var(--gold-soft); line-height: 1.25; }
      .track-meta { font-family: ui-sans-serif, system-ui, sans-serif; font-size: 9.5px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.12em; }
      .gallery {
        margin-top: 16px; display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 10px;
      }
      .gal-item {
        border: 1px solid rgba(212, 184, 122, 0.24); border-radius: 6px; padding: 8px;
        background: rgba(6, 11, 16, 0.72); text-align: center;
      }
      .gal-item.done { border-color: var(--gold); background: rgba(212, 184, 122, 0.1); }
      .gal-item canvas { width: 100%; height: 92px; display: block; }
      .gal-cap { font-family: ui-sans-serif, system-ui, sans-serif; font-size: 10px; letter-spacing: 0.1em; color: var(--gold-soft); margin-top: 4px; }
      .vault-card {
        margin-top: 16px;
        background: linear-gradient(165deg, #f7f1e3, #e6d5b4);
        color: #1b2b23; border: 1px solid var(--gold); border-radius: 8px;
        padding: 22px 24px; line-height: 1.85; font-size: 18px;
      }
      .vault-card.locked { background: rgba(12, 18, 15, 0.88); color: var(--muted); text-align: center; }
      .vault-card h3 { margin: 0 0 10px; color: #641e28; font-size: 24px; font-weight: 600; }
      .surprise-box {
        margin-top: 14px; padding: 16px 18px; border-radius: 6px;
        background: rgba(111, 35, 46, 0.14); border: 1px solid #641e28; color: #2b1419; font-style: italic;
      }
    </style>
    </head>
    <body>
    <div class="wrap" id="root"></div>
    <script>
    const DATA = __PAYLOAD_JSON__;

    function setFrameHeight() {
      const h = Math.max(document.documentElement.scrollHeight, document.body.scrollHeight) + 36;
      window.parent.postMessage({ type: "streamlit:setFrameHeight", height: h }, "*");
    }
    function loadImg(asset) {
      if (!asset || !asset.b64) return null;
      const im = new Image();
      im.src = `data:${asset.mime};base64,${asset.b64}`;
      return im;
    }

    // ----------------------------------------------------------------------------
    // DÍA 18: VITRAL DE CEREZO (3 FASES SOBRE imagen_18.jpg)
    // ----------------------------------------------------------------------------
    function mountDay18(root) {
      root.innerHTML = `
        <div class="head">
          <div class="kicker">Cierre · Día 18</div>
          <h1 class="title">Vitral de cerezo en taller</h1>
          <p class="sub">Mi amor, armamos este vitral con calma: corta cada zona, asienta el cristal en su lugar y funde la soldadura dorada hasta encender toda la luz.</p>
        </div>
        <div class="surface">
          <div class="bar">
            <div class="pills">
              <span class="pill active" id="p1">01 · Corte</span>
              <span class="pill" id="p2">02 · Asentado</span>
              <span class="pill" id="p3">03 · Soldadura</span>
            </div>
            <span id="st18">0 / 8</span>
          </div>
          <div class="grid">
            <div class="box"><canvas id="c18" width="680" height="560"></canvas></div>
            <div class="side">
              <div><label>Progreso</label><div class="meter"><i id="m18"></i></div></div>
              <div class="hint" id="h18">Arrastra con el puntero sobre cada zona marcada para cortar el vidrio.</div>
              <button class="btn primary" id="next18" disabled>Siguiente fase</button>
              <button class="btn" id="reset18">Reiniciar taller</button>
              <div class="hint" id="warn18"></div>
            </div>
          </div>
          <div class="vault-card locked" id="end18" style="display:none;">
            <h3>Nuestro vitral encendido</h3>
            <p style="color:#1b2b23;margin:0;">Cada fragmento tomó su lugar con paciencia, igual que tú en mi vida. Gracias por ser luz, fuerza y abrigo. Te amo.</p>
          </div>
        </div>
      `;
      const img = loadImg(DATA.img18);
      if (!img) document.getElementById("warn18").textContent = "Coloca imagen_18.jpg en assets/endgame/ o junto a app.py para ver el vitral completo.";

      const canvas = document.getElementById("c18"), ctx = canvas.getContext("2d");
      const W = canvas.width, H = canvas.height;
      const frame = { x: 165, y: 20, w: 350, h: 520 };
      const ZONES = [
        { rx: 0.52, ry: 0.23, r: 56, cut: 0, placed: false, rot: 90,  px: 74,  py: 115, soldered: false },
        { rx: 0.30, ry: 0.16, r: 50, cut: 0, placed: false, rot: 180, px: 74,  py: 255, soldered: false },
        { rx: 0.36, ry: 0.38, r: 58, cut: 0, placed: false, rot: 270, px: 74,  py: 395, soldered: false },
        { rx: 0.34, ry: 0.67, r: 54, cut: 0, placed: false, rot: 90,  px: 606, py: 115, soldered: false },
        { rx: 0.56, ry: 0.56, r: 54, cut: 0, placed: false, rot: 180, px: 606, py: 255, soldered: false },
        { rx: 0.50, ry: 0.84, r: 56, cut: 0, placed: false, rot: 270, px: 606, py: 395, soldered: false },
        { rx: 0.80, ry: 0.30, r: 46, cut: 0, placed: false, rot: 90,  px: 84,  py: 505, soldered: false },
        { rx: 0.76, ry: 0.66, r: 50, cut: 0, placed: false, rot: 180, px: 596, py: 505, soldered: false },
      ];
      let phase = 1, drag = null, glow = 0, t = 0;
      const pos = (e) => {
        const r = canvas.getBoundingClientRect();
        return { x: (e.clientX - r.left) * (W / r.width), y: (e.clientY - r.top) * (H / r.height) };
      };
      function sync() {
        ["p1","p2","p3"].forEach((id, idx) => {
          const p = idx + 1;
          document.getElementById(id).className = "pill " + (phase > p ? "done" : phase === p ? "active" : "");
        });
        const next = document.getElementById("next18"), hint = document.getElementById("h18");
        if (phase === 1) {
          const v = ZONES.reduce((a, z) => a + Math.min(1, z.cut), 0);
          document.getElementById("m18").style.width = `${(v / ZONES.length) * 100}%`;
          document.getElementById("st18").textContent = `Corte ${v.toFixed(1)} / ${ZONES.length}`;
          hint.textContent = "Arrastra con el puntero sobre cada zona marcada para cortar el vidrio.";
          next.disabled = v < ZONES.length - 0.05;
        } else if (phase === 2) {
          const v = ZONES.filter(z => z.placed).length;
          document.getElementById("m18").style.width = `${(v / ZONES.length) * 100}%`;
          document.getElementById("st18").textContent = `Asentado ${v} / ${ZONES.length}`;
          hint.textContent = "Arrastra cada cristal a su hueco; haz doble clic para girarlo hasta 0°.";
          next.disabled = v < ZONES.length;
        } else {
          const v = ZONES.filter(z => z.soldered).length;
          document.getElementById("m18").style.width = `${(v / ZONES.length) * 100}%`;
          document.getElementById("st18").textContent = `Soldadura ${v} / ${ZONES.length}`;
          hint.textContent = "Toca las juntas doradas para encender la luz completa.";
          next.disabled = true;
          if (v === ZONES.length) {
            const box = document.getElementById("end18");
            box.style.display = "block"; box.classList.remove("locked"); setFrameHeight();
          }
        }
      }
      canvas.addEventListener("pointerdown", (e) => {
        const p = pos(e);
        if (phase === 2) {
          for (let i = ZONES.length - 1; i >= 0; i--) {
            const z = ZONES[i];
            if (!z.placed && Math.hypot(p.x - z.px, p.y - z.py) <= z.r + 14) { drag = z; canvas.setPointerCapture(e.pointerId); return; }
          }
        } else if (phase === 3) {
          for (const z of ZONES) {
            const tx = frame.x + frame.w * z.rx, ty = frame.y + frame.h * z.ry;
            if (!z.soldered && Math.hypot(p.x - tx, p.y - ty) <= z.r + 16) { z.soldered = true; sync(); return; }
          }
        }
      });
      canvas.addEventListener("dblclick", (e) => {
        if (phase !== 2) return;
        const p = pos(e);
        const z = ZONES.find(o => !o.placed && Math.hypot(p.x - o.px, p.y - o.py) <= o.r + 14);
        if (z) {
          z.rot = (z.rot + 90) % 360;
          const tx = frame.x + frame.w * z.rx, ty = frame.y + frame.h * z.ry;
          if (Math.hypot(z.px - tx, z.py - ty) < 36 && z.rot === 0) { z.px = tx; z.py = ty; z.placed = true; }
          sync();
        }
      });
      canvas.addEventListener("pointermove", (e) => {
        const p = pos(e);
        if (phase === 1 && e.buttons) {
          ZONES.forEach(z => {
            const tx = frame.x + frame.w * z.rx, ty = frame.y + frame.h * z.ry;
            if (Math.hypot(p.x - tx, p.y - ty) <= z.r + 14) { z.cut = Math.min(1, z.cut + 0.09); sync(); }
          });
        } else if (phase === 2 && drag) {
          drag.px = p.x; drag.py = p.y;
          const tx = frame.x + frame.w * drag.rx, ty = frame.y + frame.h * drag.ry;
          if (Math.hypot(drag.px - tx, drag.py - ty) < 36 && drag.rot === 0) { drag.px = tx; drag.py = ty; drag.placed = true; drag = null; }
          sync();
        }
      });
      canvas.addEventListener("pointerup", () => { drag = null; });
      document.getElementById("next18").addEventListener("click", () => { phase = phase === 1 ? 2 : 3; sync(); });
      document.getElementById("reset18").addEventListener("click", () => {
        phase = 1; glow = 0; document.getElementById("end18").style.display = "none";
        ZONES.forEach((z, i) => {
          z.cut = 0; z.placed = false; z.soldered = false; z.rot = [90,180,270][i%3];
          z.px = i < 3 ? 74 : (i < 6 ? 606 : (i === 6 ? 84 : 596));
          z.py = [115,255,395,115,255,395,505,505][i];
        });
        sync(); setFrameHeight();
      });
      function drawClip(z, cx, cy, rot, alpha) {
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot * Math.PI / 180); ctx.globalAlpha = alpha;
        ctx.beginPath(); ctx.arc(0, 0, z.r, 0, Math.PI * 2); ctx.clip();
        if (img && img.complete && img.naturalWidth) {
          ctx.drawImage(img, (z.rx - z.r/frame.w)*img.naturalWidth, (z.ry - z.r/frame.h)*img.naturalHeight,
            (z.r*2/frame.w)*img.naturalWidth, (z.r*2/frame.h)*img.naturalHeight, -z.r, -z.r, z.r*2, z.r*2);
        } else { ctx.fillStyle = "#5b3b4c"; ctx.fillRect(-z.r, -z.r, z.r*2, z.r*2); }
        ctx.restore();
      }
      function loop() {
        t += 0.03;
        ctx.fillStyle = "#080c0a"; ctx.fillRect(0, 0, W, H);
        ctx.fillStyle = "#121a16"; ctx.fillRect(frame.x - 8, frame.y - 8, frame.w + 16, frame.h + 16);
        if (img && img.complete && img.naturalWidth) {
          ctx.save(); ctx.globalAlpha = phase === 3 ? 0.92 : 0.16;
          ctx.drawImage(img, frame.x, frame.y, frame.w, frame.h); ctx.restore();
        }
        ctx.strokeStyle = "rgba(212,184,122,0.55)"; ctx.lineWidth = 2; ctx.strokeRect(frame.x, frame.y, frame.w, frame.h);
        ZONES.forEach(z => {
          const tx = frame.x + frame.w * z.rx, ty = frame.y + frame.h * z.ry;
          if (phase === 1) {
            ctx.strokeStyle = z.cut >= 0.98 ? "#ebd297" : "rgba(235,210,151,0.45)";
            ctx.setLineDash(z.cut >= 0.98 ? [] : [6,5]); ctx.beginPath(); ctx.arc(tx, ty, z.r, 0, Math.PI*2); ctx.stroke(); ctx.setLineDash([]);
            if (z.cut > 0) drawClip(z, tx, ty, 0, 0.25 + z.cut*0.55);
          } else if (phase === 2) {
            if (z.placed) drawClip(z, tx, ty, 0, 1);
            else {
              ctx.strokeStyle = "rgba(212,184,122,0.28)"; ctx.setLineDash([4,5]); ctx.beginPath(); ctx.arc(tx, ty, z.r, 0, Math.PI*2); ctx.stroke(); ctx.setLineDash([]);
              drawClip(z, z.px, z.py, z.rot, 0.96); ctx.strokeStyle = "#d4b87a"; ctx.beginPath(); ctx.arc(z.px, z.py, z.r, 0, Math.PI*2); ctx.stroke();
            }
          } else {
            drawClip(z, tx, ty, 0, 1);
            ctx.strokeStyle = z.soldered ? "#f5df9e" : `rgba(245,223,158,${0.4 + Math.sin(t*4)*0.3})`;
            ctx.lineWidth = z.soldered ? 3 : 2; ctx.beginPath(); ctx.arc(tx, ty, z.r, 0, Math.PI*2); ctx.stroke();
          }
        });
        if (phase === 3 && ZONES.every(z => z.soldered)) {
          glow = Math.min(1, glow + 0.015);
          const g = ctx.createRadialGradient(W/2, H/2, 20, W/2, H/2, 340);
          g.addColorStop(0, `rgba(255,232,175,${0.26*glow})`); g.addColorStop(1, "rgba(255,200,120,0)");
          ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
        }
        requestAnimationFrame(loop);
      }
      sync(); loop(); setFrameHeight();
    }

    // ----------------------------------------------------------------------------
    // DÍA 19: HARP, VIOLIN & FLUTE (TOCAR DETIENE AL SOLTAR + PLAY/PAUSE LIBRE)
    // ----------------------------------------------------------------------------
    function mountDay19(root) {
      root.innerHTML = `
        <div class="head">
          <div class="kicker">Cierre · Día 19</div>
          <h1 class="title">Elven Sanctuary · Harp, Violin & Flute</h1>
          <p class="sub">Mantén el dedo o cursor sobre cada instrumento para que suene; al soltar se detiene. Después puedes fijarlo con Play / Pause.</p>
        </div>
        <div class="surface">
          <div class="bar">
            <div class="pills"><span class="pill active">Touch-to-Play + Play/Pause</span></div>
            <span id="st19">0 / 3 sounding</span>
          </div>
          <div class="grid">
            <div class="box"><canvas id="c19" width="780" height="470"></canvas></div>
            <div class="side">
              <div><label>Master Volume</label><input id="vol19" type="range" min="0" max="1" step="0.02" value="0.82" /></div>
              <div id="trackCards"></div>
              <button class="btn" id="pauseAll19">Pause All</button>
            </div>
          </div>
        </div>
      `;

      const players = DATA.tracks19.map((tr) => {
        const a = new Audio();
        a.loop = true;
        if (tr.b64) a.src = `data:${tr.mime};base64,${tr.b64}`;
        return { ...tr, audio: a, touching: false, latched: false, gain: 0, vib: 0 };
      });

      const cardsWrap = document.getElementById("trackCards");
      players.forEach((p, idx) => {
        const card = document.createElement("div");
        card.className = "track-card";
        card.id = `tc_${idx}`;
        card.innerHTML = `
          <div class="track-top">
            <div>
              <div class="track-name">${p.title}</div>
              <div class="track-meta">${p.instrument}${p.b64 ? "" : " · audio file missing"}</div>
            </div>
            <button class="btn" type="button">Play</button>
          </div>
        `;
        card.querySelector("button").addEventListener("click", () => {
          p.latched = !p.latched;
          if (p.latched && p.b64) p.audio.play().catch(() => {});
          else if (!p.latched && !p.touching && p.b64) p.audio.pause();
          syncCards();
        });
        cardsWrap.appendChild(card);
      });

      function syncCards() {
        const activeCount = players.filter(p => p.touching || p.latched).length;
        document.getElementById("st19").textContent = `${activeCount} / 3 sounding`;
        players.forEach((p, idx) => {
          const c = document.getElementById(`tc_${idx}`);
          c.className = "track-card" + ((p.touching || p.latched) ? " on" : "");
          c.querySelector("button").textContent = p.latched ? "Pause" : "Play";
        });
      }

      document.getElementById("pauseAll19").addEventListener("click", () => {
        players.forEach(p => { p.latched = false; p.touching = false; if (p.b64) p.audio.pause(); });
        syncCards();
      });

      const canvas = document.getElementById("c19"), ctx = canvas.getContext("2d");
      const W = canvas.width, H = canvas.height;
      const ZONES = [
        { x: 145, y: 235, rx: 115, ry: 175, idx: 0 },
        { x: 390, y: 235, rx: 115, ry: 175, idx: 1 },
        { x: 635, y: 235, rx: 115, ry: 175, idx: 2 },
      ];
      let pointerDown = false, t = 0;

      function updateTouching(e) {
        const r = canvas.getBoundingClientRect();
        const mx = (e.clientX - r.left) * (W / r.width), my = (e.clientY - r.top) * (H / r.height);
        players.forEach(p => { p.touching = false; });
        if (pointerDown) {
          for (const z of ZONES) {
            if (Math.abs(mx - z.x) <= z.rx && Math.abs(my - z.y) <= z.ry) {
              const pl = players[z.idx];
              pl.touching = true;
              pl.vib = 1.35;
              if (pl.b64 && pl.audio.paused) pl.audio.play().catch(() => {});
            }
          }
        }
        syncCards();
      }

      canvas.addEventListener("pointerdown", (e) => { pointerDown = true; canvas.setPointerCapture(e.pointerId); updateTouching(e); });
      canvas.addEventListener("pointermove", (e) => { if (pointerDown) updateTouching(e); });
      const endTouch = () => {
        pointerDown = false;
        players.forEach(p => { p.touching = false; if (!p.latched && p.b64) p.audio.pause(); });
        syncCards();
      };
      canvas.addEventListener("pointerup", endTouch);
      canvas.addEventListener("pointercancel", endTouch);

      function drawHarp(x, y, active, vib) {
        ctx.save(); ctx.translate(x, y);
        const pillar = ctx.createLinearGradient(-55, -140, 60, 145);
        pillar.addColorStop(0, "#f2dca2"); pillar.addColorStop(0.5, "#b58d46"); pillar.addColorStop(1, "#5c4218");
        ctx.strokeStyle = pillar; ctx.lineWidth = 7; ctx.lineJoin = "round";
        ctx.beginPath();
        ctx.moveTo(-52, 138); ctx.lineTo(-52, -125);
        ctx.bezierCurveTo(10, -162, 58, -110, 64, 138);
        ctx.closePath(); ctx.stroke();
        ctx.fillStyle = "rgba(181,141,70,0.12)"; ctx.fill();
        for (let i = 0; i < 9; i++) {
          const sx = -38 + i * 11.5;
          const sway = active ? Math.sin(t * 20 + i) * 5.5 * vib : 0;
          ctx.strokeStyle = active ? "#fff4d4" : "rgba(225,198,136,0.52)";
          ctx.lineWidth = i < 3 ? 2.1 : 1.25;
          ctx.beginPath(); ctx.moveTo(sx, -116 + i * 6); ctx.quadraticCurveTo(sx + sway, 12, sx, 135); ctx.stroke();
        }
        ctx.restore();
      }
      function drawViolin(x, y, active, vib) {
        ctx.save(); ctx.translate(x, y);
        const wood = ctx.createRadialGradient(-10, 25, 8, 0, 35, 95);
        wood.addColorStop(0, active ? "#a8444e" : "#6b2b33"); wood.addColorStop(1, "#2a1216");
        ctx.fillStyle = wood; ctx.strokeStyle = "#e6c785"; ctx.lineWidth = 2.4;
        ctx.beginPath(); ctx.ellipse(0, 52, 46, 68, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.ellipse(0, -18, 35, 45, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.fillStyle = "#1d1410"; ctx.fillRect(-6, -138, 12, 92);
        ctx.fillStyle = "#e6c785"; ctx.beginPath(); ctx.arc(0, -145, 9, 0, Math.PI * 2); ctx.fill();
        const bowY = active ? Math.sin(t * 7) * 32 * vib : 0;
        ctx.strokeStyle = "#f7eed7"; ctx.lineWidth = 2.4;
        ctx.beginPath(); ctx.moveTo(-72, 18 + bowY); ctx.lineTo(72, 18 + bowY); ctx.stroke();
        ctx.restore();
      }
      function drawFlute(x, y, active, vib) {
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.42);
        const metal = ctx.createLinearGradient(-140, -10, 140, 10);
        metal.addColorStop(0, "#9b8c6b"); metal.addColorStop(0.5, "#f4e6c2"); metal.addColorStop(1, "#7c6d4e");
        ctx.fillStyle = metal; ctx.fillRect(-142, -7.5, 284, 15);
        ctx.fillStyle = "#d4b87a";
        for (let k = -95; k <= 105; k += 22) { ctx.beginPath(); ctx.arc(k, -9, 4.2, 0, Math.PI * 2); ctx.fill(); }
        ctx.restore();
        if (active) {
          for (let k = 0; k < 4; k++) {
            const rad = 16 + ((t * 26 + k * 14) % 62) * vib;
            ctx.strokeStyle = `rgba(245,230,185,${Math.max(0, 0.55 - rad / 100).toFixed(2)})`;
            ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(x + 70, y - 32, rad, 0, Math.PI * 2); ctx.stroke();
          }
        }
      }

      function loop() {
        t += 0.04;
        const vol = Number(document.getElementById("vol19").value);
        players.forEach(p => {
          const want = (p.touching || p.latched) ? 1 : 0;
          p.gain += (want - p.gain) * 0.14;
          p.vib *= 0.94;
          if (p.b64) {
            p.audio.volume = Math.max(0, Math.min(1, vol * p.gain));
            if (want === 0 && p.gain < 0.03 && !p.audio.paused) p.audio.pause();
          }
        });
        const bg = ctx.createRadialGradient(W/2, H/2, 40, W/2, H/2, 460);
        bg.addColorStop(0, "#14221c"); bg.addColorStop(1, "#060a08");
        ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
        drawHarp(145, 225, players[0].touching || players[0].latched, Math.max(0.4, players[0].vib));
        drawViolin(390, 232, players[1].touching || players[1].latched, Math.max(0.4, players[1].vib));
        drawFlute(635, 232, players[2].touching || players[2].latched, Math.max(0.4, players[2].vib));
        const labels = ["Harp", "Violin", "Flute"];
        ZONES.forEach((z, i) => {
          ctx.fillStyle = "#efe1be"; ctx.font = "13px sans-serif"; ctx.textAlign = "center";
          ctx.fillText(labels[i], z.x, H - 24);
        });
        requestAnimationFrame(loop);
      }
      syncCards(); loop(); setFrameHeight();
    }

    // ----------------------------------------------------------------------------
    // DÍA 20: 6 CONSTELACIONES (VÍNCULO CORREGIDO) + GALERÍA + CARTA Y SORPRESA
    // ----------------------------------------------------------------------------
    function mountDay20(root) {
      const CONSTS = [
        { name: "✦ Corazón",  pts: [[0.50,0.80],[0.24,0.52],[0.32,0.28],[0.50,0.42],[0.68,0.28],[0.76,0.52]] },
        { name: "✶ Estrella", pts: [[0.50,0.16],[0.78,0.34],[0.78,0.68],[0.50,0.86],[0.22,0.68],[0.22,0.34]] },
        { name: "♕ Corona",   pts: [[0.18,0.74],[0.24,0.34],[0.40,0.56],[0.50,0.22],[0.60,0.56],[0.76,0.34],[0.82,0.74]] },
        { name: "❀ Cerezo",   pts: [[0.50,0.20],[0.78,0.42],[0.66,0.78],[0.34,0.78],[0.22,0.42]] },
        { name: "∞ Vínculo",  pts: [[0.18,0.52],[0.34,0.28],[0.52,0.52],[0.70,0.74],[0.84,0.50],[0.68,0.28],[0.46,0.54],[0.30,0.74]] },
        { name: "☾ Luna",     pts: [[0.70,0.20],[0.42,0.26],[0.26,0.50],[0.42,0.74],[0.70,0.80],[0.50,0.50]] },
      ];

      root.innerHTML = `
        <div class="head">
          <div class="kicker">Cierre · Día 20</div>
          <h1 class="title">Seis constelaciones para tu carta</h1>
          <p class="sub">Conecta las 6 constelaciones en orden exacto. Al terminar verás su galería completa, mi carta y la sorpresa final.</p>
        </div>
        <div class="surface">
          <div class="bar">
            <div class="pills" id="cTabs"></div>
            <span id="st20">0 / 6 completas</span>
          </div>
          <div class="grid">
            <div class="box">
              <canvas id="c20" width="660" height="470"></canvas>
              <div class="bar" style="margin:0;padding:10px 14px;border-bottom:none;border-top:1px solid rgba(212,184,122,0.18);">
                <span id="note20" style="color:var(--gold-soft);text-transform:none;letter-spacing:0;">Une la estrella 1 para comenzar.</span>
                <button class="btn" id="rst20">Reiniciar figura</button>
              </div>
            </div>
            <div class="side">
              <div><label>Progreso total</label><div class="meter"><i id="m20"></i></div></div>
              <div class="hint" id="rule20">Dificultad: secuencia estricta. Si tocas otro nodo antes de tiempo, el tramo vuelve al 1.</div>
              <button class="btn primary" id="openVault" disabled>Abrir carta y sorpresa</button>
            </div>
          </div>
          <div class="gallery" id="gallery20"></div>
          <div class="vault-card locked" id="vault20">
            <h3>Carta sellada</h3>
            <p style="margin:0;">Completa las 6 constelaciones para desbloquear tu carta y la sorpresa final.</p>
          </div>
        </div>
      `;

      let activeC = 0, step = 0, t = 0;
      const done = Array(CONSTS.length).fill(false);

      const tabs = document.getElementById("cTabs");
      const gal = document.getElementById("gallery20");
      const miniCanvases = [];

      CONSTS.forEach((c, i) => {
        const b = document.createElement("button");
        b.type = "button"; b.className = "pill"; b.textContent = c.name;
        b.addEventListener("click", () => { activeC = i; step = done[i] ? CONSTS[i].pts.length : 0; sync20(); });
        tabs.appendChild(b);

        const item = document.createElement("div");
        item.className = "gal-item";
        item.id = `gal_${i}`;
        const mc = document.createElement("canvas");
        mc.width = 160; mc.height = 92;
        const cap = document.createElement("div");
        cap.className = "gal-cap"; cap.textContent = `${c.name} · pendiente`;
        item.appendChild(mc); item.appendChild(cap);
        gal.appendChild(item);
        miniCanvases.push({ mc, cap, item });
      });

      function drawMini(idx) {
        const { mc, cap, item } = miniCanvases[idx];
        const mctx = mc.getContext("2d");
        mctx.clearRect(0, 0, mc.width, mc.height);
        const pts = CONSTS[idx].pts;
        if (!done[idx]) { item.className = "gal-item"; cap.textContent = `${CONSTS[idx].name} · pendiente`; return; }
        item.className = "gal-item done";
        cap.textContent = `${CONSTS[idx].name} · lista`;
        mctx.strokeStyle = "#f4e2ad"; mctx.lineWidth = 1.8; mctx.beginPath();
        pts.forEach((p, i) => {
          const x = p[0] * mc.width, y = p[1] * mc.height;
          if (i === 0) mctx.moveTo(x, y); else mctx.lineTo(x, y);
        });
        mctx.closePath(); mctx.stroke();
        pts.forEach(p => {
          mctx.fillStyle = "#fff3cf"; mctx.beginPath(); mctx.arc(p[0]*mc.width, p[1]*mc.height, 3, 0, Math.PI*2); mctx.fill();
        });
      }

      function sync20() {
        const completed = done.filter(Boolean).length;
        document.getElementById("st20").textContent = `${completed} / ${CONSTS.length} completas`;
        document.getElementById("m20").style.width = `${(completed / CONSTS.length) * 100}%`;
        [...tabs.children].forEach((b, i) => {
          b.className = "pill " + (done[i] ? "done" : i === activeC ? "active" : "");
        });
        CONSTS.forEach((_, i) => drawMini(i));
        const openBtn = document.getElementById("openVault");
        openBtn.disabled = completed < CONSTS.length;
        if (completed === CONSTS.length) {
          document.getElementById("note20").textContent = "Las 6 constelaciones brillan en tu galería. Ya puedes abrir tu carta y sorpresa.";
        }
      }

      const canvas = document.getElementById("c20"), ctx = canvas.getContext("2d");
      const W = canvas.width, H = canvas.height;
      const stars = Array.from({length:120}, () => ({ x:Math.random()*W, y:Math.random()*H, r:0.6+Math.random()*1.5, p:Math.random()*6.28 }));

      canvas.addEventListener("pointerdown", (e) => {
        if (done[activeC]) return;
        const r = canvas.getBoundingClientRect();
        const mx = (e.clientX - r.left) * (W / r.width), my = (e.clientY - r.top) * (H / r.height);
        const pts = CONSTS[activeC].pts;
        let bestIdx = -1, bestDist = 30;
        pts.forEach((p, i) => {
          const d = Math.hypot(mx - p[0]*W, my - p[1]*H);
          if (d <= bestDist) { bestDist = d; bestIdx = i; }
        });
        if (bestIdx === -1) return;
        if (bestIdx === step) {
          step++;
          document.getElementById("note20").textContent = `Nodo ${step} / ${pts.length} conectado.`;
          if (step === pts.length) {
            done[activeC] = true;
            document.getElementById("note20").textContent = `${CONSTS[activeC].name} completada.`;
            if (activeC < CONSTS.length - 1 && !done[activeC + 1]) { activeC++; step = 0; }
          }
        } else {
          step = 0;
          document.getElementById("note20").textContent = "Secuencia interrumpida: vuelve a empezar esta constelación desde el 1.";
        }
        sync20();
      });

      document.getElementById("rst20").addEventListener("click", () => {
        done[activeC] = false; step = 0;
        document.getElementById("note20").textContent = "Figura reiniciada; conecta desde el 1.";
        sync20();
      });

      document.getElementById("openVault").addEventListener("click", () => {
        const v = document.getElementById("vault20");
        v.classList.remove("locked");
        v.innerHTML = `
          <h3>Para ti, con todo mi amor</h3>
          <p style="margin:0;">${DATA.carta20}</p>
          <div class="surprise-box">${DATA.sorpresa20}</div>
        `;
        setFrameHeight();
      });

      function loop() {
        t += 0.025;
        const g = ctx.createLinearGradient(0,0,0,H); g.addColorStop(0,"#040812"); g.addColorStop(1,"#15262e");
        ctx.fillStyle = g; ctx.fillRect(0,0,W,H);
        stars.forEach(s => {
          ctx.fillStyle = `rgba(245,238,220,${(0.25+Math.sin(t*2+s.p)*0.35).toFixed(2)})`;
          ctx.beginPath(); ctx.arc(s.x,s.y,s.r,0,Math.PI*2); ctx.fill();
        });
        const pts = CONSTS[activeC].pts;
        if (step > 1 || done[activeC]) {
          const limit = done[activeC] ? pts.length : step;
          ctx.strokeStyle = "#f4e2ad"; ctx.lineWidth = 2.4; ctx.beginPath();
          for (let i = 0; i < limit; i++) {
            const x = pts[i][0]*W, y = pts[i][1]*H;
            if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
          }
          if (done[activeC]) ctx.closePath();
          ctx.stroke();
        }
        pts.forEach((p, i) => {
          const x = p[0]*W, y = p[1]*H;
          const reached = done[activeC] || i < step;
          const next = !done[activeC] && i === step;
          ctx.fillStyle = reached ? "#fff3cf" : (next ? "#f5d78e" : "rgba(183,194,204,0.45)");
          ctx.beginPath(); ctx.arc(x, y, reached ? 6.5 : 5.5, 0, Math.PI*2); ctx.fill();
          ctx.fillStyle = "#efe1be"; ctx.font = "12px sans-serif"; ctx.textAlign = "center";
          ctx.fillText(`${i+1}`, x, y - 13);
        });
        requestAnimationFrame(loop);
      }
      sync20(); loop(); setFrameHeight();
    }

    const mount = document.getElementById("root");
    if (DATA.dia === 18) mountDay18(mount);
    else if (DATA.dia === 19) mountDay19(mount);
    else if (DATA.dia === 20) mountDay20(mount);
    </script>
    </body>
    </html>
    """.replace("__PAYLOAD_JSON__", json.dumps(payload, ensure_ascii=False))

        st.components.v1.html(html_final, height=1180, scrolling=True)

#______________________________
    elif dia == 21:
        import streamlit.components.v1 as components

        html_game = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<title>THE LOST FOREST — Día 21</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; user-select: none; }
  html, body {
    width: 100%; height: 100%;
    background: #07110e;
    overflow: hidden;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace;
    color: #e9f5ee;
  }
  #game-shell {
    position: relative;
    width: 100vw;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: radial-gradient(circle at 50% 35%, #122a22 0%, #07110e 78%);
  }
  canvas#game {
    width: 100%;
    height: 100%;
    max-width: 1280px;
    max-height: 720px;
    aspect-ratio: 16 / 9;
    image-rendering: pixelated;
    image-rendering: crisp-edges;
    border-radius: 10px;
    box-shadow: 0 24px 80px rgba(0, 0, 0, 0.75), 0 0 0 1px rgba(126, 224, 184, 0.16);
    background: #091713;
  }
  .hud {
    position: absolute;
    top: 14px;
    left: 50%;
    transform: translateX(-50%);
    width: min(1240px, calc(100vw - 24px));
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    pointer-events: none;
    z-index: 5;
  }
  .hud-group {
    display: flex;
    align-items: center;
    gap: 10px;
    background: rgba(8, 20, 16, 0.72);
    backdrop-filter: blur(6px);
    border: 1px solid rgba(154, 232, 198, 0.22);
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 12px;
    letter-spacing: 0.06em;
    pointer-events: auto;
  }
  .hud-title { color: #f6cf79; font-weight: 700; text-transform: uppercase; }
  .hud-meter {
    width: 96px; height: 7px;
    background: rgba(255,255,255,0.12);
    border-radius: 999px;
    overflow: hidden;
  }
  .hud-meter > i {
    display: block; height: 100%; width: 0%;
    background: linear-gradient(90deg, #43d9ad, #f6cf79);
    transition: width 0.15s linear;
  }
  .hud-btn {
    background: rgba(18, 43, 35, 0.85);
    color: #e9f5ee;
    border: 1px solid rgba(154, 232, 198, 0.35);
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 11px;
    font-family: inherit;
    cursor: pointer;
  }
  .hud-btn:hover { background: rgba(34, 77, 63, 0.95); }
  .overlay {
    position: absolute;
    inset: 0;
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 18px;
    background: radial-gradient(circle at 50% 45%, rgba(9, 24, 19, 0.62), rgba(4, 10, 8, 0.9));
    z-index: 10;
    text-align: center;
    padding: 24px;
  }
  .overlay.active { display: flex; }
  .overlay h1 {
    font-size: clamp(28px, 5vw, 56px);
    letter-spacing: 0.14em;
    color: #f8d583;
    text-shadow: 0 4px 0 #3a230b, 0 0 28px rgba(248, 213, 131, 0.35);
  }
  .overlay p {
    max-width: 560px;
    font-size: clamp(13px, 1.8vw, 16px);
    line-height: 1.6;
    color: #cde8dc;
  }
  .cta-btn {
    background: linear-gradient(180deg, #f39c38, #c9681b);
    color: #fff8eb;
    border: 2px solid #ffd88a;
    border-radius: 10px;
    padding: 13px 32px;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    cursor: pointer;
    box-shadow: 0 8px 24px rgba(201, 104, 27, 0.45);
  }
  .cta-btn:hover { transform: translateY(-1px); filter: brightness(1.06); }
  .cta-btn.secondary {
    background: rgba(16, 38, 31, 0.9);
    border-color: rgba(154, 232, 198, 0.5);
    box-shadow: none;
  }
  .touch-controls {
    position: absolute;
    bottom: 16px;
    left: 16px;
    right: 16px;
    display: none;
    justify-content: space-between;
    align-items: flex-end;
    z-index: 8;
    pointer-events: none;
  }
  @media (pointer: coarse), (max-width: 820px) {
    .touch-controls { display: flex; }
  }
  .touch-cluster { display: flex; gap: 12px; pointer-events: auto; }
  .t-btn {
    width: 62px; height: 62px;
    border-radius: 16px;
    background: rgba(10, 26, 21, 0.65);
    border: 1.5px solid rgba(166, 238, 206, 0.42);
    color: #e9f5ee;
    font-size: 18px;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    backdrop-filter: blur(4px);
    touch-action: none;
  }
  .t-btn.pressed {
    background: rgba(243, 156, 56, 0.78);
    border-color: #ffe09e;
    transform: scale(0.95);
  }
</style>
</head>
<body>
<div id="game-shell">
  <div class="hud">
    <div class="hud-group">
      <span class="hud-title" id="hud-level">NIVEL 1 — THE ENCHANTED WOODS</span>
      <span>|</span>
      <span id="hud-crystals">CRISTALES 0/0</span>
      <span>|</span>
      <span id="hud-lives">VIDAS ●●●</span>
      <div class="hud-meter"><i id="hud-progress"></i></div>
    </div>
    <div class="hud-group">
      <button class="hud-btn" id="btn-mute" type="button">AUDIO: ON</button>
      <button class="hud-btn" id="btn-pause" type="button">PAUSA (P)</button>
    </div>
  </div>

  <canvas id="game" width="1280" height="720"></canvas>

  <div class="overlay active" id="screen-start">
    <h1>THE LOST FOREST</h1>
    <p>Explora tres mundos, reúne todos los cristales para desbloquear el logro de explorador perfecto y derrota al guardián final para encontrar al búho.</p>
    <button class="cta-btn" id="btn-start" type="button">START GAME</button>
  </div>

  <div class="overlay" id="screen-pause">
    <h1>PAUSA</h1>
    <p>El bosque aguarda en silencio.</p>
    <div style="display:flex; gap:12px; flex-wrap:wrap; justify-content:center;">
      <button class="cta-btn" id="btn-resume" type="button">CONTINUAR</button>
      <button class="cta-btn secondary" id="btn-restart-pause" type="button">REINICIAR</button>
    </div>
  </div>

  <div class="overlay" id="screen-gameover">
    <h1>GAME OVER</h1>
    <p>Las sombras del bosque apagaron la última chispa. Vuelve al punto de control o reinicia la travesía.</p>
    <button class="cta-btn" id="btn-retry" type="button">VOLVER A INTENTAR</button>
  </div>

  <div class="overlay" id="screen-victory">
    <h1>¡SANTUARIO LIBERADO!</h1>
    <p id="victory-msg">¡Lo lograste! Derrotaste al guardián del santuario y encontraste al búho. ¡Si reuniste todos los cristales, también conquistaste el logro de explorador perfecto!</p>
    <button class="cta-btn" id="btn-calendar" type="button">VOLVER AL CALENDARIO</button>
  </div>

  <div class="touch-controls">
    <div class="touch-cluster">
      <button class="t-btn" data-key="left" type="button">◀</button>
      <button class="t-btn" data-key="right" type="button">▶</button>
    </div>
    <div class="touch-cluster">
      <button class="t-btn" data-key="run" type="button">RUN</button>
      <button class="t-btn" data-key="jump" type="button">▲</button>
    </div>
  </div>
</div>

<script>
(() => {
  const canvas = document.getElementById("game");
  const ctx = canvas.getContext("2d");
  ctx.imageSmoothingEnabled = false;

  const W = canvas.width, H = canvas.height, TILE = 48;
  const hudLevel = document.getElementById("hud-level");
  const hudCrystals = document.getElementById("hud-crystals");
  const hudLives = document.getElementById("hud-lives");
  const hudProgress = document.getElementById("hud-progress");
  const btnMute = document.getElementById("btn-mute");
  const btnPause = document.getElementById("btn-pause");
  const screens = {
    start: document.getElementById("screen-start"),
    pause: document.getElementById("screen-pause"),
    gameover: document.getElementById("screen-gameover"),
    victory: document.getElementById("screen-victory"),
  };

  const AudioEngine = (() => {
    let ac = null, muted = false, ambientStarted = false;
    function ensure() {
      if (!ac) {
        const AC = window.AudioContext || window.webkitAudioContext;
        if (AC) ac = new AC();
      }
      if (ac && ac.state === "suspended") ac.resume().catch(() => {});
      if (ac && !ambientStarted) startAmbient();
    }
    function startAmbient() {
      ambientStarted = true;
      const bufSize = ac.sampleRate * 2;
      const buf = ac.createBuffer(1, bufSize, ac.sampleRate);
      const data = buf.getChannelData(0);
      let last = 0;
      for (let i = 0; i < bufSize; i++) {
        const white = Math.random() * 2 - 1;
        data[i] = (last + 0.02 * white) / 1.02;
        last = data[i];
      }
      const noise = ac.createBufferSource();
      noise.buffer = buf; noise.loop = true;
      const filter = ac.createBiquadFilter();
      filter.type = "bandpass"; filter.frequency.value = 340; filter.Q.value = 1.6;
      const gain = ac.createGain(); gain.gain.value = 0.035;
      noise.connect(filter).connect(gain).connect(ac.destination); noise.start();

      const notes = [261.63, 329.63, 392.0, 493.88, 587.33];
      let step = 0;
      setInterval(() => {
        if (!ac || muted || state.mode !== "playing") return;
        const osc = ac.createOscillator(), g = ac.createGain();
        osc.type = "triangle";
        osc.frequency.value = notes[step % notes.length] * (state.levelIdx === 2 ? 0.75 : 1);
        g.gain.setValueAtTime(0.0001, ac.currentTime);
        g.gain.exponentialRampToValueAtTime(0.022, ac.currentTime + 0.25);
        g.gain.exponentialRampToValueAtTime(0.0001, ac.currentTime + 2.1);
        osc.connect(g).connect(ac.destination); osc.start(); osc.stop(ac.currentTime + 2.2);
        step++;
      }, 2400);
    }
    function tone(freq, dur, type = "sine", vol = 0.08, slide = 0) {
      if (!ac || muted) return;
      const t = ac.currentTime, osc = ac.createOscillator(), g = ac.createGain();
      osc.type = type; osc.frequency.setValueAtTime(freq, t);
      if (slide) osc.frequency.exponentialRampToValueAtTime(Math.max(40, freq + slide), t + dur);
      g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      osc.connect(g).connect(ac.destination); osc.start(t); osc.stop(t + dur + 0.02);
    }
    return {
      ensure,
      toggleMute() { ensure(); muted = !muted; btnMute.textContent = muted ? "AUDIO: OFF" : "AUDIO: ON"; },
      jump() { tone(310, 0.14, "triangle", 0.08, 220); },
      land() { tone(120, 0.08, "sine", 0.06, -45); },
      step() { tone(175 + Math.random() * 40, 0.045, "triangle", 0.025, -30); },
      crystal() { tone(660, 0.12, "sine", 0.08, 120); setTimeout(() => tone(990, 0.18, "triangle", 0.07, 180), 70); },
      door() { tone(220, 0.25, "sawtooth", 0.05, 110); setTimeout(() => tone(330, 0.35, "triangle", 0.07, 220), 120); },
      hurt() { tone(190, 0.24, "sawtooth", 0.09, -120); },
      victory() { [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => setTimeout(() => tone(f, 0.32, "triangle", 0.08, 20), i * 130)); }
    };
  })();

  function makePixelSprite(grid, palette, scale = 3) {
    const h = grid.length, w = grid[0].length;
    const c = document.createElement("canvas");
    c.width = w * scale; c.height = h * scale;
    const g = c.getContext("2d");
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const ch = grid[y][x];
      if (ch === "." || !palette[ch]) continue;
      g.fillStyle = palette[ch]; g.fillRect(x * scale, y * scale, scale, scale);
    }
    return c;
  }

  // Zorrito rediseñado: silueta más grande, cola voluminosa, hocico y patas visibles.
  // Cada pose se dibuja en una resolución interna alta para conservar los detalles.
  function makeFoxFrame(pose = "idle", phase = 0) {
    const c = document.createElement("canvas"); c.width = 112; c.height = 88;
    const g = c.getContext("2d"); g.imageSmoothingEnabled = false;
    const pixel = (x,y,w,h,color) => { g.fillStyle=color; g.fillRect(x,y,w,h); };
    const poly = (pts,color) => { g.fillStyle=color; g.beginPath(); g.moveTo(pts[0][0],pts[0][1]); for(let i=1;i<pts.length;i++)g.lineTo(pts[i][0],pts[i][1]); g.closePath(); g.fill(); };
    const bob = pose === "jump" ? -3 : (pose === "fall" ? 2 : 0);
    g.save(); g.translate(0,bob);
    // Cola grande y esponjosa, detrás del cuerpo.
    poly([[58,48],[70,35],[84,32],[99,39],[105,51],[99,65],[84,70],[69,62],[59,59]],"#b94f19");
    poly([[76,38],[88,36],[99,43],[103,52],[96,62],[86,64],[92,54],[86,47]],"#f7ead1");
    poly([[57,48],[72,39],[84,43],[90,54],[83,64],[67,62],[57,57]],"#e87825");
    // Orejas y cabeza.
    poly([[22,31],[25,8],[41,23],[47,31]],"#a94316");
    poly([[27,25],[29,15],[38,25]],"#f5b18a");
    poly([[48,29],[62,7],[68,34],[60,42]],"#a94316");
    poly([[54,28],[62,16],[64,31]],"#f5b18a");
    g.fillStyle="#e87825"; g.beginPath(); g.ellipse(44,38,27,23,0,0,Math.PI*2); g.fill();
    // Mejillas y pecho crema.
    g.fillStyle="#fff0d7"; g.beginPath(); g.ellipse(48,49,20,13,0,0,Math.PI*2); g.fill();
    g.fillStyle="#fff5e5"; g.beginPath(); g.ellipse(43,67,13,15,0,0,Math.PI*2); g.fill();
    // Ojos, cejas y hocico.
    pixel(29,34,5,8,"#241811"); pixel(52,34,5,8,"#241811");
    pixel(30,35,2,2,"#ffffff"); pixel(53,35,2,2,"#ffffff");
    poly([[35,44],[45,43],[53,47],[49,54],[39,54],[32,49]],"#fff8eb");
    pixel(43,44,6,4,"#342019"); pixel(46,46,3,2,"#17110e");
    // Patas animadas.
    let legA=0,legB=0;
    if(pose==="run" || pose==="walk"){legA=Math.sin(phase)*7;legB=-legA;}
    if(pose==="jump"){legA=-5;legB=5;}
    if(pose==="fall"){legA=4;legB=4;}
    g.save(); g.translate(0,legA); poly([[29,66],[41,66],[40,81],[30,82]],"#b94f19"); pixel(28,78,14,5,"#3b241a"); g.restore();
    g.save(); g.translate(0,legB); poly([[49,66],[61,65],[64,80],[53,82]],"#c85b1d"); pixel(51,78,15,5,"#3b241a"); g.restore();
    // Brillo y mechones.
    pixel(20,43,3,5,"#f6a34e"); pixel(66,48,3,5,"#f6a34e");
    g.restore(); return c;
  }
  const foxFrames = {
    idle: makeFoxFrame("idle",0),
    walk: [makeFoxFrame("walk",0),makeFoxFrame("walk",1.6)],
    run: [makeFoxFrame("run",0),makeFoxFrame("run",2.2)],
    jump: makeFoxFrame("jump",0),
    fall: makeFoxFrame("fall",0)
  };

  // Búho rediseñado: silueta redonda, penachos, ojos grandes y pecho con plumas.
  function makeOwlSprite() {
    const c = document.createElement("canvas"); c.width = 128; c.height = 144;
    const g = c.getContext("2d"); g.imageSmoothingEnabled = false;
    const ellipse = (x,y,rx,ry,color) => { g.fillStyle=color; g.beginPath(); g.ellipse(x,y,rx,ry,0,0,Math.PI*2); g.fill(); };
    const poly = (pts,color) => { g.fillStyle=color; g.beginPath(); g.moveTo(pts[0][0],pts[0][1]); pts.slice(1).forEach(q=>g.lineTo(q[0],q[1])); g.closePath(); g.fill(); };
    // Alas y cuerpo
    ellipse(64,83,43,52,"#49372f"); ellipse(64,86,34,45,"#80604a");
    ellipse(28,88,15,32,"#5a4235"); ellipse(100,88,15,32,"#5a4235");
    // Penachos característicos
    poly([[28,43],[20,9],[48,29]],"#49372f"); poly([[100,43],[108,9],[80,29]],"#49372f");
    poly([[29,35],[26,19],[41,31]],"#c49a70"); poly([[99,35],[102,19],[87,31]],"#c49a70");
    // Cara y discos faciales
    ellipse(64,52,43,39,"#604735"); ellipse(43,54,23,25,"#f2e6cf"); ellipse(85,54,23,25,"#f2e6cf");
    // Ojos grandes, iris ámbar y brillo
    ellipse(44,54,12,14,"#d49a3e"); ellipse(84,54,12,14,"#d49a3e");
    ellipse(45,55,6,9,"#171513"); ellipse(83,55,6,9,"#171513");
    ellipse(47,51,2.8,3.5,"#ffffff"); ellipse(85,51,2.8,3.5,"#ffffff");
    // Pico y cejitas
    poly([[57,66],[71,66],[64,78]],"#e5a43c");
    g.strokeStyle="#38271f"; g.lineWidth=4; g.beginPath(); g.moveTo(31,37);g.quadraticCurveTo(43,30,54,39);g.moveTo(74,39);g.quadraticCurveTo(86,30,97,37);g.stroke();
    // Pecho claro y pequeñas plumas
    ellipse(64,103,25,29,"#eadcc2");
    for(let r=0;r<3;r++) for(let k=0;k<3;k++) { const x=52+k*12+(r%2)*5, y=88+r*12; poly([[x,y],[x+4,y+5],[x,y+10],[x-4,y+5]],"#c6ad8e"); }
    // Patitas
    g.strokeStyle="#d88b32"; g.lineWidth=5; g.lineCap="round";
    [52,76].forEach(x=>{g.beginPath();g.moveTo(x,127);g.lineTo(x-4,136);g.moveTo(x,127);g.lineTo(x+4,136);g.stroke();});
    // Brillitos
    ellipse(16,65,2,2,"#f8d889"); ellipse(112,70,2,2,"#f8d889");
    return c;
  }
  const owlSprite = makeOwlSprite();

  const LEVELS = [
    {
      name: "NIVEL 1 — THE ENCHANTED WOODS", skyTop: "#0a221c", skyMid: "#154235", skyBot: "#24604c",
      rayColor: "rgba(255, 232, 163, 0.08)", width: 3100, spawn: { x: 110, y: 460 }, checkpoint: { x: 1520, y: 460 },
      door: { x: 2920, y: 420, need: 3 },
      platforms: [
        { x: 0, y: 560, w: 860, h: 160, kind: "moss" }, { x: 520, y: 455, w: 150, h: 26, kind: "bridge" },
        { x: 960, y: 560, w: 680, h: 160, kind: "moss" }, { x: 1140, y: 430, w: 180, h: 26, kind: "wood" },
        { x: 1740, y: 540, w: 560, h: 180, kind: "moss" }, { x: 1930, y: 410, w: 170, h: 26, kind: "bridge" },
        { x: 2390, y: 560, w: 710, h: 160, kind: "moss" },
      ],
      moving: [],
      crystals: [{ x: 420, y: 510 }, { x: 590, y: 405 }, { x: 1230, y: 380 }, { x: 2010, y: 360 }, { x: 2640, y: 505 }],
      enemies: [
        { x: 700, y: 522, minX: 560, maxX: 820, speed: 68, kind: "beetle" },
        { x: 1410, y: 522, minX: 1240, maxX: 1590, speed: 82, kind: "wisp" },
        { x: 2520, y: 522, minX: 2420, maxX: 2790, speed: 92, kind: "beetle" },
      ],
    },
    {
      name: "NIVEL 2 — THE ANCIENT RUINS", skyTop: "#0b1a26", skyMid: "#173747", skyBot: "#275b63",
      rayColor: "rgba(155, 240, 224, 0.08)", width: 3350, spawn: { x: 110, y: 460 }, checkpoint: { x: 1680, y: 440 },
      door: { x: 3160, y: 400, need: 4 },
      platforms: [
        { x: 0, y: 560, w: 620, h: 160, kind: "ruin" }, { x: 740, y: 510, w: 320, h: 210, kind: "ruin" },
        { x: 1580, y: 540, w: 540, h: 180, kind: "ruin" }, { x: 1760, y: 390, w: 180, h: 26, kind: "bridge" },
        { x: 2520, y: 520, w: 830, h: 200, kind: "ruin" },
      ],
      moving: [
        { x: 1160, y: 490, w: 150, h: 24, axis: "x", range: 220, speed: 1.5, phase: 0, dx: 0, dy: 0 },
        { x: 2210, y: 490, w: 140, h: 24, axis: "y", range: 110, speed: 1.8, phase: 1.2, dx: 0, dy: 0 },
      ],
      crystals: [{ x: 460, y: 505 }, { x: 890, y: 455 }, { x: 1240, y: 425 }, { x: 1850, y: 335 }, { x: 2270, y: 345 }, { x: 2890, y: 465 }],
      enemies: [
        { x: 840, y: 472, minX: 760, maxX: 1020, speed: 105, kind: "wisp" },
        { x: 1880, y: 502, minX: 1640, maxX: 2060, speed: 115, kind: "beetle" },
        { x: 2740, y: 482, minX: 2560, maxX: 3020, speed: 125, kind: "wisp" },
      ],
    },
    {
      name: "NIVEL 3 — THE HEART OF THE FOREST", skyTop: "#130e24", skyMid: "#271b42", skyBot: "#452c5c",
      rayColor: "rgba(255, 206, 130, 0.09)", width: 3550, spawn: { x: 110, y: 460 }, checkpoint: { x: 1820, y: 460 },
      door: { x: 3260, y: 400, need: 5 },
      platforms: [
        { x: 0, y: 560, w: 580, h: 160, kind: "heart" }, { x: 720, y: 480, w: 340, h: 240, kind: "heart" },
        { x: 1220, y: 420, w: 280, h: 300, kind: "heart" }, { x: 1720, y: 560, w: 620, h: 160, kind: "heart" },
        { x: 2520, y: 500, w: 1030, h: 220, kind: "heart" },
      ],
      moving: [
        { x: 1530, y: 470, w: 135, h: 24, axis: "y", range: 95, speed: 2.1, phase: 0, dx: 0, dy: 0 },
        { x: 2370, y: 510, w: 135, h: 24, axis: "x", range: 90, speed: 2.2, phase: 0.7, dx: 0, dy: 0 },
      ],
      crystals: [{ x: 380, y: 505 }, { x: 890, y: 425 }, { x: 1360, y: 365 }, { x: 2010, y: 505 }, { x: 2740, y: 445 }, { x: 3040, y: 445 }],
      enemies: [
        { x: 860, y: 442, minX: 740, maxX: 1020, speed: 120, kind: "beetle" },
        { x: 1960, y: 522, minX: 1760, maxX: 2280, speed: 135, kind: "wisp" },
        { x: 2920, y: 462, minX: 2640, maxX: 3160, speed: 150, kind: "guardian" },
      ],
    },
    {
      name: "NIVEL 4 — THE FINAL SANCTUARY", skyTop: "#100d20", skyMid: "#251b3c", skyBot: "#49305e",
      rayColor: "rgba(255, 218, 150, 0.13)", width: 1500, spawn: { x: 130, y: 460 }, checkpoint: { x: 130, y: 460 },
      door: { x: 760, y: 430, need: 0 },
      platforms: [
        { x: 0, y: 560, w: 1500, h: 160, kind: "heart" },
        { x: 420, y: 470, w: 170, h: 24, kind: "bridge" },
        { x: 900, y: 470, w: 170, h: 24, kind: "bridge" },
      ],
      moving: [], crystals: [], enemies: [],
    },
  ];

  const state = {
    mode: "start", levelIdx: 0, time: 0, camX: 0, lives: 3, checkpointActive: false, doorUnlocked: false,
    collected: new Set(), particles: [],
    fireflies: Array.from({ length: 48 }, () => ({ x: Math.random() * 3600, y: 80 + Math.random() * 480, r: 1.5 + Math.random() * 2.5, phase: Math.random() * Math.PI * 2, spd: 0.4 + Math.random() * 0.6 })),
    leaves: Array.from({ length: 34 }, () => ({ x: Math.random() * 3600, y: Math.random() * 720, vx: -18 - Math.random() * 22, vy: 20 + Math.random() * 24, phase: Math.random() * 6 })),
    player: { x: 110, y: 460, w: 48, h: 58, vx: 0, vy: 0, facing: 1, onGround: false, riding: null, coyote: 0, jumpBuffer: 0, invuln: 0, stepTimer: 0 },
    enemies: [], moving: [], boss: null, bossDefeated: false,
    perfectLevels: new Set(), toast: "", toastTimer: 0,
  };

  function loadLevel(idx, keepLives = true) {
    const lvl = LEVELS[idx];
    state.levelIdx = idx;
    if (!keepLives) state.lives = 3;
    state.checkpointActive = false; state.doorUnlocked = false; state.collected = new Set(); state.particles = []; state.boss = null; state.bossDefeated = false;
    state.moving = lvl.moving.map(m => ({ ...m, baseX: m.x, baseY: m.y }));
    state.enemies = lvl.enemies.map(e => ({ ...e, dir: 1, phase: Math.random() * 6 }));
    // El santuario es una pantalla independiente: el jefe aparece al entrar.
    if (idx === LEVELS.length - 1) {
      state.boss = { x: 620, y: 445, baseY: 445, w: 112, h: 104, hp: 3, phase: 0, hitFlash: 0 };
      state.toast = "JEFE FINAL · SALTA SOBRE EL GUARDIÁN 3 VECES";
      state.toastTimer = 5;
    }
    state.player.x = lvl.spawn.x; state.player.y = lvl.spawn.y; state.player.vx = 0; state.player.vy = 0; state.player.onGround = false; state.player.riding = null; state.player.invuln = 0;
    state.camX = 0;
    updateHud();
  }
  function setMode(m) { const screenKey = m === "paused" ? "pause" : m; state.mode = m; Object.entries(screens).forEach(([k, el]) => el.classList.toggle("active", k === screenKey)); }
  function updateHud() {
    const lvl = LEVELS[state.levelIdx];
    hudLevel.textContent = lvl.name;
    hudCrystals.textContent = `CRISTALES ${state.collected.size}/${lvl.crystals.length}`;
    hudLives.textContent = `VIDAS ${"●".repeat(state.lives)}${"○".repeat(Math.max(0, 3 - state.lives))}`;
    const progressTarget = state.levelIdx === LEVELS.length - 1 ? 620 : (lvl.door.x - 80);
    hudProgress.style.width = `${Math.max(0, Math.min(100, (state.player.x / Math.max(1, progressTarget)) * 100))}%`;
  }

  const keys = { left: false, right: false, run: false, jump: false };
  window.addEventListener("keydown", (e) => {
    AudioEngine.ensure();
    if (["ArrowLeft", "ArrowRight", "ArrowUp", "Space", " "].includes(e.key)) e.preventDefault();
    if (e.key === "ArrowLeft" || e.key.toLowerCase() === "a") keys.left = true;
    if (e.key === "ArrowRight" || e.key.toLowerCase() === "d") keys.right = true;
    if (e.key === "Shift") keys.run = true;
    if (e.key === " " || e.key === "ArrowUp" || e.key.toLowerCase() === "w") { if (!keys.jump) state.player.jumpBuffer = 0.14; keys.jump = true; }
    if (e.key.toLowerCase() === "p" && (state.mode === "playing" || state.mode === "paused")) setMode(state.mode === "playing" ? "paused" : "playing");
  });
  window.addEventListener("keyup", (e) => {
    if (e.key === "ArrowLeft" || e.key.toLowerCase() === "a") keys.left = false;
    if (e.key === "ArrowRight" || e.key.toLowerCase() === "d") keys.right = false;
    if (e.key === "Shift") keys.run = false;
    if (e.key === " " || e.key === "ArrowUp" || e.key.toLowerCase() === "w") { keys.jump = false; if (state.player.vy < -180) state.player.vy *= 0.55; }
  });
  window.addEventListener("blur", () => { keys.left = keys.right = keys.run = keys.jump = false; });

  document.querySelectorAll(".t-btn").forEach(btn => {
    const k = btn.dataset.key;
    const down = (ev) => { ev.preventDefault(); AudioEngine.ensure(); btn.classList.add("pressed"); if (k === "jump" && !keys.jump) state.player.jumpBuffer = 0.14; keys[k] = true; };
    const up = (ev) => { ev.preventDefault(); btn.classList.remove("pressed"); keys[k] = false; if (k === "jump" && state.player.vy < -180) state.player.vy *= 0.55; };
    btn.addEventListener("pointerdown", down); btn.addEventListener("pointerup", up); btn.addEventListener("pointercancel", up); btn.addEventListener("pointerleave", up);
  });

  document.getElementById("btn-start").onclick = () => { AudioEngine.ensure(); loadLevel(0, false); setMode("playing"); };
  btnMute.onclick = () => AudioEngine.toggleMute();
  btnPause.onclick = () => { if (state.mode === "playing") setMode("paused"); };
  document.getElementById("btn-resume").onclick = () => setMode("playing");
  document.getElementById("btn-restart-pause").onclick = () => { loadLevel(0, false); setMode("playing"); };
  document.getElementById("btn-retry").onclick = () => {
    const lvl = LEVELS[state.levelIdx];
    state.lives = 3; state.player.x = state.checkpointActive ? lvl.checkpoint.x : lvl.spawn.x;
    state.player.y = state.checkpointActive ? lvl.checkpoint.y : lvl.spawn.y;
    state.player.vx = 0; state.player.vy = 0; state.player.onGround = false; state.player.riding = null; updateHud(); setMode("playing");
  };
  document.getElementById("btn-calendar").onclick = () => {
    if (window.parent && window.parent !== window) window.parent.postMessage({ type: "LOST_FOREST_RETURN_CALENDAR" }, "*");
  };

  function spawnBurst(x, y, color, count = 14) {
    for (let i = 0; i < count; i++) {
      const a = Math.random() * Math.PI * 2, sp = 40 + Math.random() * 150;
      state.particles.push({ x, y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp - 40, life: 0.45 + Math.random() * 0.4, maxLife: 0.85, color, size: 3 + Math.random() * 4 });
    }
  }
  function damagePlayer() {
    const p = state.player;
    if (p.invuln > 0) return;
    state.lives -= 1; p.invuln = 1.25; p.vy = -340;
    AudioEngine.hurt(); spawnBurst(p.x + p.w / 2, p.y + p.h / 2, "#ff6b6b", 18); updateHud();
    if (state.lives <= 0) setMode("gameover");
  }
  function rectsOverlap(a, b) { return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y; }

  function update(dt) {
    state.time += dt;
    const lvl = LEVELS[state.levelIdx], p = state.player;
    for (const f of state.fireflies) { f.x += Math.sin(state.time * f.spd + f.phase) * 10 * dt; f.y += Math.cos(state.time * f.spd * 0.8 + f.phase) * 8 * dt; }
    for (const lf of state.leaves) {
      lf.x += (lf.vx + Math.sin(state.time + lf.phase) * 16) * dt; lf.y += lf.vy * dt;
      if (lf.y > H + 20) { lf.y = -20; lf.x = Math.random() * lvl.width; }
      if (lf.x < 0) lf.x = lvl.width;
    }
    if (state.mode !== "playing") return;

    for (const m of state.moving) {
      const prevX = m.x, prevY = m.y, offset = Math.sin(state.time * m.speed + m.phase) * m.range;
      if (m.axis === "x") m.x = m.baseX + offset; else m.y = m.baseY + offset;
      m.dx = m.x - prevX; m.dy = m.y - prevY;
    }

    const dir = (keys.right ? 1 : 0) - (keys.left ? 1 : 0), maxSpd = keys.run ? 390 : 255;
    if (dir !== 0) {
      p.facing = dir;
      const accel = p.onGround ? 1900 : 1250;
      p.vx += dir * accel * dt;
      if (Math.abs(p.vx) > maxSpd) p.vx += (dir * maxSpd - p.vx) * Math.min(1, dt * 12);
    } else {
      const friction = p.onGround ? 1750 : 420;
      p.vx = Math.abs(p.vx) <= friction * dt ? 0 : p.vx - Math.sign(p.vx) * friction * dt;
    }

    // Si estaba sobre una plataforma móvil, viaja con ella antes de calcular el salto.
    if (p.riding) { p.x += p.riding.dx || 0; p.y += p.riding.dy || 0; }
    const prevX = p.x, prevY = p.y, wasGrounded = p.onGround;
    p.coyote = p.onGround ? 0.12 : Math.max(0, p.coyote - dt);
    p.jumpBuffer = Math.max(0, p.jumpBuffer - dt);
    if (p.jumpBuffer > 0 && p.coyote > 0) {
      p.vy = -625; p.onGround = false; p.riding = null; p.coyote = 0; p.jumpBuffer = 0;
      AudioEngine.jump(); spawnBurst(p.x + p.w / 2, p.y + p.h, "#a9f5d0", 8);
    }
    p.vy = Math.min(760, p.vy + 1320 * dt);
    const solids = [...lvl.platforms, ...state.moving];

    // Colisión horizontal separada: evita que una esquina lateral lo teletransporte.
    const nextX = Math.max(0, Math.min(lvl.width - p.w, p.x + p.vx * dt));
    p.x = nextX;
    for (const s of solids) {
      if (p.y + p.h <= s.y + 3 || p.y >= s.y + s.h - 2) continue;
      if (rectsOverlap(p, s)) {
        if (p.vx > 0 && prevX + p.w <= s.x + 3) p.x = s.x - p.w;
        else if (p.vx < 0 && prevX >= s.x + s.w - 3) p.x = s.x + s.w;
        else continue;
        p.vx = 0;
      }
    }

    // Colisión vertical por cruce de superficies: no atraviesa plataformas finas.
    const nextY = p.y + p.vy * dt;
    p.y = nextY; p.onGround = false; p.riding = null;
    for (const s of solids) {
      const horizontal = p.x + p.w > s.x + 3 && p.x < s.x + s.w - 3;
      if (!horizontal) continue;
      const prevBottom = prevY + p.h, nextBottom = nextY + p.h;
      if (p.vy >= 0 && prevBottom <= s.y + 5 && nextBottom >= s.y) {
        p.y = s.y - p.h; p.vy = 0; p.onGround = true; p.riding = s;
        if (!wasGrounded && nextBottom - prevBottom > 5) AudioEngine.land();
      } else if (p.vy < 0 && prevY >= s.y + s.h - 3 && nextY <= s.y + s.h) {
        p.y = s.y + s.h; p.vy = 0;
      }
    }

    if (p.y > H + 120) { damagePlayer(); p.x = state.checkpointActive ? lvl.checkpoint.x : lvl.spawn.x; p.y = state.checkpointActive ? lvl.checkpoint.y - p.h : lvl.spawn.y; p.vx = 0; p.vy = 0; p.riding = null; p.onGround = false; }
    if (p.invuln > 0) p.invuln = Math.max(0, p.invuln - dt);
    if (p.onGround && Math.abs(p.vx) > 45) { p.stepTimer -= dt * (keys.run ? 1.55 : 1); if (p.stepTimer <= 0) { AudioEngine.step(); p.stepTimer = 0.28; } }
    if (Math.hypot(p.x - lvl.checkpoint.x, p.y - lvl.checkpoint.y) < 68 && !state.checkpointActive) { state.checkpointActive = true; spawnBurst(lvl.checkpoint.x, lvl.checkpoint.y, "#7ef2c2", 16); }

    lvl.crystals.forEach((c, i) => {
      if (!state.collected.has(i) && Math.hypot(p.x + p.w / 2 - c.x, p.y + p.h / 2 - c.y) < 38) {
        state.collected.add(i); AudioEngine.crystal(); spawnBurst(c.x, c.y, "#6ef7dc", 16);
        if (state.collected.size >= lvl.door.need && !state.doorUnlocked) { state.doorUnlocked = true; AudioEngine.door(); spawnBurst(lvl.door.x + 24, lvl.door.y + 40, "#ffd88a", 26); }
        if (state.collected.size === lvl.crystals.length && !state.perfectLevels.has(state.levelIdx)) {
          state.perfectLevels.add(state.levelIdx); state.toast = "¡LOGRO! EXPLORADOR PERFECTO · TODOS LOS CRISTALES"; state.toastTimer = 4.2;
          spawnBurst(c.x, c.y, "#ffd88a", 30);
        }
        updateHud();
      }
    });

    for (const e of state.enemies) {
      e.x += e.dir * e.speed * dt;
      if (e.x < e.minX) { e.x = e.minX; e.dir = 1; }
      if (e.x > e.maxX) { e.x = e.maxX; e.dir = -1; }
      const box = { x: e.x - 18, y: e.y - 16, w: 36, h: 32 };
      if (rectsOverlap(p, box)) {
        if (p.vy > 0 && p.y + p.h - p.vy * dt <= e.y - 4) { p.vy = -420; e.x = -9999; spawnBurst(box.x + 18, box.y + 16, "#f8d583", 14); }
        else damagePlayer();
      }
    }

    const doorBox = { x: lvl.door.x - 10, y: lvl.door.y - 20, w: 68, h: 110 };
    if (state.doorUnlocked && rectsOverlap(p, doorBox)) {
      if (state.levelIdx < LEVELS.length - 1) loadLevel(state.levelIdx + 1, true);
      else if (!state.boss && !state.bossDefeated) {
        // Al llegar al santuario aparece el guardián final: hay que saltar sobre él tres veces.
        state.boss = { x: lvl.door.x + 145, y: 445, baseY: 445, w: 104, h: 104, hp: 3, phase: 0, hitFlash: 0 };
        state.toast = "¡EL GUARDIÁN DEL SANTUARIO! SALTA SOBRE ÉL 3 VECES"; state.toastTimer = 5;
        spawnBurst(state.boss.x + 52, state.boss.y + 52, "#c78bff", 32);
      }
    }

    if (state.boss && !state.bossDefeated) {
      const b = state.boss; b.phase += dt * 2.2; b.y = b.baseY + Math.sin(b.phase) * 17;
      b.hitFlash = Math.max(0, b.hitFlash - dt);
      const bossBox = { x: b.x, y: b.y, w: b.w, h: b.h };
      if (rectsOverlap(p, bossBox)) {
        const previousBottom = prevY + p.h;
        if (p.vy > 80 && previousBottom <= b.y + 22) {
          b.hp -= 1; b.hitFlash = 0.28; p.vy = -520; p.y = b.y - p.h;
          spawnBurst(b.x + b.w/2, b.y + 20, "#f6cf79", 24); AudioEngine.crystal();
          state.toast = b.hp > 0 ? `¡BUEN SALTO! AL GUARDIÁN LE QUEDAN ${b.hp} PUNTOS` : "¡GUARDIÁN DERROTADO!";
          state.toastTimer = 2.4;
          if (b.hp <= 0) {
            state.bossDefeated = true; state.boss = null; AudioEngine.victory();
            state.toast = "¡SANTUARIO LIBERADO! ENCONTRASTE AL BÚHO"; state.toastTimer = 4;
            spawnBurst(lvl.door.x + 300, lvl.door.y + 40, "#ffe39b", 60);
            setTimeout(() => { if (state.mode === "playing") setMode("victory"); }, 2200);
          }
        } else damagePlayer();
      }
    }
    state.toastTimer = Math.max(0, state.toastTimer - dt);

    state.particles = state.particles.filter(pt => { pt.x += pt.vx * dt; pt.y += pt.vy * dt; pt.vy += 260 * dt; pt.life -= dt; return pt.life > 0; });
    const targetCam = Math.max(0, Math.min(lvl.width - W, p.x - W * 0.36));
    state.camX += (targetCam - state.camX) * Math.min(1, dt * 6.5);
    updateHud();
  }

  function drawParallax(lvl) {
    const grad = ctx.createLinearGradient(0, 0, 0, H);
    grad.addColorStop(0, lvl.skyTop); grad.addColorStop(0.55, lvl.skyMid); grad.addColorStop(1, lvl.skyBot);
    ctx.fillStyle = grad; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = "rgba(8, 22, 20, 0.45)";
    for (let i = -1; i < 8; i++) {
      const px = i * 260 - (state.camX * 0.14) % 260;
      ctx.beginPath(); ctx.moveTo(px, H); ctx.lineTo(px + 130, 230); ctx.lineTo(px + 260, H); ctx.closePath(); ctx.fill();
    }
    ctx.fillStyle = "rgba(10, 34, 28, 0.65)";
    for (let i = -1; i < 12; i++) {
      const tx = i * 150 - (state.camX * 0.32) % 150;
      ctx.fillRect(tx + 58, 260, 34, 460); ctx.beginPath(); ctx.arc(tx + 75, 270, 68, 0, Math.PI * 2); ctx.fill();
    }
    ctx.save(); ctx.fillStyle = lvl.rayColor;
    for (let i = 0; i < 5; i++) {
      const rx = ((i * 310 - state.camX * 0.22) % (W + 400)) - 150;
      ctx.beginPath(); ctx.moveTo(rx, 0); ctx.lineTo(rx + 95, 0); ctx.lineTo(rx + 290, H); ctx.lineTo(rx + 150, H); ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  }

  function draw() {
    const lvl = LEVELS[state.levelIdx];
    drawParallax(lvl);
    ctx.save(); ctx.translate(-state.camX, 0);

    for (const s of [...lvl.platforms, ...state.moving]) {
      const bodyColor = s.kind === "ruin" ? "#3b4d52" : s.kind === "heart" ? "#352647" : "#4a321f";
      const topColor = s.kind === "ruin" ? "#4ca393" : s.kind === "heart" ? "#8c57b5" : "#2f8f5b";
      ctx.fillStyle = bodyColor; ctx.fillRect(s.x, s.y, s.w, s.h);
      ctx.fillStyle = topColor; ctx.fillRect(s.x, s.y, s.w, 14);
      for (let x = s.x; x < s.x + s.w; x += TILE) { ctx.fillStyle = "rgba(0,0,0,0.18)"; ctx.fillRect(x + TILE - 2, s.y + 14, 2, s.h - 14); }
    }

    const cp = lvl.checkpoint;
    ctx.fillStyle = "#5c4028"; ctx.fillRect(cp.x - 4, cp.y - 54, 8, 54);
    ctx.fillStyle = state.checkpointActive ? "#6ef7dc" : "#7a8b84"; ctx.fillRect(cp.x + 4, cp.y - 50, 26, 18);

    lvl.crystals.forEach((c, i) => {
      if (state.collected.has(i)) return;
      const bob = Math.sin(state.time * 3.2 + i) * 6;
      ctx.save(); ctx.translate(c.x, c.y + bob);
      ctx.fillStyle = "rgba(110, 247, 220, 0.25)"; ctx.beginPath(); ctx.arc(0, 0, 20, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#5ef2d6"; ctx.beginPath(); ctx.moveTo(0, -16); ctx.lineTo(11, 0); ctx.lineTo(0, 16); ctx.lineTo(-11, 0); ctx.closePath(); ctx.fill();
      ctx.restore();
    });

    const d = lvl.door;
    ctx.fillStyle = state.doorUnlocked ? "#f6cf79" : "#3a3532"; ctx.fillRect(d.x, d.y, 48, 86);
    ctx.strokeStyle = "#1b1612"; ctx.lineWidth = 3; ctx.strokeRect(d.x, d.y, 48, 86);

    for (const e of state.enemies) {
      if (e.x < -1000) continue;
      const bob = Math.sin(state.time * 6 + e.phase) * 3;
      ctx.fillStyle = e.kind === "guardian" ? "#b84dff" : e.kind === "wisp" ? "#48d1cc" : "#8b3a2b";
      ctx.beginPath(); ctx.arc(e.x, e.y + bob, e.kind === "guardian" ? 22 : 16, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#fff3b0"; ctx.fillRect(e.x - 7, e.y - 4 + bob, 4, 4); ctx.fillRect(e.x + 3, e.y - 4 + bob, 4, 4);
    }

    const p = state.player;
    ctx.fillStyle = "rgba(0,0,0,0.35)"; ctx.beginPath(); ctx.ellipse(p.x + p.w / 2, p.y + p.h + 2, 22, 6, 0, 0, Math.PI * 2); ctx.fill();
    let frame;
    if (!p.onGround) frame = p.vy < 0 ? foxFrames.jump : foxFrames.fall;
    else if (Math.abs(p.vx) > 250) frame = foxFrames.run[Math.floor(state.time * 12) % 2];
    else if (Math.abs(p.vx) > 35) frame = foxFrames.walk[Math.floor(state.time * 8) % 2];
    else frame = foxFrames.idle;
    if (!(p.invuln > 0 && Math.floor(state.time * 18) % 2 === 0)) {
      ctx.save(); ctx.translate(p.x + p.w / 2, p.y + p.h / 2); ctx.scale(p.facing, 1);
      ctx.drawImage(frame, -frame.width * 0.43, -frame.height * 0.49, 78, 72); ctx.restore();
    }

    if (state.levelIdx === LEVELS.length - 1) {
      const owlVisible = state.bossDefeated || state.mode === "victory";
      if (owlVisible) {
        const bob = Math.sin(state.time * 2.5) * 5;
        ctx.fillStyle = "rgba(255, 218, 135, 0.20)"; ctx.beginPath(); ctx.ellipse(lvl.door.x + 310, lvl.door.y + 116 + bob, 82, 20, 0, 0, Math.PI*2); ctx.fill();
        // Búho centrado en la zona segura del santuario, lejos del borde del canvas.
        ctx.drawImage(owlSprite, 1030, 390 + bob, 124, 140);
      }
    }
    if (state.boss) {
      const b = state.boss; const bob = Math.sin(b.phase) * 4;
      ctx.save(); ctx.translate(b.x, b.y + bob);
      ctx.fillStyle = "rgba(0,0,0,0.35)"; ctx.beginPath(); ctx.ellipse(52,108,54,10,0,0,Math.PI*2); ctx.fill();
      ctx.fillStyle = b.hitFlash > 0 ? "#fff0bd" : "#39284f"; ctx.beginPath(); ctx.ellipse(52,52,48,51,0,0,Math.PI*2); ctx.fill();
      ctx.fillStyle = "#744b91"; ctx.beginPath(); ctx.moveTo(12,26);ctx.lineTo(22,-5);ctx.lineTo(39,22);ctx.closePath();ctx.fill(); ctx.beginPath();ctx.moveTo(65,22);ctx.lineTo(84,-5);ctx.lineTo(93,30);ctx.closePath();ctx.fill();
      ctx.fillStyle="#f5d5ff";ctx.beginPath();ctx.ellipse(35,47,14,17,0,0,Math.PI*2);ctx.ellipse(68,47,14,17,0,0,Math.PI*2);ctx.fill();
      ctx.fillStyle="#9b4fff";ctx.beginPath();ctx.arc(36,48,7,0,Math.PI*2);ctx.arc(67,48,7,0,Math.PI*2);ctx.fill();
      ctx.fillStyle="#ffe17a";ctx.beginPath();ctx.moveTo(45,67);ctx.lineTo(60,67);ctx.lineTo(52,80);ctx.closePath();ctx.fill();
      ctx.restore();
      ctx.fillStyle="rgba(5,10,18,0.8)";ctx.fillRect(b.x-4,b.y-22,112,10);
      ctx.fillStyle="#d58cff";ctx.fillRect(b.x-2,b.y-20,108*(b.hp/3),6);
      ctx.fillStyle="#fff";ctx.font="bold 15px monospace";ctx.textAlign="center";ctx.fillText("GUARDIÁN DEL SANTUARIO",b.x+52,b.y-30);
    }
    if (state.toastTimer > 0 && state.toast) {
      ctx.save(); ctx.setTransform(1,0,0,1,0,0); ctx.globalAlpha = Math.min(1,state.toastTimer*2);
      ctx.fillStyle="rgba(5,15,13,0.88)";ctx.fillRect(210, H-112, W-420, 48);
      ctx.strokeStyle="#e9c879";ctx.lineWidth=2;ctx.strokeRect(210,H-112,W-420,48);
      ctx.fillStyle="#ffe7a6";ctx.font="bold 17px monospace";ctx.textAlign="center";ctx.fillText(state.toast,W/2,H-82);
      ctx.restore();
    }

    for (const f of state.fireflies) {
      const alpha = 0.35 + 0.55 * Math.sin(state.time * 3 + f.phase);
      ctx.fillStyle = `rgba(255, 240, 150, ${alpha.toFixed(2)})`; ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2); ctx.fill();
    }
    ctx.fillStyle = "rgba(142, 198, 120, 0.72)";
    for (const lf of state.leaves) ctx.fillRect(lf.x, lf.y, 6, 3);
    for (const pt of state.particles) { ctx.globalAlpha = Math.max(0, pt.life / pt.maxLife); ctx.fillStyle = pt.color; ctx.fillRect(pt.x, pt.y, pt.size, pt.size); }
    ctx.globalAlpha = 1; ctx.restore();
  }

  let last = performance.now();
  function loop(now) {
    const dt = Math.min(0.033, (now - last) / 1000); last = now;
    update(dt); draw(); requestAnimationFrame(loop);
  }
  loadLevel(0, false); requestAnimationFrame(loop);
})();
</script>
</body>
</html>
"""
        st.components.v1.html(html_game, height=740, scrolling=False)

#_________________________________________
    elif dia == 22:

        st.markdown("## 🎼 THE LITTLE MUSIC ROOM")
        st.markdown(
            "<p style='text-align:center;color:#D8C49A;'>A tiny world full of music, "
            "memories and little discoveries.</p>",
            unsafe_allow_html=True
        )

        html_dia22 = r"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        <style>
        *{box-sizing:border-box}
        body{margin:0;background:transparent;color:#f3e8d2;font-family:Georgia,serif}
        #music-game{width:100%;max-width:1000px;margin:auto;position:relative}
        .topbar{display:flex;justify-content:space-between;align-items:center;gap:10px;
          padding:10px 14px;background:linear-gradient(135deg,#20382e,#14251e);
          border:1px solid #b99a5b;border-radius:14px 14px 0 0;flex-wrap:wrap}
        .brand{font-size:clamp(15px,2.5vw,21px);letter-spacing:2px;color:#f0d9a5}
        .stats{font-size:12px;color:#d9c7a5}
        #scene-wrap{position:relative;background:#17271f;border-left:1px solid #b99a5b;
          border-right:1px solid #b99a5b;overflow:hidden}
        canvas{display:block;width:100%;height:auto;touch-action:none;image-rendering:pixelated}
        .hint{background:#20382e;border:1px solid #b99a5b;border-top:0;padding:10px 12px;
          text-align:center;color:#e8d7b6;font-size:13px}
        .hint strong{color:#f4d68f}
        .controls{display:flex;justify-content:space-between;align-items:center;gap:12px;
          padding:12px;background:#17271f;border:1px solid #b99a5b;border-top:0;border-radius:0 0 14px 14px}
        .pad{display:grid;grid-template-columns:42px 42px 42px;grid-template-rows:38px 38px 38px;gap:4px}
        .pad button,.action-btn,.modal button{border:1px solid #c6a96a;background:#31483a;color:#f6e9d1;
          border-radius:9px;font-family:Georgia,serif;cursor:pointer;touch-action:none}
        .pad button{font-size:17px}
        .pad .up{grid-column:2;grid-row:1}.pad .left{grid-column:1;grid-row:2}
        .pad .down{grid-column:2;grid-row:2}.pad .right{grid-column:3;grid-row:2}
        .action-area{display:flex;gap:8px;align-items:center;flex-wrap:wrap;justify-content:flex-end}
        .action-btn{padding:11px 15px;font-size:13px}
        button:active{transform:scale(.96);filter:brightness(1.2)}
        #overlay{position:absolute;inset:0;display:none;align-items:center;justify-content:center;
          background:rgba(9,17,13,.78);padding:14px;z-index:5}
        .modal{width:min(560px,100%);max-height:95%;overflow:auto;background:linear-gradient(145deg,#263d31,#14251d);
          border:1px solid #d0b477;border-radius:16px;padding:18px;box-shadow:0 15px 50px #0009;text-align:center}
        .modal h2{margin:4px 0 8px;color:#f0d7a1;font-size:23px}
        .modal p{color:#e4d7bd;line-height:1.55;font-size:14px}
        .note-row{display:flex;justify-content:center;gap:6px;flex-wrap:wrap;margin:14px 0}
        .note{min-width:43px;padding:10px 7px;border-radius:8px;background:#e8ddc6;color:#243329;
          border:1px solid #9e8656;font-weight:bold;cursor:pointer;font-family:Arial,sans-serif}
        .note.black{background:#29312d;color:#f4e6c9}
        .note.active{background:#d8b45e;box-shadow:0 0 14px #e8c66b}
        .sequence{min-height:35px;letter-spacing:3px;color:#f2d58e;font-size:19px;margin:12px 0}
        .modal button{padding:10px 16px;margin:5px;font-size:14px}
        .progress{display:flex;gap:6px;justify-content:center;margin:12px 0}
        .dot{width:22px;height:7px;border-radius:10px;background:#536255}
        .dot.done{background:#e4bf6a;box-shadow:0 0 8px #e4bf6a}
        .small{font-size:11px!important;color:#bdb39f!important}
        @media(max-width:520px){
          .controls{align-items:center;padding:8px}
          .pad{grid-template-columns:36px 36px 36px;grid-template-rows:34px 34px 34px}
          .action-btn{padding:10px;font-size:12px}
          .brand{letter-spacing:1px}
          .modal{padding:13px}
        }
        </style>
        </head>
        <body>
        <div id="music-game">
          <div class="topbar">
            <div class="brand">♫ THE LITTLE MUSIC ROOM</div>
            <div class="stats"><span id="level">EXPLORATION</span> · <span id="score">0 / 4</span> CHALLENGES</div>
          </div>
          <div id="scene-wrap">
            <canvas id="world" width="960" height="600" aria-label="Habitación musical isométrica"></canvas>
            <div id="overlay"><div class="modal" id="modal"></div></div>
          </div>
          <div class="hint" id="hint">Explora la habitación. Acércate a un instrumento y presiona <strong>E</strong> o INTERACTUAR.</div>
          <div class="controls">
            <div class="pad" aria-label="Controles de movimiento">
              <button class="up" data-dir="up">▲</button><button class="left" data-dir="left">◀</button>
              <button class="down" data-dir="down">▼</button><button class="right" data-dir="right">▶</button>
            </div>
            <div class="action-area">
              <button class="action-btn" id="soundBtn">♫ SONIDO ON</button>
              <button class="action-btn" id="interactBtn">INTERACTUAR · E</button>
            </div>
          </div>
        </div>
        <script>
        (() => {
          const canvas=document.getElementById('world'),ctx=canvas.getContext('2d');
          const W=960,H=600, overlay=document.getElementById('overlay'),modal=document.getElementById('modal');
          const hint=document.getElementById('hint'),scoreEl=document.getElementById('score'),levelEl=document.getElementById('level');
          let audioOn=true,audioCtx=null,completed=[false,false,false,false],panel=null,finalUnlocked=false;
          const fox={x:0,y:0,tx:0,ty:0,step:0};
          const owl={x:0,y:0};
          const keys={},touch={};
          const notes=['DO','RE','MI','FA','SOL','LA','SI'];
          const freq=[261.63,293.66,329.63,349.23,392,440,493.88];
          const seqs=[[0,2,4],[4,5,0,6],[0,2,4,5,4,2],[0,2,4,6,5,3,2,0]];
          let messageTimer=0,worldTime=0;
          const objects=[
            {id:'piano',x:250,y:250,label:'Piano',emoji:'🎹'},
            {id:'violin',x:690,y:255,label:'Violín',emoji:'🎻'},
            {id:'score',x:480,y:180,label:'Atril',emoji:'📜'},
            {id:'door',x:480,y:70,label:'Puerta dorada',emoji:'🚪'}
          ];
          fox.x=480;fox.y=480;fox.tx=fox.x;fox.ty=fox.y;owl.x=550;owl.y=245;

          function iso(x,y,z=0){return {x:480+(x-y)*0.78,y:85+(x+y)*0.39-z};}
          function polygon(points,fill,stroke='#00000022',lw=1){
            ctx.beginPath();points.forEach((p,i)=>{const q=iso(p[0],p[1],p[2]||0);i?ctx.lineTo(q.x,q.y):ctx.moveTo(q.x,q.y)});
            ctx.closePath();ctx.fillStyle=fill;ctx.fill();if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=lw;ctx.stroke();}
          }
          function rectIso(x,y,w,h,color,z=0){
            polygon([[x,y,z],[x+w,y,z],[x+w,y+h,z],[x,y+h,z]],color);
          }
          function text(t,x,y,size=16,color='#f4e6c9',align='center'){
            const p=iso(x,y);ctx.font=`${size}px Georgia`;ctx.textAlign=align;ctx.fillStyle='#10181088';ctx.fillText(t,p.x+1,p.y+2);
            ctx.fillStyle=color;ctx.fillText(t,p.x,p.y);
          }
          function drawRoom(){
            const grad=ctx.createLinearGradient(0,0,0,H);grad.addColorStop(0,'#263e32');grad.addColorStop(1,'#111f19');
            ctx.fillStyle=grad;ctx.fillRect(0,0,W,H);
            // Back wall and side walls
            ctx.fillStyle='#344b3d';ctx.beginPath();ctx.moveTo(105,85);ctx.lineTo(480,18);ctx.lineTo(855,85);ctx.lineTo(480,155);ctx.closePath();ctx.fill();
            ctx.fillStyle='#24392e';ctx.beginPath();ctx.moveTo(105,85);ctx.lineTo(480,155);ctx.lineTo(480,525);ctx.lineTo(105,445);ctx.closePath();ctx.fill();
            ctx.fillStyle='#1c3026';ctx.beginPath();ctx.moveTo(855,85);ctx.lineTo(480,155);ctx.lineTo(480,525);ctx.lineTo(855,445);ctx.closePath();ctx.fill();
            // Wall panels, windows and gold trim
            ctx.strokeStyle='#9b8250';ctx.lineWidth=3;ctx.strokeRect(130,104,160,85);ctx.strokeRect(670,104,160,85);
            ctx.fillStyle='#a8b5a0';ctx.fillRect(141,115,138,63);ctx.fillStyle='#6f8d83';ctx.fillRect(147,121,126,51);
            ctx.strokeStyle='#d0b778';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(210,115);ctx.lineTo(210,178);ctx.moveTo(141,147);ctx.lineTo(279,147);ctx.stroke();
            ctx.fillStyle='#6b4b35';ctx.fillRect(705,112,92,64);ctx.fillStyle='#d2b879';ctx.fillRect(715,121,72,3);ctx.fillRect(715,133,72,3);ctx.fillRect(715,145,72,3);
            // Floor diamond and wood strips
            polygon([[0,0],[960,0],[960,600],[0,600]],'#74583d',null);
            for(let y=0;y<8;y++)for(let x=0;x<8;x++){
              const xx=90+x*105,yy=190+y*48;
              polygon([[xx,yy],[xx+100,yy],[xx+100,yy+46],[xx,yy+46]],(x+y)%2?'#896947':'#7d6042','#60482f',1);
            }
            // Rug
            polygon([[280,270],[690,270],[780,390],[370,390]],'#345444','#c4a66b',4);
            polygon([[310,286],[670,286],[735,374],[375,374]],'#263f34','#9c8251',2);
            // Plants
            function plant(x,y){const p=iso(x,y);ctx.fillStyle='#69452e';ctx.fillRect(p.x-10,p.y-1,20,18);ctx.fillStyle='#4d8055';
              for(let i=0;i<5;i++){ctx.beginPath();ctx.ellipse(p.x+(i-2)*7,p.y-15-Math.abs(i-2)*4,7,17,i*.3,0,Math.PI*2);ctx.fill();}}
            plant(90,180);plant(850,180);plant(125,420);plant(835,425);
            // Piano body: shadow, legs, body, keyboard
            const p=iso(250,250);
            ctx.fillStyle='#0008';ctx.beginPath();ctx.ellipse(p.x,p.y+38,92,25,0,0,Math.PI*2);ctx.fill();
            ctx.fillStyle='#3c211c';ctx.fillRect(p.x-70,p.y-25,14,75);ctx.fillRect(p.x+55,p.y-20,14,70);
            ctx.fillStyle='#70402b';ctx.beginPath();ctx.moveTo(p.x-88,p.y-25);ctx.lineTo(p.x+58,p.y-52);ctx.lineTo(p.x+90,p.y-18);ctx.lineTo(p.x-55,p.y+10);ctx.closePath();ctx.fill();
            ctx.fillStyle='#9a6040';ctx.beginPath();ctx.moveTo(p.x-88,p.y-25);ctx.lineTo(p.x+58,p.y-52);ctx.lineTo(p.x+60,p.y-63);ctx.lineTo(p.x-84,p.y-37);ctx.closePath();ctx.fill();
            ctx.fillStyle='#e8d9bd';ctx.fillRect(p.x-55,p.y-16,116,17);
            for(let i=0;i<14;i++){ctx.strokeStyle='#927b5b';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(p.x-55+i*8.3,p.y-16);ctx.lineTo(p.x-55+i*8.3,p.y+1);ctx.stroke();}
            for(let i=0;i<9;i++){if(i!==2&&i!==6){ctx.fillStyle='#282824';ctx.fillRect(p.x-51+i*12.5,p.y-16,7,10);}}
            // Piano music book
            ctx.fillStyle='#e5d5b6';ctx.fillRect(p.x-22,p.y-55,42,26);ctx.strokeStyle='#8c7048';ctx.strokeRect(p.x-22,p.y-55,42,26);
            // Violin on stand
            const v=iso(690,255);
            ctx.fillStyle='#0007';ctx.beginPath();ctx.ellipse(v.x,v.y+42,38,12,0,0,Math.PI*2);ctx.fill();
            ctx.fillStyle='#6e4a30';ctx.fillRect(v.x-3,v.y-6,6,60);ctx.fillStyle='#b17a42';
            ctx.beginPath();ctx.ellipse(v.x,v.y+4,16,25,0,0,Math.PI*2);ctx.fill();
            ctx.beginPath();ctx.ellipse(v.x,v.y-20,9,12,0,0,Math.PI*2);ctx.fill();
            ctx.fillStyle='#4b2b20';ctx.fillRect(v.x-3,v.y-50,6,35);ctx.fillRect(v.x-5,v.y-53,10,5);
            ctx.strokeStyle='#e4c78b';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(v.x-22,v.y-38);ctx.lineTo(v.x+25,v.y+30);ctx.stroke();
            // Music stand
            const s=iso(480,180);ctx.fillStyle='#40372a';ctx.fillRect(s.x-3,s.y+10,6,80);ctx.fillRect(s.x-25,s.y+86,50,5);
            ctx.fillStyle='#dfd0ad';ctx.beginPath();ctx.moveTo(s.x-35,s.y-35);ctx.lineTo(s.x+35,s.y-35);ctx.lineTo(s.x+29,s.y+10);ctx.lineTo(s.x-29,s.y+10);ctx.closePath();ctx.fill();
            ctx.strokeStyle='#9b8154';ctx.strokeRect(s.x-35,s.y-35,70,45);
            for(let i=0;i<4;i++){ctx.strokeStyle='#8d7652';ctx.beginPath();ctx.moveTo(s.x-25,s.y-25+i*9);ctx.lineTo(s.x+24,s.y-25+i*9);ctx.stroke();}
            // Door
            const d=iso(480,70);ctx.fillStyle='#3b261c';ctx.fillRect(d.x-39,d.y-55,78,100);
            ctx.fillStyle=finalUnlocked?'#b18a45':'#705235';ctx.fillRect(d.x-33,d.y-49,66,92);
            ctx.strokeStyle='#e2c77e';ctx.lineWidth=3;ctx.strokeRect(d.x-33,d.y-49,66,92);
            ctx.fillStyle='#f2d58d';ctx.beginPath();ctx.arc(d.x+20,d.y+2,4,0,Math.PI*2);ctx.fill();
            // Wall lamps
            [300,660].forEach(x=>{const q=iso(x,80);ctx.fillStyle='#e4bf72';ctx.beginPath();ctx.arc(q.x,q.y+20,8,0,Math.PI*2);ctx.fill();ctx.fillStyle='#e4bf72';ctx.globalAlpha=.12;ctx.beginPath();ctx.arc(q.x,q.y+20,40,0,Math.PI*2);ctx.fill();ctx.globalAlpha=1;});
          }
          function drawCharacter(x,y,type,frame=0){
            const p=iso(x,y);ctx.save();ctx.translate(p.x,p.y);
            ctx.fillStyle='#0007';ctx.beginPath();ctx.ellipse(0,14,17,7,0,0,Math.PI*2);ctx.fill();
            if(type==='fox'){
              const bob=Math.sin(frame)*2;
              // tail
              ctx.fillStyle='#d17a36';ctx.beginPath();ctx.ellipse(-13,2+bob,10,17,-.7,0,Math.PI*2);ctx.fill();
              ctx.fillStyle='#f5e6cf';ctx.beginPath();ctx.arc(-19,-7+bob,6,0,Math.PI*2);ctx.fill();
              // body and head
              ctx.fillStyle='#c86e32';ctx.beginPath();ctx.ellipse(0,2+bob,13,17,0,0,Math.PI*2);ctx.fill();
              ctx.fillStyle='#e68a43';ctx.beginPath();ctx.arc(0,-17+bob,14,0,Math.PI*2);ctx.fill();
              ctx.beginPath();ctx.moveTo(-11,-26+bob);ctx.lineTo(-13,-43+bob);ctx.lineTo(-2,-31+bob);ctx.fill();
              ctx.beginPath();ctx.moveTo(5,-30+bob);ctx.lineTo(15,-42+bob);ctx.lineTo(14,-23+bob);ctx.fill();
              ctx.fillStyle='#f3e5cc';ctx.beginPath();ctx.ellipse(4,-11+bob,8,6,0,0,Math.PI*2);ctx.fill();
              ctx.fillStyle='#25231f';ctx.beginPath();ctx.arc(-5,-19+bob,2,0,Math.PI*2);ctx.arc(5,-19+bob,2,0,Math.PI*2);ctx.fill();
              ctx.fillStyle='#3b2921';ctx.beginPath();ctx.arc(1,-11+bob,2,0,Math.PI*2);ctx.fill();
            }else{
              const bob=Math.sin(frame*.8)*1.5;
              ctx.fillStyle='#b9a77d';ctx.beginPath();ctx.ellipse(0,0+bob,15,18,0,0,Math.PI*2);ctx.fill();
              ctx.fillStyle='#e8dfc8';ctx.beginPath();ctx.arc(0,-17+bob,16,0,Math.PI*2);ctx.fill();
              ctx.fillStyle='#d6c6a5';ctx.beginPath();ctx.moveTo(-12,-28+bob);ctx.lineTo(-9,-43+bob);ctx.lineTo(-1,-29+bob);ctx.fill();
              ctx.beginPath();ctx.moveTo(4,-29+bob);ctx.lineTo(14,-42+bob);ctx.lineTo(13,-24+bob);ctx.fill();
              ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(-6,-18+bob,6,0,Math.PI*2);ctx.arc(6,-18+bob,6,0,Math.PI*2);ctx.fill();
              ctx.fillStyle='#332d27';ctx.beginPath();ctx.arc(-6,-18+bob,2.5,0,Math.PI*2);ctx.arc(6,-18+bob,2.5,0,Math.PI*2);ctx.fill();
              ctx.fillStyle='#c58c50';ctx.beginPath();ctx.moveTo(-3,-8+bob);ctx.lineTo(3,-8+bob);ctx.lineTo(0,-3+bob);ctx.fill();
              ctx.fillStyle='#eee2ca';ctx.beginPath();ctx.ellipse(0,5+bob,8,9,0,0,Math.PI*2);ctx.fill();
            }
            ctx.restore();
          }
          function draw(){
            worldTime+=.045;
            ctx.clearRect(0,0,W,H);
            ctx.fillStyle='#111f19';ctx.fillRect(0,0,W,H);
            // Smooth follow camera: keeps the fox near the center without abrupt jumps.
            const focus=iso(fox.x,fox.y);
            const camX=480-focus.x, camY=330-focus.y;
            ctx.save();ctx.translate(camX,camY);
            drawRoom();
            // soft ambient particles
            for(let i=0;i<12;i++){const x=(i*83+Math.sin(worldTime+i)*13)%W,y=(i*47+worldTime*9)%H;
              ctx.fillStyle='rgba(238,205,125,.45)';ctx.fillRect(x,y,2,2);}
            drawCharacter(owl.x,owl.y,'owl',worldTime);
            drawCharacter(fox.x,fox.y,'fox',fox.step);
            const near=nearestObject();
            if(near){const q=iso(near.x,near.y);ctx.strokeStyle='#f0d38c';ctx.lineWidth=2;ctx.beginPath();ctx.arc(q.x,q.y+5,35+Math.sin(worldTime*3)*2,0,Math.PI*2);ctx.stroke();}
            ctx.restore();
            requestAnimationFrame(draw);
          }
          function nearestObject(){
            let best=null,dist=1e9;
            objects.forEach(o=>{const d=Math.hypot(o.x-fox.x,o.y-fox.y);if(d<dist){dist=d;best=o;}});
            return dist<105?best:null;
          }
          function updateHint(){
            const o=nearestObject();
            if(o){hint.innerHTML=`Estás cerca de <strong>${o.label}</strong>. Presiona <strong>E</strong> o INTERACTUAR.`;}
            else hint.textContent='Explora la habitación con WASD o las flechas. Busca el piano, el violín y el atril.';
          }
          function move(){
            if(panel)return;
            let dx=0,dy=0;
            if(keys.ArrowUp||keys.w||touch.up)dy=-2.5;
            if(keys.ArrowDown||keys.s||touch.down)dy=2.5;
            if(keys.ArrowLeft||keys.a||touch.left)dx=-2.5;
            if(keys.ArrowRight||keys.d||touch.right)dx=2.5;
            if(dx||dy){
              const nx=Math.max(130,Math.min(830,fox.x+dx)),ny=Math.max(95,Math.min(490,fox.y+dy));
              // simple furniture collision zones
              const blocked=(nx>165&&nx<345&&ny>205&&ny<305)||(nx>625&&nx<755&&ny>210&&ny<305)||(nx>430&&nx<530&&ny>145&&ny<220);
              if(!blocked){fox.x=nx;fox.y=ny;fox.step+=.22;}
            }
            updateHint();
          }
          function sound(note,instrument='piano'){
            if(!audioOn)return;
            try{
              audioCtx=audioCtx||new (window.AudioContext||window.webkitAudioContext)();
              if(audioCtx.state==='suspended')audioCtx.resume();
              const osc=audioCtx.createOscillator(),gain=audioCtx.createGain(),filter=audioCtx.createBiquadFilter();
              osc.type=instrument==='violin'?'sawtooth':'triangle';
              osc.frequency.value=freq[note%7];
              filter.type='lowpass';filter.frequency.value=instrument==='violin'?2400:1500;
              gain.gain.setValueAtTime(.0001,audioCtx.currentTime);
              gain.gain.exponentialRampToValueAtTime(instrument==='violin'?.11:.16,audioCtx.currentTime+.025);
              gain.gain.exponentialRampToValueAtTime(.0001,audioCtx.currentTime+(instrument==='violin'?.55:.42));
              osc.connect(filter);filter.connect(gain);gain.connect(audioCtx.destination);
              osc.start();osc.stop(audioCtx.currentTime+.6);
            }catch(e){}
          }
          function showModal(title,body,buttons=''){
            panel=true;overlay.style.display='flex';modal.innerHTML=`<h2>${title}</h2>${body}${buttons}`;
          }
          function closeModal(){overlay.style.display='none';panel=false;updateHint();}
          function progress(){
            const n=completed.filter(Boolean).length;scoreEl.textContent=`${n} / 4`;
            levelEl.textContent=n===4?'CONCERT READY':`LEVEL ${n+1}`;
            finalUnlocked=n===4;
          }
          function startChallenge(index){
            const names=['FIRST NOTES','THE VIOLIN ECHO','THE LOST SCORE','THE FINAL DUET'];
            const desc=[
              'Escucha la secuencia y repítela en el piano. Las teclas se iluminarán mientras suenan.',
              'Escucha las notas del violín y repite el orden usando los nombres musicales.',
              'Completa la partitura: escucha la melodía y elige las notas que faltan.',
              'Primero toca la parte del piano y después la del violín para completar el dúo.'
            ];
            const seq=seqs[index],inst=index===1?'violin':'piano';
            let currentInstrument=inst,switched=false,chosen=[],pianoChosen=[],violinChosen=[];
            const intro=`<p>${desc[index]}</p><div class="progress">${[0,1,2,3].map(i=>`<span class="dot ${completed[i]?'done':''}"></span>`).join('')}</div>`;
            showModal(names[index],intro+`<p class="small">Puedes volver a escuchar la secuencia antes de responder.</p>
              <button id="listen">▶ ESCUCHAR</button>${index===3?'<button id="switchInstrument">CAMBIAR A VIOLÍN</button>':''}<div id="playarea"></div><div class="sequence" id="chosen">—</div>
              <div class="note-row">${notes.map((n,i)=>`<button class="note" data-note="${i}">${n}</button>`).join('')}</div>
              <button id="check">COMPROBAR</button><button id="cancel">VOLVER</button>`);
            const playarea=modal.querySelector('#playarea'),chosenEl=modal.querySelector('#chosen');
            function showChosen(){
              const all=index===3?[...pianoChosen,...violinChosen]:chosen;
              chosenEl.textContent=all.length?all.map(x=>notes[x]).join(' · '):'—';
            }
            function listen(){
              // Escuchar de nuevo no debe borrar las notas que ya ingresó el jugador.
              if(index===3){
                seq.forEach((n,i)=>setTimeout(()=>{
                  const instrument=i<4?'piano':'violin';sound(n,instrument);
                  const b=modal.querySelector(`[data-note="${n}"]`);
                  if(b){b.classList.add('active');setTimeout(()=>b.classList.remove('active'),260);}
                },i*620));
              }else{
                seq.forEach((n,i)=>setTimeout(()=>{sound(n,inst);const b=modal.querySelector(`[data-note="${n}"]`);if(b){b.classList.add('active');setTimeout(()=>b.classList.remove('active'),260);}},i*620));
              }
            }
            modal.querySelector('#listen').onclick=listen;
            const switchBtn=modal.querySelector('#switchInstrument');
            if(switchBtn)switchBtn.onclick=()=>{
              const pianoCorrect=pianoChosen.length===4&&pianoChosen.every((n,i)=>n===seq[i]);
              if(!pianoCorrect){chosenEl.textContent='Revisa las cuatro notas del piano e inténtalo de nuevo.';return;}
              currentInstrument='violin';switched=true;chosenEl.textContent='Parte del piano correcta. Ahora toca las cuatro notas del violín.';
              switchBtn.textContent='VIOLÍN SELECCIONADO';switchBtn.disabled=true;
            };
            modal.querySelectorAll('[data-note]').forEach(b=>b.onclick=()=>{
              const n=Number(b.dataset.note);
              if(index===3){
                if(!switched){if(pianoChosen.length>=4)return;pianoChosen.push(n);sound(n,'piano');}
                else{if(violinChosen.length>=4)return;violinChosen.push(n);sound(n,'violin');}
              }else{if(chosen.length>=seq.length)return;chosen.push(n);sound(n,currentInstrument);}
              showChosen();
            });
            modal.querySelector('#check').onclick=()=>{
              const correct=index===3
                ? switched&&pianoChosen.length===4&&violinChosen.length===4&&pianoChosen.every((n,i)=>n===seq[i])&&violinChosen.every((n,i)=>n===seq[i+4])
                : chosen.length===seq.length&&chosen.every((n,i)=>n===seq[i]);
              if(correct){
                completed[index]=true;progress();
                showModal('¡RETO COMPLETADO!','<p>Una nueva parte de la partitura se ha iluminado. El búho está muy orgulloso.</p><div style="font-size:36px">✨ 🎼 ✨</div>',
                  '<button id="continue">CONTINUAR</button>');
                modal.querySelector('#continue').onclick=()=>{closeModal();if(completed.every(Boolean))concertIntro();};
              }else{
                if(index===3){
                  if(!pianoChosen.every((n,i)=>n===seq[i])||pianoChosen.length!==4){pianoChosen=[];violinChosen=[];switched=false;currentInstrument='piano';if(switchBtn){switchBtn.disabled=false;switchBtn.textContent='CAMBIAR A VIOLÍN';}}
                  else{violinChosen=[];}
                }else{chosen=[];}
                showChosen();chosenEl.textContent+=' · Inténtalo otra vez. Puedes escuchar la melodía.';
              }
            };
            modal.querySelector('#cancel').onclick=closeModal;
          }
          function concertIntro(){
            showModal('THE SECRET SCORE','<p>¡Has reunido las cuatro partes! La puerta dorada está abierta. Ha llegado el momento de tocar juntos.</p><div style="font-size:38px">🦊 🎹 🦉 🎻</div>',
              '<button id="goConcert">ENTRAR AL CONCIERTO</button>');
            modal.querySelector('#goConcert').onclick=concert;
          }
          function concert(){
            showModal('THE LITTLE CONCERT','<p>La habitación se transforma en una pequeña sala de conciertos. Esta melodía es el resultado de todos tus retos.</p><div style="font-size:38px">♫ ✨ ♫</div><p class="small">Composición original · Piano + violín</p><button id="playSong">▶ REPRODUCIR COMPOSICIÓN</button><button id="box">ABRIR CAJA MUSICAL</button>');
            modal.querySelector('#playSong').onclick=()=>{
              const melody=[0,2,4,6,5,3,2,0];
              melody.forEach((n,i)=>{setTimeout(()=>sound(n,'piano'),i*420);setTimeout(()=>sound((n+2)%7,'violin'),i*420+180);});
            };
            modal.querySelector('#box').onclick=musicBox;
          }
          function musicBox(){
            showModal('A LITTLE MUSIC BOX','<div style="font-size:54px">🎁</div><p>Hay melodías que se quedan con nosotros porque nos recuerdan momentos especiales.</p><p style="color:#f0d59b;font-size:17px">Esta pequeña composición es un regalo para ti.</p><p class="small">Puedes reemplazar este texto por tu dedicatoria personal.</p><button id="replay">VOLVER A ESCUCHAR</button><button id="finish">TERMINAR</button>');
            modal.querySelector('#replay').onclick=concert;
            modal.querySelector('#finish').onclick=closeModal;
          }
          function interact(){
            if(panel)return;
            const o=nearestObject();
            if(!o){hint.textContent='Acércate un poco más a un instrumento u objeto.';return;}
            if(o.id==='piano')startChallenge(0);
            if(o.id==='violin')startChallenge(1);
            if(o.id==='score')startChallenge(2);
            if(o.id==='door'){
              if(completed.every(Boolean))concertIntro();
              else if(completed[0]&&completed[1]&&completed[2])startChallenge(3);
              else {
                showModal('THE GOLDEN DOOR','<p>La puerta todavía está cerrada. Completa primero los tres retos de los instrumentos y la partitura.</p><p>Partitura reunida: '+completed.filter(Boolean).length+' / 4</p><button id="ok">VOLVER</button>');
                const b=modal.querySelector('#ok');if(b)b.onclick=closeModal;
              }
            }
          }
          window.addEventListener('keydown',e=>{
            const k=e.key;
            if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight',' '].includes(k))e.preventDefault();
            keys[k]=true;if(k==='e'||k==='E')interact();if(k==='Escape'&&panel)closeModal();
          });
          window.addEventListener('keyup',e=>keys[e.key]=false);
          document.querySelectorAll('[data-dir]').forEach(b=>{
            const d=b.dataset.dir;
            b.addEventListener('pointerdown',e=>{e.preventDefault();touch[d]=true;});
            ['pointerup','pointerleave','pointercancel'].forEach(ev=>b.addEventListener(ev,()=>touch[d]=false));
          });
          document.getElementById('interactBtn').onclick=interact;
          document.getElementById('soundBtn').onclick=()=>{
            audioOn=!audioOn;document.getElementById('soundBtn').textContent=audioOn?'♫ SONIDO ON':'♫ SONIDO OFF';
          };
          progress();
          function loop(){move();requestAnimationFrame(loop);}
          loop();draw();
        })();
        </script>
        </body>
        </html>
        """

        st.components.v1.html(html_dia22, height=760, scrolling=False)


    #--------
    
    # =========================
    # DÍA 23 - LO QUE QUIERO QUE RECUERDES
    # =========================
    elif dia == 23:
        import streamlit.components.v1 as components

        st.markdown("""
        <style>
        .day23-title {
            text-align:center;
            color:#d8b47a;
            letter-spacing:5px;
            font-size:25px;
        }
        </style>
        <div class="day23-title">✦ LO QUE QUIERO QUE RECUERDES ✦</div>
        """, unsafe_allow_html=True)

        # La fotografía debe estar en la carpeta del proyecto.
        # Si utilizas otra ruta, modifica esta variable.
        import os
        import base64

        foto_path = next(
            (base / nombre for nombre in (
                "foto_23.jpg", "foto_23.jpeg", "foto_23.png", "foto_23.webp"
            ) if (base / nombre).exists()),
            None
        )

        foto_base64 = ""
        foto_mime = "image/jpeg"
        if foto_path is not None:
            foto_mime = {
                ".jpg": "image/jpeg",
                ".jpeg": "image/jpeg",
                ".png": "image/png",
                ".webp": "image/webp"
            }.get(foto_path.suffix.lower(), "image/jpeg")
            with open(foto_path, "rb") as f:
                foto_base64 = base64.b64encode(f.read()).decode("utf-8")

        html_dia23 = r'''
        <div id="experience">
          <style>
            * { box-sizing:border-box; }
            #experience {
              background:linear-gradient(145deg,#100b12,#24121b,#100b12);
              color:#f5e9dc;
              min-height:740px;
              padding:30px 15px;
              text-align:center;
              font-family:Georgia,serif;
              border-radius:18px;
              overflow:hidden;
            }
            .eyebrow {
              color:#c69a6c;
              letter-spacing:4px;
              font:10px Arial;
            }
            h1 {
              color:#e9c99d;
              font-weight:normal;
              letter-spacing:3px;
              font-size:27px;
              line-height:1.5;
            }
            .sub {
              color:#c9b8b1;
              font-style:italic;
              line-height:1.8;
              font-size:15px;
            }
            .gold { color:#d8b47a; }
            .btn {
              background:#8b3949;
              color:#fff3e8;
              border:1px solid #c28c78;
              padding:13px 25px;
              border-radius:3px;
              letter-spacing:2px;
              cursor:pointer;
              margin:12px;
              font:11px Arial;
              transition:.3s;
            }
            .btn:hover {
              background:#b65c69;
              transform:translateY(-3px);
            }
            .scene {
              animation:appear 1s ease;
              padding:25px 5px;
            }
            @keyframes appear {
              from {opacity:0;transform:translateY(15px);}
              to {opacity:1;transform:translateY(0);}
            }
            .box-memory {
              font-size:90px;
              margin:35px auto 15px;
              cursor:pointer;
              transition:.5s;
              filter:drop-shadow(0 0 20px #a65c6a);
            }
            .box-memory:hover {transform:scale(1.1) rotate(-5deg);}
            .photo-frame {
              background:#e6d5bc;
              padding:12px 12px 35px;
              max-width:310px;
              margin:25px auto;
              transform:rotate(-2deg);
              box-shadow:0 15px 45px #0009;
              animation:appear 1.5s;
            }
            .photo-frame img {
              width:100%;
              display:block;
              max-height:350px;
              object-fit:cover;
            }
            .photo-caption {
              color:#614c42;
              font-size:13px;
              margin-top:12px;
              font-style:italic;
            }
            .letter {
              max-width:550px;
              margin:25px auto;
              background:#eee0c9;
              color:#49352e;
              padding:28px 23px;
              text-align:left;
              line-height:1.9;
              box-shadow:0 10px 40px #0008;
              animation:appear 1.5s;
              white-space:pre-wrap;
              font-size:15px;
            }
            .divider {
              width:65px;
              height:1px;
              background:#b58b65;
              margin:25px auto;
            }
            .note {
              border:1px solid #76505a;
              padding:18px;
              margin:15px auto;
              max-width:370px;
              color:#e8cdbb;
              background:#ffffff08;
              font-style:italic;
            }
            .hidden {display:none;}
            .stars {
              color:#d8b47a;
              letter-spacing:10px;
              font-size:20px;
            }
          </style>

          <div id="content">
            <div class="scene">
              <div class="eyebrow">23 DE DICIEMBRE · ALGO ESPECIAL PARA TI</div>
              <div style="font-size:48px;margin:35px">✦</div>
              <h1>LO QUE<br>QUIERO QUE RECUERDES</h1>
              <div class="divider"></div>
              <p class="sub">
                Hay momentos que no queremos dejar atrás.<br>
                Palabras que a veces no encontramos cómo decir.<br>
                Y recuerdos que merecen quedarse un poquito más.
              </p>
              <br>
              <button class="btn" onclick="start()">COMENCEMOS</button>
            </div>
          </div>

          <script>
            let step = 0;

            // La fotografía se inserta desde Python.
            const photo = "data:PHOTO_MIME;base64,PHOTO_DATA";

            function start() {
              document.getElementById('content').innerHTML = `
                <div class="scene">
                  <div class="eyebrow">UN PEQUEÑO RINCÓN DE RECUERDOS</div>
                  <h1>UNA CAJITA LLENA DE RECUERDOS</h1>
                  <p class="sub">
                    No todo lo importante se puede guardar en una caja...<br>
                    pero podemos intentarlo.
                  </p>
                  <div class="box-memory" onclick="openBox()">🎁</div>
                  <p class="gold">Hay algo aquí dentro para ti.</p>
                  <button class="btn" onclick="openBox()">ABRIR LA CAJITA</button>
                </div>`;
            }

            function openBox() {
              document.getElementById('content').innerHTML = `
                <div class="scene">
                  <div class="eyebrow">RECUERDO N.º 1</div>
                  <h1>UN MOMENTO QUE SE QUEDA</h1>
                  <p class="sub">Hay fotografías que dicen más que mil palabras.</p>
                  <div class="photo-frame">
                    ${photo ? `<img src="${photo}">` : `<div style="padding:80px 10px;color:#614c42">TU FOTOGRAFÍA</div>`}
                    <div class="photo-caption">Un momento para guardar en el corazón ✦</div>
                  </div>
                  <button class="btn" onclick="memoryTwo()">GUARDAR ESTE RECUERDO</button>
                </div>`;
            }

            function memoryTwo() {
              document.getElementById('content').innerHTML = `
                <div class="scene">
                  <div class="eyebrow">RECUERDO N.º 2</div>
                  <div style="font-size:55px;margin:25px">✉️</div>
                  <h1>PALABRAS QUE IMPORTAN</h1>
                  <p class="sub">
                    A veces, las cosas más pequeñas se convierten<br>
                    en las que más recordamos.
                  </p>
                  <div class="note">
                    «Espero que nunca olvides cuánto<br>
                    pueden significar los pequeños momentos».
                  </div>
                  <button class="btn" onclick="memoryThree()">SIGUIENTE RECUERDO</button>
                </div>`;
            }

            function memoryThree() {
              document.getElementById('content').innerHTML = `
                <div class="scene">
                  <div class="eyebrow">RECUERDO N.º 3</div>
                  <div style="font-size:55px;margin:25px">✧</div>
                  <h1>Y SI ALGÚN DÍA LO OLVIDAS...</h1>
                  <p class="sub">
                    Si algún día los detalles se vuelven borrosos,<br>
                    si pasa el tiempo y todo cambia,<br>
                    hay algo que quiero que sepas.
                  </p>
                  <div class="divider"></div>
                  <p class="gold">Cada momento contigo es valioso y especial. Lo mejor que me pudo pasar, fuiste tú.</p>
                  <button class="btn" onclick="openLetter()">LEER TU CARTA</button>
                </div>`;
            }

            function openLetter() {
              document.getElementById('content').innerHTML = `
                <div class="scene">
                  <div class="eyebrow">UNA CARTA SOLO PARA TI</div>
                  <div style="font-size:55px;margin:20px">💌</div>
                  <h1>ANTES DE QUE LA VEAS...</h1>
                  <p class="sub">
                    Esto es solo el inicio de la gran aventura que nos espera en el futuro, una aventura que </b>
                    agradezco que sea contigo. Ya que, cada aventura contigo es el mejor regaldo que puedo tener.
                  </p>
                  <button class="btn" onclick="revealLetter()">ABRIR LA CARTA</button>
                </div>`;
            }

            function revealLetter() {
              document.getElementById('content').innerHTML = `
                <div class="scene">
                  <div class="eyebrow">UNAS PALABRAS DE MI PARTE</div>
                  <h1>PARA TI ♡</h1>
                  <div class="letter" id="letter">
                    
Este recorrido contigo ha sido tan especial. Soy muy afortunada por tenerte en mi vida. Sé que no todo ha sido pura felicidad, pero incluso en los momentos más difíciles, te elijo a ti y te amo con toda mi alma.

Tú eres esa persona que me complementa perfectamente, eres mi felicidad y la motivación que necesito en mi vida.

Prometo nunca dejar de elegirte y amarte con todo mi corazón. Recuerda siempre que eres increíble y maravilloso, la mejor persona que pude conocer y la persona de la que me enamoré y de la que me enamoro profundamente todos los días.

Te amo muchísimo.
                  </div>
                  <div class="divider"></div>
                  <button class="btn" onclick="ending()">FINALIZAR ✦</button>
                </div>`;
            }

            function ending() {
              document.getElementById('content').innerHTML = `
                <div class="scene">
                  <div class="stars">✦ ✧ ✦</div>
                  <h1>Y ESTO ES ALGO<br>QUE MERECE QUEDARSE.</h1>
                  <div class="divider"></div>
                  <p class="sub">
                    Gracias por formar parte de esta historia.<br>
                    Hay recuerdos que merecen quedarse.
                  </p>
                  <div style="font-size:40px;margin:30px">♡</div>
                  <div class="eyebrow">23 DE DICIEMBRE · FIN</div>
                </div>`;
            }
          </script>
        </div>
        '''

        html_dia23 = html_dia23.replace("PHOTO_DATA", foto_base64)
        html_dia23 = html_dia23.replace("PHOTO_MIME", foto_mime)

        components.html(html_dia23, height=900, scrolling=True)





    # =========================
    # DÍA 24 - EL COMIENZO DE NUESTRA HISTORIA
    # =========================
    elif dia == 24:
        import json
        import mimetypes
        import streamlit.components.v1 as components

        def _dia24_data_uri(nombre_base):
            candidatos = sorted(p for p in base.glob(nombre_base + ".*") if p.is_file())
            if not candidatos:
                return ""
            archivo = candidatos[0]
            mime = mimetypes.guess_type(archivo.name)[0] or "application/octet-stream"
            with open(archivo, "rb") as f:
                return "data:" + mime + ";base64," + base64.b64encode(f.read()).decode("ascii")

        def _dia24_make_cutout(nombre_individual, lado):
            """Devuelve solo el animal, recortado y con fondo transparente."""
            archivos_individuales = sorted(p for p in base.glob(nombre_individual + ".*") if p.is_file())
            archivos_compuestos = sorted(p for p in base.glob("personajes_dia24.*") if p.is_file())
            archivo = archivos_individuales[0] if archivos_individuales else (archivos_compuestos[0] if archivos_compuestos else None)
            if archivo is None:
                return ""
            try:
                from PIL import Image, ImageDraw
                from io import BytesIO
                import statistics

                imagen = Image.open(archivo).convert("RGBA")
                if not archivos_individuales:
                    ancho, alto = imagen.size
                    # La imagen conjunta contiene al búho a la izquierda y al zorro a la derecha.
                    corte = ancho // 2
                    imagen = imagen.crop((0, 0, corte, alto) if lado == "izquierda" else (corte, 0, ancho, alto))

                # Elimina el fondo conectado a los bordes (blanco, gris o de color uniforme),
                # sin borrar zonas interiores del dibujo que no tocan el exterior.
                ancho, alto = imagen.size
                pix = imagen.load()
                paso_x = max(1, ancho // 70)
                paso_y = max(1, alto // 70)
                muestras = []
                puntos_borde = []
                for x in range(0, ancho, paso_x):
                    puntos_borde.extend(((x, 0), (x, alto - 1)))
                for y in range(0, alto, paso_y):
                    puntos_borde.extend(((0, y), (ancho - 1, y)))
                for x, y in puntos_borde:
                    r, g, b, a = pix[x, y]
                    if a > 8:
                        muestras.append((r, g, b))
                if muestras:
                    fondo = tuple(int(statistics.median(c[i] for c in muestras)) for i in range(3))
                    for x, y in puntos_borde:
                        r, g, b, a = pix[x, y]
                        if a <= 8:
                            continue
                        distancia = ((r-fondo[0])**2 + (g-fondo[1])**2 + (b-fondo[2])**2) ** 0.5
                        if distancia < 92:
                            ImageDraw.floodfill(imagen, (x, y), (r, g, b, 0), thresh=48)

                caja = imagen.getchannel("A").getbbox()
                if caja:
                    l, t, r, b = caja
                    margen = max(8, int(min(ancho, alto) * 0.035))
                    caja = (max(0, l-margen), max(0, t-margen), min(ancho, r+margen), min(alto, b+margen))
                    imagen = imagen.crop(caja)

                salida = BytesIO()
                imagen.save(salida, format="PNG", optimize=True)
                return "data:image/png;base64," + base64.b64encode(salida.getvalue()).decode("ascii")
            except Exception:
                # Si no es posible procesar la imagen, se evita mostrar el rectángulo completo.
                return ""

        recuerdos_dia24 = [_dia24_data_uri(f"f_{i}") for i in range(1, 6)]
        buho_dia24 = _dia24_make_cutout("buho_dia24", "izquierda")
        zorro_dia24 = _dia24_make_cutout("zorro_dia24", "derecha")
        deseo_inicial_dia24 = "Mi deseo para este año es que sigamos siendo un gran equipo. Que nos amemos en todo momento y que disrutes cada pequeño y gran momento juntos. Que mantengamos el respeto y confianza en el otro y que nos apoyemos en todo momento. Deseo que pasemos mas tiempo juntos y mantengamos nuestros sábados, con todos los juegos, risas, series y rituales WUA JA JA. Deseo algo solo para ti, que puedas encontrar el equilibrio en tu vida y disfrutes el proceso de todo, por más duro que sea. No cambies tu personalidad ni metas, todo lo que te gusta y te propones es valioso, y te hace ser esa gran persona que eres. Deseo que todo te salga bien, y que estes orgulloso de todo tu progreso, ya que yo ya lo estoy, orgullosa de ti. Te amo"
        datos_dia24 = json.dumps({"recuerdos": recuerdos_dia24, "buho": buho_dia24, "zorro": zorro_dia24, "deseo": deseo_inicial_dia24}, ensure_ascii=False).replace("</", "<\\/")


        html_dia24 = r'''<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Día 24 · Desde aquel 7 de septiembre</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Montserrat:wght@300;400;500&display=swap');
*{box-sizing:border-box}
html,body{margin:0;min-height:100%;background:#101714;color:#f8efdf;font-family:Montserrat,serif}
#world{--gold:#e6c58b;position:relative;isolation:isolate;max-width:1050px;margin:auto;min-height:780px;overflow:hidden;border:1px solid #a98b5c;background:radial-gradient(ellipse at 50% 5%,#45564b 0%,#27382f 43%,#101a18 100%);box-shadow:0 24px 70px #0009;transition:background 1.8s,box-shadow 1.8s,border-color 1.8s}
#world:before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(ellipse at 12% 20%,#d4c38a13,transparent 32%),radial-gradient(ellipse at 88% 42%,#b7c5a012,transparent 28%),linear-gradient(180deg,#07130c25,transparent 45%,#03090670)}
#world.world-lit{border-color:#ffe9b6;background:radial-gradient(ellipse at 50% 15%,#f0d9a6 0%,#9e9d76 28%,#536c54 62%,#203b31 100%);box-shadow:0 0 0 1px #f9e8bf,0 0 50px #ffeab36b,0 24px 90px #000b}
.scene{display:none;min-height:780px;padding:34px 22px 42px;position:relative;animation:appear .85s ease;isolation:isolate}
.scene.active{display:block}
@keyframes appear{from{opacity:0;transform:scale(1.012)}to{opacity:1;transform:none}}
.kicker{font-size:10px;letter-spacing:4px;text-align:center;color:#e5c58d;text-transform:uppercase;text-shadow:0 2px 12px #0008}
.heading{font:500 clamp(32px,5vw,54px) 'Cormorant Garamond',serif;text-align:center;color:#f5dfb9;margin:13px 0;text-shadow:0 3px 18px #0009}
.sub{font:italic 19px/1.65 'Cormorant Garamond',serif;text-align:center;color:#e8ddca;max-width:700px;margin:12px auto 22px;text-shadow:0 2px 12px #0007}
.btn{border:1px solid #d7b77f;background:linear-gradient(135deg,#824552,#512a34);color:#fff4e4;padding:13px 23px;letter-spacing:1.3px;font-size:11px;cursor:pointer;border-radius:999px;margin:6px;box-shadow:0 8px 22px #0004;transition:transform .3s,box-shadow .3s,filter .3s}
.btn:hover{transform:translateY(-3px);box-shadow:0 12px 28px #0008;filter:brightness(1.12)}
.btn.secondary{background:linear-gradient(135deg,#294b3c,#1c3028);border-color:#bba174}
.center{text-align:center}.tiny{font-size:11px;line-height:1.7;color:#d1c4ae;text-align:center}
/* INICIO: BOSQUE Y ÁRBOL ILUSTRADO */
#hunt{height:510px;max-width:900px;margin:25px auto 20px;border:1px solid #b89a69;border-radius:18px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 50% 32%,#566d55 0%,#273e33 43%,#101d19 100%);box-shadow:inset 0 0 100px #0009,0 24px 65px #0009;cursor:crosshair;transition:background 1.7s,box-shadow 1.7s}
#hunt:before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 75%,#b2bb8c22,transparent 45%),linear-gradient(180deg,#08130f20 0%,#13251d10 55%,#0208059c 100%);z-index:1;pointer-events:none}
.forest{position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse at 20% 30%,#93a17a25,transparent 18%),radial-gradient(ellipse at 78% 22%,#a7b68a1c,transparent 20%),linear-gradient(90deg,#07120e 0%,transparent 17%,transparent 82%,#07120e 100%);transition:filter 1.5s}
.forest:before,.forest:after{content:"";position:absolute;inset:0;background-repeat:no-repeat;background-size:100% 100%;opacity:.55}
.forest:before{background:linear-gradient(180deg,transparent 57%,#0d1b14 100%),radial-gradient(ellipse at 10% 65%,#09150f 0 13%,transparent 14%),radial-gradient(ellipse at 90% 66%,#09150f 0 15%,transparent 16%),linear-gradient(76deg,transparent 0 10%,#0a1711 10.5% 12%,transparent 12.5% 100%),linear-gradient(286deg,transparent 0 10%,#0a1711 10.5% 12%,transparent 12.5% 100%)}
.forest:after{background:radial-gradient(circle at 18% 45%,#f4d995 0 2px,transparent 3px),radial-gradient(circle at 28% 66%,#f4d995 0 1.5px,transparent 3px),radial-gradient(circle at 77% 37%,#f4d995 0 2px,transparent 3px),radial-gradient(circle at 88% 57%,#f4d995 0 1.5px,transparent 3px);filter:blur(1px);animation:forestGlow 4s ease-in-out infinite alternate}
@keyframes forestGlow{from{opacity:.2}to{opacity:.8}}
.tree-wrap{position:absolute;z-index:2;left:50%;bottom:-14px;transform:translateX(-50%);width:min(86%,530px);height:97%;filter:drop-shadow(0 22px 22px #0209069c);transition:filter 1.6s,transform 1.6s}
.tree-illustration{display:block;width:100%;height:100%;overflow:visible}
.tree-lights{filter:drop-shadow(0 0 6px #ffe5a2);animation:lightsPulse 2s ease-in-out infinite alternate}
@keyframes lightsPulse{from{opacity:.68}to{opacity:1;filter:drop-shadow(0 0 12px #fff0b7)}}
.gift-box{position:absolute;z-index:3;width:70px;height:53px;bottom:8%;border-radius:4px;background:linear-gradient(135deg,#9d3444,#5e1f31 70%);box-shadow:0 12px 20px #0009;border:1px solid #d6b274}
.gift-box:before{content:"";position:absolute;left:43%;top:0;width:14%;height:100%;background:linear-gradient(90deg,#e5c27f,#fff0bf,#b9894e)}
.gift-box:after{content:"";position:absolute;width:24px;height:13px;border:3px solid #e8cb91;border-radius:50% 50% 0 50%;left:23px;top:-14px;transform:rotate(-18deg)}
.gift-box i{position:absolute;left:-5px;right:-5px;top:-8px;height:13px;border:1px solid #e8c987;border-radius:3px;background:linear-gradient(#c65c61,#8a2838)}
.gift-box.g1{left:14%;transform:rotate(-7deg)}.gift-box.g2{right:14%;background:linear-gradient(135deg,#456e62,#1b4038);transform:rotate(6deg)}
#hiddenStar{position:absolute;z-index:8;left:50%;top:5%;transform:translateX(-50%);width:64px;height:64px;border:0;background:transparent;color:#fff2b8;font-size:48px;line-height:1;cursor:pointer;opacity:.52;text-shadow:0 0 12px #fff4c8,0 0 28px #ffd875;transition:opacity .5s,transform .5s,filter .5s;animation:starHint 2s ease-in-out infinite alternate}
#hiddenStar:hover{opacity:1;transform:translateX(-50%) scale(1.15)}
@keyframes starHint{to{filter:drop-shadow(0 0 18px #fff4c8);opacity:.95}}
#flash{position:absolute;inset:0;z-index:7;pointer-events:none;background:radial-gradient(circle 125px at var(--x,50%) var(--y,50%),transparent 0,rgba(0,0,0,.18) 48%,rgba(0,0,0,.94) 100%);transition:opacity 1.4s}
#hunt.lit{background:radial-gradient(ellipse at 50% 18%,#fff9d9 0%,#f0d8a0 20%,#a4aa81 53%,#405a49 100%);box-shadow:inset 0 0 125px #fff2c9,0 0 55px #ffe7a2b5,0 24px 65px #0007}
#hunt.lit .forest{filter:brightness(2.2) saturate(1.35)}
#hunt.lit .tree-wrap{filter:brightness(1.35) drop-shadow(0 0 38px #ffebad);transform:translateX(-50%) scale(1.035)}
#hunt.lit .gift-box{filter:brightness(1.55) drop-shadow(0 0 18px #ffe7ad)}
#hunt.lit #flash{opacity:0}
#hunt.lit #hiddenStar{opacity:1;animation:starBloom 1s ease-in-out infinite alternate}
@keyframes starBloom{to{filter:drop-shadow(0 0 34px #fff7d8);transform:translateX(-50%) scale(1.28)}}
#world.world-lit .heading,#world.world-lit .sub,#world.world-lit .kicker{filter:brightness(1.25);text-shadow:0 2px 20px #1e2114}
#world.world-lit .btn{box-shadow:0 0 18px #f5dca0aa,0 8px 22px #0004}
.scene.star-lit:after{content:"";position:absolute;inset:0;z-index:6;pointer-events:none;background:radial-gradient(circle at 50% 40%,#fff8d8a6 0,transparent 58%);animation:fullSceneGlow 2.4s ease-out forwards}
@keyframes fullSceneGlow{0%{opacity:0}22%{opacity:1}100%{opacity:.28}}
#scene-welcome{display:none;position:relative;z-index:9;max-width:650px;margin:12px auto 0;padding:17px 20px 18px;border:1px solid #f4dba7;border-radius:18px;background:linear-gradient(135deg,#243b30eF,#182a23ee);box-shadow:0 0 35px #ffe9b45e,0 15px 40px #0006;animation:welcomeReveal .9s ease both}
#scene-welcome .heading{font-size:36px;margin:0 0 6px}#scene-welcome .sub{margin:0 auto 12px;font-size:18px}
@keyframes welcomeReveal{from{opacity:0;transform:translateY(20px) scale(.97)}to{opacity:1;transform:none}}
/* ÁRBOL DE RECUERDOS: ESFERAS INTEGRADAS EN LAS RAMAS */
.tree-gallery{position:relative;width:min(100%,520px);height:530px;margin:8px auto 6px;filter:drop-shadow(0 22px 30px #0008)}
.tree-gallery .tree-illustration{position:absolute;inset:0;width:100%;height:100%}
.tree-gallery:after{content:"";position:absolute;left:15%;right:15%;bottom:2%;height:20px;border-radius:50%;background:#02080566;filter:blur(12px);z-index:-1}
.orbs{position:absolute;inset:0;pointer-events:none;z-index:4}
.orb{position:absolute;pointer-events:auto;width:59px;height:59px;display:grid;place-items:center;border-radius:50%;border:1px solid #fff0c4;background:radial-gradient(circle at 29% 22%,#fffbe4 0%,#f2d9a0 9%,#b84b50 42%,#681d32 82%,#321722 100%);color:#fff6d6;font:600 22px 'Cormorant Garamond',serif;text-shadow:0 1px 8px #fff8;cursor:pointer;box-shadow:inset -5px -7px 13px #280f2459,inset 4px 4px 10px #fff4,0 0 16px #f2d48c99;transition:transform .35s,box-shadow .35s,filter .35s}
.orb:before{content:"";position:absolute;top:9px;left:13px;width:15px;height:7px;border-radius:50%;background:#fff9;filter:blur(1px);transform:rotate(-34deg)}
.orb:after{content:"✧";position:absolute;right:-7px;top:-10px;font-size:18px;color:#fff2bf;opacity:.65;animation:orbSparkle 2.2s ease-in-out infinite}
@keyframes orbSparkle{50%{opacity:1;transform:scale(1.35) rotate(20deg)}}
.orb:hover,.orb:focus-visible{transform:translateY(-8px) scale(1.14);filter:brightness(1.28);box-shadow:inset -5px -7px 13px #280f2459,inset 4px 4px 10px #fff8,0 0 30px #ffe6a8}
.orb:active{transform:scale(.9)}
.orb:nth-child(1){left:calc(50% - 29px);top:15%;background:radial-gradient(circle at 28% 23%,#fffbe4 0%,#f2d9a0 9%,#bb5458 42%,#681d32 82%,#321722 100%)}
.orb:nth-child(2){left:30%;top:31%;background:radial-gradient(circle at 28% 23%,#fffbe4 0%,#d4eddf 9%,#438d78 42%,#1a5145 82%,#123229 100%)}
.orb:nth-child(3){right:29%;top:42%;background:radial-gradient(circle at 28% 23%,#fffbe4 0%,#ffe7ae 9%,#c28b3c 42%,#7d4e20 82%,#3e2817 100%)}
.orb:nth-child(4){left:38%;top:55%;background:radial-gradient(circle at 28% 23%,#fffbe4 0%,#e1e4ff 9%,#7278b5 42%,#3b417b 82%,#222646 100%)}
.orb:nth-child(5){right:36%;top:66%;background:radial-gradient(circle at 28% 23%,#fffbe4 0%,#ffe8f2 9%,#cb83a7 42%,#87435f 82%,#3c1d32 100%)}
#memoryModal{display:none;position:fixed;inset:0;background:radial-gradient(ellipse at 50% 30%,#1c2e25ed,#030705f5);z-index:99;align-items:center;justify-content:center;padding:18px;backdrop-filter:blur(10px)}
#memoryModal.show{display:flex;animation:modalFade .35s ease}
@keyframes modalFade{from{opacity:0}to{opacity:1}}
.memory-card{position:relative;max-width:690px;width:100%;max-height:90vh;overflow:auto;background:linear-gradient(145deg,#f7eddc,#e6d4b9);color:#44372c;padding:22px 20px 18px;border:1px solid #e9c98c;border-radius:16px;box-shadow:0 28px 90px #000b;text-align:center}
.memory-card:before{content:"";position:absolute;inset:8px;border:1px solid #b99b71;border-radius:10px;pointer-events:none}
#memoryTitle{font:600 32px 'Cormorant Garamond',serif;color:#684436;margin:3px 0 13px;position:relative;z-index:1}
#memoryImage{position:relative;z-index:1;background:#fdf8ef;border:9px solid #fffaf0;box-shadow:0 8px 24px #58432b35;padding:8px;margin:0 auto 16px;max-width:610px}
.memory-card img{display:block;max-width:100%;max-height:59vh;width:auto;height:auto;object-fit:contain;margin:auto}
.missing{padding:50px 15px;text-align:center;color:#655342;background:#e8dcc8}
/* ESCENAS ANIMADAS: PERSONAJES SEPARADOS + TELÓN */
.stage{height:455px;max-width:900px;margin:25px auto 20px;position:relative;overflow:hidden;border:1px solid #b79a68;border-radius:18px;box-shadow:0 22px 58px #000a;background:#18231f;isolation:isolate}
.stage-bg{position:absolute;inset:0;z-index:0;transition:filter 1s}
.stage-bg:before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,#fff6d51c,transparent 45%),linear-gradient(180deg,#060c12a3 0%,transparent 40%,#050b0a8f 100%)}
.stage-bg:after{content:"";position:absolute;left:-10%;right:-10%;bottom:-16%;height:34%;background:radial-gradient(ellipse at 50% 0%,#c9a9762e,transparent 70%);border-top:1px solid #e4c58a22}
.karaoke{background:radial-gradient(ellipse at 50% 30%,#bd6e77 0%,#6e354d 28%,#29263b 65%,#101820 100%)}
.karaoke:before{background:radial-gradient(ellipse at 25% 25%,#f6d08a70 0%,transparent 23%),radial-gradient(ellipse at 75% 18%,#a8bbef4c 0%,transparent 25%),linear-gradient(180deg,#080d18a8,transparent 48%,#080b107d)}
.walk{background:linear-gradient(180deg,#9aab99 0%,#617d6c 45%,#314a3c 78%,#17261f 100%)}
.walk:before{background:radial-gradient(ellipse at 48% 18%,#f6e8c6a1,transparent 33%),linear-gradient(90deg,#0b1d1429,transparent 25%,transparent 75%,#0b1d1429)}
.confess{background:radial-gradient(ellipse at 50% 37%,#986b73 0%,#62444f 42%,#292532 78%,#12171c 100%)}
.confess:before{background:radial-gradient(circle at 50% 35%,#f7cad75c,transparent 35%),linear-gradient(180deg,#11121b6b,transparent 50%,#0a0d12a8)}
.kiss{background:radial-gradient(ellipse at 50% 40%,#d69a94 0%,#9b6269 34%,#4b3541 70%,#171d23 100%)}
.kiss:before{background:radial-gradient(circle at 50% 42%,#fff0d35c,transparent 30%),radial-gradient(ellipse at 50% 100%,#e6b6a02b,transparent 55%)}
.play{background:linear-gradient(180deg,#c3b18b 0%,#849579 48%,#465c49 80%,#203228 100%)}
.play:before{background:radial-gradient(ellipse at 50% 20%,#fff1ce76,transparent 34%),linear-gradient(90deg,#182a1c33,transparent 30%,transparent 70%,#182a1c33)}
.christmas{background:radial-gradient(ellipse at 50% 10%,#385878 0%,#20394e 42%,#111e2c 78%,#091018 100%)}
.christmas:before{background:radial-gradient(ellipse at 50% 0%,#fff0c755,transparent 35%),radial-gradient(circle at 17% 22%,#fff 0 1px,transparent 2px),radial-gradient(circle at 82% 28%,#fff 0 1px,transparent 2px),radial-gradient(circle at 68% 16%,#fff 0 1px,transparent 2px)}
.stage:before,.stage:after{content:"";position:absolute;z-index:5;top:-3%;height:106%;width:13%;background:repeating-linear-gradient(90deg,#321720 0 9%,#743a43 10% 22%,#4d2630 23% 36%,#321c24 37% 48%);box-shadow:0 0 30px #000b;transition:transform 1.55s cubic-bezier(.72,0,.2,1)}
.stage:before{left:0;transform:translateX(-2%);border-right:2px solid #d2ac78}
.stage:after{right:0;transform:translateX(2%);border-left:2px solid #d2ac78}
.stage.open:before{transform:translateX(-108%)}.stage.open:after{transform:translateX(108%)}
.curtain-top{position:absolute;z-index:6;top:0;left:0;width:100%;height:62px;background:linear-gradient(180deg,#7e414c,#542833 65%,#2d1920);clip-path:polygon(0 0,100% 0,100% 45%,94% 100%,87% 44%,80% 100%,73% 44%,66% 100%,59% 44%,52% 100%,45% 44%,38% 100%,31% 44%,24% 100%,17% 44%,10% 100%,0 45%);box-shadow:0 8px 15px #0008;transform:translateY(0);transition:transform 1.35s cubic-bezier(.72,0,.2,1)}
.stage.open .curtain-top{transform:translateY(-115%)}
.stage-art{position:absolute;z-index:3;inset:0;overflow:hidden}
.actors{position:absolute;inset:0;z-index:3}
 .actor{position:absolute;bottom:8%;height:78%;width:clamp(118px,24%,220px);overflow:visible;filter:drop-shadow(0 17px 15px #0009);transform-origin:center bottom;will-change:transform;z-index:3}
 .actor.owl{left:17%}.actor.fox{right:17%}
 .actor img{display:block;position:absolute;inset:0;width:100%;height:100%;object-fit:contain;object-position:center bottom;background:transparent}
 .actor img.individual-source{width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 5px 12px #0005)}
 .actor-fallback{position:absolute;inset:0;display:grid;place-items:center;font-size:clamp(100px,16vw,160px);filter:drop-shadow(0 12px 12px #0009)}
.stage-prop{position:absolute;z-index:4;pointer-events:none;filter:drop-shadow(0 4px 12px #0007)}
.mic{font-size:53px;bottom:34%;animation:micBounce 1.4s ease-in-out infinite}
.mic.owl-mic{left:34%}.mic.fox-mic{right:34%;animation-delay:.45s}
@keyframes micBounce{50%{transform:translateY(-12px) rotate(-10deg)}}
.music-note{font:700 36px Georgia;color:#ffe5a8;text-shadow:0 0 18px #f7d58d;animation:noteFloat 2.4s ease-in-out infinite}
.music-note.n1{left:26%;top:25%}.music-note.n2{right:27%;top:20%;animation-delay:.8s}
@keyframes noteFloat{0%,100%{transform:translateY(12px) rotate(-8deg);opacity:.4}50%{transform:translateY(-20px) rotate(8deg);opacity:1}}
.heart-eyes{position:absolute;right:-2%;top:8%;z-index:5;color:#ff9ebd;font:700 22px Georgia;letter-spacing:2px;text-shadow:0 0 12px #ffb3cc;animation:eyesPulse 1.15s ease-in-out infinite alternate;white-space:nowrap}
@keyframes eyesPulse{to{transform:scale(1.18);filter:drop-shadow(0 0 9px #ff9ebd)}}
.heart{position:absolute;z-index:4;color:#ffc2d0;text-shadow:0 0 18px #ff9eb5;font-size:30px;animation:heartRise 4s ease-in-out infinite;pointer-events:none}
@keyframes heartRise{0%{transform:translateY(30px) scale(.6);opacity:0}35%{opacity:1}100%{transform:translateY(-90px) scale(1.2);opacity:0}}
/* ANIMACIONES INDEPENDIENTES POR ESCENA */
.motion-karaoke .actor.owl{animation:singOwl 1.25s ease-in-out infinite}
.motion-karaoke .actor.fox{animation:singFox 1.42s ease-in-out infinite .2s}
@keyframes singOwl{0%,100%{transform:translateY(0) rotate(-2deg)}25%{transform:translateY(-12px) rotate(2deg)}50%{transform:translateY(-2px) rotate(-1deg)}75%{transform:translateY(-16px) rotate(2deg)}}
@keyframes singFox{0%,100%{transform:translateY(-2px) rotate(2deg)}30%{transform:translateY(-15px) rotate(-3deg)}60%{transform:translateY(-3px) rotate(2deg)}85%{transform:translateY(-12px) rotate(-2deg)}}
.motion-glance .actor.owl{animation:owlNotice 3.5s ease-in-out infinite}
.motion-glance .actor.fox{animation:foxAdore 3.5s ease-in-out infinite}
@keyframes owlNotice{0%,100%{transform:translateY(0) rotate(0)}48%,72%{transform:translateY(-4px) rotate(3deg)}}
@keyframes foxAdore{0%,100%{transform:translate(0,0) rotate(0)}35%,70%{transform:translate(-13px,-7px) rotate(-7deg)}}
.motion-walk .actor.owl{animation:walkOwl 1.05s ease-in-out infinite}
.motion-walk .actor.fox{animation:walkFox 1.05s ease-in-out infinite .52s}
@keyframes walkOwl{0%,100%{transform:translate(0,0) rotate(-2deg)}25%{transform:translate(6px,-9px) rotate(4deg)}50%{transform:translate(11px,0) rotate(-3deg)}75%{transform:translate(5px,-8px) rotate(4deg)}}
@keyframes walkFox{0%,100%{transform:translate(0,0) rotate(2deg)}25%{transform:translate(-6px,-8px) rotate(-4deg)}50%{transform:translate(-11px,0) rotate(3deg)}75%{transform:translate(-5px,-9px) rotate(-4deg)}}
.motion-confess .actor.owl{animation:approachOwl 4.4s ease-in-out infinite}
.motion-confess .actor.fox{animation:approachFox 4.4s ease-in-out infinite}
@keyframes approachOwl{0%,100%{transform:translateX(0)}35%,68%{transform:translateX(25px) rotate(2deg)}}
@keyframes approachFox{0%,100%{transform:translateX(0)}35%,68%{transform:translateX(-25px) rotate(-2deg)}}
.motion-kiss .actor.owl{animation:firstKissOwl 4.8s ease-in-out infinite}
.motion-kiss .actor.fox{animation:firstKissFox 4.8s ease-in-out infinite}
@keyframes firstKissOwl{0%,15%,100%{transform:translateX(0)}42%,75%{transform:translateX(46px) rotate(5deg)}}
@keyframes firstKissFox{0%,15%,100%{transform:translateX(0)}42%,75%{transform:translateX(-46px) rotate(-5deg)}}
.motion-play .actor.owl{animation:playBounce 1.35s ease-in-out infinite}
.motion-play .actor.fox{animation:playBounce 1.35s ease-in-out infinite .55s}
@keyframes playBounce{0%,100%{transform:translateY(0) rotate(-3deg)}35%{transform:translateY(-24px) rotate(5deg)}65%{transform:translateY(-8px) rotate(-5deg)}}
.motion-christmas .actor.owl{animation:christmasSway 3s ease-in-out infinite}
.motion-christmas .actor.fox{animation:christmasSway 3s ease-in-out infinite .6s}
@keyframes christmasSway{0%,100%{transform:translateY(0) rotate(-1deg)}50%{transform:translateY(-8px) rotate(1deg)}}
 /* DETALLES DE AMBIENTE: luces, suelo, árboles, mobiliario y nieve */
 .stage-details{position:absolute;inset:0;z-index:1;overflow:hidden;pointer-events:none}
 .stage-details i{position:absolute;display:block;font-style:normal}
 .stage-details .floor{left:0;right:0;bottom:0;height:21%;background:linear-gradient(180deg,#171d1a00,#111816a8 35%,#101513e8),repeating-linear-gradient(90deg,transparent 0 8%,#d9c18a0a 8.2% 8.5%);border-top:1px solid #ead8a333}
 .stage-details .speaker{bottom:18%;width:54px;height:105px;border:2px solid #9b8260;border-radius:7px;background:linear-gradient(90deg,#11171a,#384047 45%,#121619);box-shadow:0 10px 18px #0009,inset 0 0 12px #ffffff12}
 .stage-details .speaker:before,.stage-details .speaker:after{content:"";position:absolute;left:50%;transform:translateX(-50%);border-radius:50%;border:2px solid #8d8c82;background:radial-gradient(circle at 35% 28%,#78818a,#222a30 64%,#0b0f11);width:26px;height:26px;top:10px;box-shadow:0 0 0 3px #111}
 .stage-details .speaker:after{top:53px;width:34px;height:34px}
 .details-karaoke .speaker.left{left:4%}.details-karaoke .speaker.right{right:4%}
 .details-karaoke .beam{top:-24%;width:22%;height:100%;background:linear-gradient(180deg,#ffeab65c,transparent 82%);filter:blur(13px);transform-origin:top;opacity:.48;animation:beamSweep 5s ease-in-out infinite alternate}
 .details-karaoke .beam.one{left:18%;transform:rotate(17deg)}.details-karaoke .beam.two{right:18%;transform:rotate(-19deg);background:linear-gradient(180deg,#9fc8ff4c,transparent 82%);animation-delay:1.3s}
 @keyframes beamSweep{to{opacity:.8;filter:blur(19px)}}
 .details-karaoke .disco{width:100px;height:100px;left:50%;top:4%;transform:translateX(-50%);border-radius:50%;background:radial-gradient(circle,#fff9d8 0 2px,transparent 4px),radial-gradient(circle at 35% 35%,#fff4c6,#c0b8a0 14%,#54545a 42%,#171b20 70%);box-shadow:0 0 28px #fff1bd5c;opacity:.6}
 .details-walk .tree{bottom:13%;width:86px;height:72%;background:linear-gradient(90deg,#101f19,#314937 42%,#14291e);clip-path:polygon(50% 0,78% 35%,66% 35%,92% 67%,70% 67%,100% 100%,0 100%,30% 67%,8% 67%,34% 35%,22% 35%);filter:drop-shadow(0 6px 6px #0008);opacity:.85}
 .details-walk .tree.t1{left:3%;transform:scale(.82);transform-origin:bottom}.details-walk .tree.t2{right:4%;transform:scale(1.04);transform-origin:bottom}.details-walk .tree.t3{left:22%;transform:scale(.54);transform-origin:bottom;opacity:.5}
 .details-walk .path{left:32%;right:32%;bottom:-5%;height:55%;background:linear-gradient(180deg,#c4b18a12,#b7a37b59 80%,#6c604b);clip-path:polygon(41% 0,59% 0,100% 100%,0 100%);filter:blur(2px)}
 .details-walk .lantern{left:47%;top:11%;width:30px;height:42px;border:2px solid #cbb17a;border-radius:7px;background:radial-gradient(ellipse,#fff2bf,#d4a65c 28%,#523d2b 75%);box-shadow:0 0 24px #ffe1a06b}
 .details-confess .bench{left:34%;bottom:17%;width:32%;height:42px;border-top:8px solid #684c3d;border-bottom:7px solid #4a352c;box-shadow:0 12px 0 -5px #392a24}
 .details-confess .bench:before,.details-confess .bench:after{content:"";position:absolute;top:-30px;width:8px;height:65px;background:#46342d}.details-confess .bench:before{left:8%}.details-confess .bench:after{right:8%}
 .details-confess .glow{width:170px;height:170px;border-radius:50%;background:radial-gradient(circle,#ffe2b65c,transparent 68%);filter:blur(5px);animation:glowBreath 4s ease-in-out infinite alternate}
 .details-confess .glow.g1{left:6%;top:10%}.details-confess .glow.g2{right:4%;top:14%;animation-delay:1s}
 @keyframes glowBreath{to{opacity:.45;transform:scale(1.16)}}
 .details-kiss .halo{left:50%;top:13%;width:230px;height:230px;transform:translateX(-50%);border-radius:50%;background:radial-gradient(circle,#ffe4d15c 0%,#f2b6ac18 48%,transparent 72%);filter:blur(2px)}
 .details-kiss .petal{width:9px;height:14px;border-radius:90% 5% 90% 5%;background:linear-gradient(135deg,#ffe4dc,#b76b7b);opacity:.75;animation:petalDrift 8s linear infinite}
 .details-kiss .petal.p1{left:18%;top:-8%;}.details-kiss .petal.p2{left:76%;top:-12%;animation-delay:2.2s}.details-kiss .petal.p3{left:60%;top:-5%;animation-delay:4.1s}
 @keyframes petalDrift{to{transform:translate(45px,520px) rotate(420deg);opacity:.08}}
 .details-play .blanket{left:23%;right:23%;bottom:9%;height:23%;border-radius:10px;background:repeating-linear-gradient(45deg,#a14c4d 0 14px,#e0c59d 14px 28px);border:5px solid #e1c99e;transform:perspective(300px) rotateX(36deg);box-shadow:0 12px 22px #0007;opacity:.76}
 .details-play .dice{left:49%;bottom:25%;font-size:39px;text-shadow:0 8px 12px #0009;transform:rotate(14deg)}
 .details-play .lantern{right:14%;bottom:23%;font-size:34px;filter:drop-shadow(0 0 15px #ffe2a0)}
 .details-christmas .pine{bottom:12%;width:90px;height:49%;background:linear-gradient(90deg,#0b211b,#2c5d43 48%,#102d23);clip-path:polygon(50% 0,78% 30%,68% 30%,91% 58%,74% 58%,100% 100%,0 100%,26% 58%,9% 58%,32% 30%,22% 30%);filter:drop-shadow(0 7px 8px #0009)}
 .details-christmas .pine.left{left:6%;transform:scale(.9);transform-origin:bottom}.details-christmas .pine.right{right:6%;transform:scale(1.08);transform-origin:bottom}
 .details-christmas .snowline{left:0;right:0;bottom:0;height:15%;background:linear-gradient(180deg,#c6d5dc00,#dce6e4a8);filter:blur(3px)}
 .details-christmas .lantern{left:50%;bottom:12%;font-size:30px;transform:translateX(-50%);filter:drop-shadow(0 0 18px #ffe0a0)}
 /* CIERRE: LLUVIA DE ESTRELLAS Y CORAZONES */
 .ending-scene{min-height:790px;overflow:hidden;background:radial-gradient(ellipse at 50% 16%,#405d75 0%,#21394c 43%,#111d2a 75%,#0a111a 100%)}
 .ending-scene:before{content:"";position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse at 50% 100%,#d6b67a27,transparent 48%),linear-gradient(180deg,#07111b22,#08111c8c);pointer-events:none}
 #endingParticles{position:absolute;inset:0;z-index:1;overflow:hidden;pointer-events:none}
 .ending-enter .ending-content{animation:endingReveal 1.6s cubic-bezier(.2,.7,.2,1) both}
 @keyframes endingReveal{from{opacity:0;transform:translateY(28px) scale(.98);filter:blur(3px)}to{opacity:1;transform:none;filter:none}}
 .ending-content{position:relative;z-index:2;max-width:780px;margin:0 auto;text-align:center;padding:34px 16px 42px}
 .ending-crown{display:flex;align-items:center;justify-content:center;gap:20px;margin:20px auto 8px;font-size:clamp(68px,12vw,105px);filter:drop-shadow(0 12px 18px #0008)}
 .ending-crown .love{font-size:36px;color:#ffb9ca;text-shadow:0 0 18px #ff91b3;animation:heartBeat 1.5s ease-in-out infinite}
 @keyframes heartBeat{50%{transform:scale(1.28)}}
 .ending-message{font:italic clamp(22px,3vw,29px)/1.65 'Cormorant Garamond',serif;color:#f8e9d3;max-width:720px;margin:20px auto 16px;text-shadow:0 3px 18px #0009}
 .ending-note{display:inline-block;margin:8px auto 26px;padding:14px 24px;border-top:1px solid #e2c58a88;border-bottom:1px solid #e2c58a88;color:#f2d8a8;font:500 13px/1.9 Montserrat,sans-serif;letter-spacing:1.5px;text-transform:uppercase}
 .fall-star{position:absolute;top:-12%;left:var(--x);color:#fff2c4;font-size:var(--size);text-shadow:0 0 9px #fff,0 0 22px #f7d88c;opacity:0;animation:starFall var(--duration) linear var(--delay) infinite}
 @keyframes starFall{0%{transform:translate3d(0,-25px,0) rotate(0);opacity:0}12%{opacity:.95}82%{opacity:.75}100%{transform:translate3d(var(--drift),850px,0) rotate(220deg);opacity:0}}
 .fall-heart{position:absolute;bottom:-9%;left:var(--x);font-size:var(--size);color:#ffc0d0;text-shadow:0 0 16px #ff91b3;opacity:0;animation:heartRiseFinal var(--duration) ease-in var(--delay) infinite}
 @keyframes heartRiseFinal{0%{transform:translateY(0) scale(.5) rotate(-12deg);opacity:0}16%{opacity:.8}82%{opacity:.65}100%{transform:translate(var(--drift),-900px) scale(1.15) rotate(18deg);opacity:0}}
 .ending-divider{color:#e7c88e;font-size:24px;letter-spacing:12px;margin:8px 0}
.shooting{position:absolute;z-index:4;top:14%;left:-18%;font-size:48px;color:#fff2b7;text-shadow:0 0 12px #fff,0 0 35px #ffdf88;animation:shoot 5.8s ease-in-out infinite;pointer-events:none}
.shooting:after{content:"";position:absolute;width:135px;height:2px;right:50%;top:52%;transform:rotate(-18deg);transform-origin:right;background:linear-gradient(90deg,transparent,#fff8d6,#fff);box-shadow:0 0 12px #fff0b5}
@keyframes shoot{0%{left:-18%;top:12%;opacity:0}12%{opacity:1}70%{left:115%;top:48%;opacity:1}100%{left:115%;top:48%;opacity:0}}
.scene-text{position:absolute;z-index:7;bottom:15px;left:8%;right:8%;text-align:center;font:italic 22px/1.5 'Cormorant Garamond',serif;color:#fff1d7;text-shadow:0 2px 12px #000;background:linear-gradient(transparent,#101714d9);padding:25px 10px 8px}
.wishes{display:grid;grid-template-columns:1fr 1fr;gap:18px;max-width:1000px;margin:22px auto}
.wish{background:linear-gradient(145deg,#f6ead5,#dfc9a8);color:#45382d;padding:22px;border-radius:12px;box-shadow:0 12px 35px #0006;text-align:left;border:1px solid #fff0d4}
.wish h3{font:600 25px 'Cormorant Garamond';text-align:center;color:#76523b;margin:0 0 12px}
.wish p{font:16px/1.8 'Cormorant Garamond',serif;white-space:pre-wrap;overflow-wrap:anywhere;margin:0}
.panel{background:#15231fef;border:1px solid #9c8058;border-radius:14px;padding:18px;box-shadow:0 15px 40px #0005}
.wish-scene{overflow:hidden;isolation:isolate}
.wish-scene .wish-sky{position:absolute;inset:0;z-index:0;pointer-events:none;overflow:hidden;background:radial-gradient(ellipse at 50% 10%,#405c75 0%,#1b3043 44%,#0a1420 100%)}
.wish-scene .wish-sky:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 12% 22%,#fff 0 1px,transparent 2px),radial-gradient(circle at 24% 58%,#fff 0 1px,transparent 2px),radial-gradient(circle at 37% 17%,#fff 0 1px,transparent 2px),radial-gradient(circle at 58% 31%,#fff 0 1px,transparent 2px),radial-gradient(circle at 75% 14%,#fff 0 1px,transparent 2px),radial-gradient(circle at 89% 55%,#fff 0 1px,transparent 2px),radial-gradient(circle at 67% 72%,#fff 0 1px,transparent 2px);opacity:.8;animation:starTwinkle 3s ease-in-out infinite alternate}
.wish-scene .wish-sky:after{content:"";position:absolute;left:-25%;top:14%;width:220px;height:2px;background:linear-gradient(90deg,transparent,#fff9d8,#fff);box-shadow:0 0 16px #fff3b8,0 0 40px #fff2bd;transform:rotate(18deg);animation:wishShoot 7s ease-in-out infinite}
@keyframes starTwinkle{to{opacity:.42;filter:brightness(1.7)}}
@keyframes wishShoot{0%{left:-25%;top:15%;opacity:0}9%{opacity:1}55%{left:110%;top:60%;opacity:.9}65%,100%{left:110%;top:60%;opacity:0}}
.wish-scene>.wish-sky~*{position:relative;z-index:1}
#wishFinalSky{position:absolute;inset:0;z-index:0;pointer-events:none;background:radial-gradient(ellipse at 50% 12%,#395674,#182a3d 50%,#09121e 100%);overflow:hidden}
#wishFinalSky:after{content:"";position:absolute;left:-25%;top:20%;width:230px;height:2px;background:linear-gradient(90deg,transparent,#fff9d8,#fff);box-shadow:0 0 16px #fff3b8;transform:rotate(17deg);animation:wishShoot 7.5s ease-in-out infinite 1.4s}
#s8>*:not(#wishFinalSky){position:relative;z-index:1}
@media(max-width:700px){.scene{padding:26px 12px 34px;min-height:700px}.heading{font-size:clamp(31px,8vw,44px)}.sub{font-size:17px}.stage{height:410px}.actor{bottom:10%;height:72%;width:29%}.actor.owl{left:8%}.actor.fox{right:8%}.tree-gallery{height:480px;max-width:470px}.orb{width:52px;height:52px}.orb:nth-child(2){left:26%}.orb:nth-child(3){right:25%}.orb:nth-child(4){left:34%}.orb:nth-child(5){right:31%}#hunt{height:440px}.tree-wrap{width:min(94%,460px)}.gift-box{width:55px;height:43px}.wishes{grid-template-columns:1fr}.memory-card{padding:18px 14px}.memory-card img{max-height:54vh}.scene-text{font-size:19px}.details-karaoke .speaker{width:37px;height:78px}.details-kiss .halo{width:170px;height:170px}.ending-scene{min-height:740px}.ending-content{padding:35px 10px}.ending-note{font-size:11px;letter-spacing:1px;padding:12px 14px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation-duration:.01ms!important;animation-iteration-count:1!important;scroll-behavior:auto!important;transition-duration:.01ms!important}}
</style></head><body><div id="world">
<section class="scene active" id="s1">
  <div class="kicker">24 DE DICIEMBRE · UNA ÚLTIMA SORPRESA</div>
  <h1 class="heading">Encuentra la estrella</h1>
  <p class="sub">Hay recuerdos que iluminan incluso las noches más oscuras. Esta vez, deja que la luz te encuentre.</p>
  <div id="hunt">
    <div class="forest"></div>
    <div class="tree-wrap"><svg class="tree-illustration" viewBox="0 0 520 650" role="img" aria-label="Árbol de Navidad iluminado">
<defs>
  <linearGradient id="foliage-hunt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#426b4e"/><stop offset=".42" stop-color="#1d4935"/><stop offset="1" stop-color="#09251f"/></linearGradient>
  <linearGradient id="foliage-light-hunt" x1="0" y1="0" x2="0.9" y2="1"><stop offset="0" stop-color="#6c8b5b"/><stop offset=".45" stop-color="#315c40"/><stop offset="1" stop-color="#123326"/></linearGradient>
  <linearGradient id="trunk-hunt" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#40291f"/><stop offset=".5" stop-color="#8a6040"/><stop offset="1" stop-color="#2d1d19"/></linearGradient>
  <radialGradient id="red-glass-hunt" cx="30%" cy="25%"><stop stop-color="#fff0d6"/><stop offset=".23" stop-color="#d87a70"/><stop offset=".72" stop-color="#9d2938"/><stop offset="1" stop-color="#4e1527"/></radialGradient>
  <radialGradient id="gold-glass-hunt" cx="30%" cy="25%"><stop stop-color="#fff9d8"/><stop offset=".35" stop-color="#f4d58c"/><stop offset=".78" stop-color="#bd8438"/><stop offset="1" stop-color="#70441f"/></radialGradient>
  <filter id="tree-shadow-hunt" x="-30%" y="-20%" width="160%" height="150%"><feGaussianBlur stdDeviation="8"/></filter>
  <filter id="bulb-glow-hunt" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<ellipse cx="260" cy="615" rx="180" ry="18" fill="#020b08" opacity=".46" filter="url(#tree-shadow-hunt)"/>
<path d="M236 500 C242 535 236 575 226 613 L294 613 C284 576 279 536 284 500Z" fill="url(#trunk-hunt)"/>
<path d="M260 24 C247 62 222 91 185 119 C213 109 239 117 260 140 C281 117 307 109 335 119 C298 91 273 62 260 24Z" fill="url(#foliage-light-hunt)" stroke="#78936a" stroke-opacity=".22" stroke-width="3"/>
<path d="M260 82 C242 128 206 160 147 199 C184 184 224 190 260 218 C296 190 336 184 373 199 C314 160 278 128 260 82Z" fill="url(#foliage-hunt)" stroke="#7d9a70" stroke-opacity=".20" stroke-width="3"/>
<path d="M260 158 C238 214 191 251 112 293 C162 280 217 290 260 325 C303 290 358 280 408 293 C329 251 282 214 260 158Z" fill="url(#foliage-light-hunt)" stroke="#91a47a" stroke-opacity=".20" stroke-width="3"/>
<path d="M260 248 C232 309 175 350 77 399 C143 384 208 399 260 441 C312 399 377 384 443 399 C345 350 288 309 260 248Z" fill="url(#foliage-hunt)" stroke="#819b70" stroke-opacity=".20" stroke-width="3"/>
<path d="M260 350 C224 415 155 462 44 510 C124 491 203 510 260 553 C317 510 396 491 476 510 C365 462 296 415 260 350Z" fill="url(#foliage-light-hunt)" stroke="#8ba17a" stroke-opacity=".22" stroke-width="3"/>
<g fill="none" stroke="#a7ba88" stroke-opacity=".22" stroke-width="3" stroke-linecap="round">
  <path d="M250 58 Q223 93 189 112 M270 58 Q297 93 331 112 M250 119 Q209 160 158 189 M270 119 Q311 160 362 189"/>
  <path d="M250 203 Q194 255 124 282 M270 203 Q326 255 396 282 M250 291 Q177 347 92 385 M270 291 Q343 347 428 385"/>
  <path d="M250 402 Q168 462 66 496 M270 402 Q352 462 454 496"/>
</g>
<path d="M194 112 C232 149 286 174 323 203 C365 236 355 277 318 306 C280 338 223 356 194 390 C163 424 181 468 220 494" fill="none" stroke="#e1c27c" stroke-width="4" stroke-opacity=".7"/>
<path d="M326 112 C288 149 234 174 197 203 C155 236 165 277 202 306 C240 338 297 356 326 390 C357 424 339 468 300 494" fill="none" stroke="#e1c27c" stroke-width="2.5" stroke-opacity=".5"/>
<g class="tree-lights" fill="#ffe7a1">
  <circle cx="212" cy="143" r="5"/><circle cx="252" cy="166" r="4"/><circle cx="302" cy="196" r="5"/><circle cx="343" cy="233" r="4"/>
  <circle cx="305" cy="281" r="5"/><circle cx="248" cy="306" r="4"/><circle cx="187" cy="337" r="5"/><circle cx="136" cy="381" r="4"/>
  <circle cx="196" cy="432" r="5"/><circle cx="260" cy="461" r="4"/><circle cx="332" cy="430" r="5"/><circle cx="394" cy="475" r="4"/>
</g>
<g stroke="#6d4a32" stroke-width="2">
  <path d="M177 212 L177 232 M347 268 L347 289 M108 394 L108 416 M409 416 L409 438"/>
</g>
<g>
  <circle cx="177" cy="239" r="15" fill="url(#red-glass-hunt)"/><circle cx="171" cy="233" r="4" fill="#fff4d5" opacity=".8"/>
  <circle cx="347" cy="296" r="17" fill="url(#gold-glass-hunt)"/><circle cx="341" cy="289" r="4" fill="#fff8dd" opacity=".8"/>
  <circle cx="108" cy="423" r="16" fill="url(#red-glass-hunt)"/><circle cx="102" cy="417" r="4" fill="#fff4d5" opacity=".8"/>
  <circle cx="409" cy="445" r="15" fill="url(#gold-glass-hunt)"/><circle cx="403" cy="439" r="4" fill="#fff8dd" opacity=".8"/>
</g>
<g transform="translate(260 30)"><path d="M0 -24 L6 -7 L24 -7 L10 4 L15 22 L0 11 L-15 22 L-10 4 L-24 -7 L-6 -7Z" fill="#f4d88d" stroke="#fff2c5" stroke-width="2"/><circle r="5" fill="#fffbe5"/></g>
</svg></div>
    <div class="gift-box g1"><i></i></div><div class="gift-box g2"><i></i></div>
    <button id="hiddenStar" type="button" aria-label="Iluminar la noche">✦</button>
    <div id="flash"></div>
  </div>
  <p class="tiny">Encuentra la estrella que está en la copa del árbol y tócala. Su luz despertará todo el bosque.</p>
  <div class="center" id="scene-welcome">
    <h2 class="heading">Una noche para recordar</h2>
    <p class="sub">Antes de llegar a nuestros deseos, quiero volver al principio de nuestra historia.</p>
    <button class="btn" onclick="go('s2')">COMENZAR ✦</button>
  </div>
</section>
<section class="scene" id="s2">
  <div class="kicker">CINCO PEQUEÑOS RECUERDOS</div><h1 class="heading">Un árbol lleno de momentos</h1>
  <p class="sub">Cada esfera guarda una de nuestras actividades. Toca las luces que están entre las ramas y vuelve a descubrirlas.</p>
  <div class="tree-gallery"><svg class="tree-illustration" viewBox="0 0 520 650" role="img" aria-label="Árbol de Navidad iluminado">
<defs>
  <linearGradient id="foliage-memory" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#426b4e"/><stop offset=".42" stop-color="#1d4935"/><stop offset="1" stop-color="#09251f"/></linearGradient>
  <linearGradient id="foliage-light-memory" x1="0" y1="0" x2="0.9" y2="1"><stop offset="0" stop-color="#6c8b5b"/><stop offset=".45" stop-color="#315c40"/><stop offset="1" stop-color="#123326"/></linearGradient>
  <linearGradient id="trunk-memory" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#40291f"/><stop offset=".5" stop-color="#8a6040"/><stop offset="1" stop-color="#2d1d19"/></linearGradient>
  <radialGradient id="red-glass-memory" cx="30%" cy="25%"><stop stop-color="#fff0d6"/><stop offset=".23" stop-color="#d87a70"/><stop offset=".72" stop-color="#9d2938"/><stop offset="1" stop-color="#4e1527"/></radialGradient>
  <radialGradient id="gold-glass-memory" cx="30%" cy="25%"><stop stop-color="#fff9d8"/><stop offset=".35" stop-color="#f4d58c"/><stop offset=".78" stop-color="#bd8438"/><stop offset="1" stop-color="#70441f"/></radialGradient>
  <filter id="tree-shadow-memory" x="-30%" y="-20%" width="160%" height="150%"><feGaussianBlur stdDeviation="8"/></filter>
  <filter id="bulb-glow-memory" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<ellipse cx="260" cy="615" rx="180" ry="18" fill="#020b08" opacity=".46" filter="url(#tree-shadow-memory)"/>
<path d="M236 500 C242 535 236 575 226 613 L294 613 C284 576 279 536 284 500Z" fill="url(#trunk-memory)"/>
<path d="M260 24 C247 62 222 91 185 119 C213 109 239 117 260 140 C281 117 307 109 335 119 C298 91 273 62 260 24Z" fill="url(#foliage-light-memory)" stroke="#78936a" stroke-opacity=".22" stroke-width="3"/>
<path d="M260 82 C242 128 206 160 147 199 C184 184 224 190 260 218 C296 190 336 184 373 199 C314 160 278 128 260 82Z" fill="url(#foliage-memory)" stroke="#7d9a70" stroke-opacity=".20" stroke-width="3"/>
<path d="M260 158 C238 214 191 251 112 293 C162 280 217 290 260 325 C303 290 358 280 408 293 C329 251 282 214 260 158Z" fill="url(#foliage-light-memory)" stroke="#91a47a" stroke-opacity=".20" stroke-width="3"/>
<path d="M260 248 C232 309 175 350 77 399 C143 384 208 399 260 441 C312 399 377 384 443 399 C345 350 288 309 260 248Z" fill="url(#foliage-memory)" stroke="#819b70" stroke-opacity=".20" stroke-width="3"/>
<path d="M260 350 C224 415 155 462 44 510 C124 491 203 510 260 553 C317 510 396 491 476 510 C365 462 296 415 260 350Z" fill="url(#foliage-light-memory)" stroke="#8ba17a" stroke-opacity=".22" stroke-width="3"/>
<g fill="none" stroke="#a7ba88" stroke-opacity=".22" stroke-width="3" stroke-linecap="round">
  <path d="M250 58 Q223 93 189 112 M270 58 Q297 93 331 112 M250 119 Q209 160 158 189 M270 119 Q311 160 362 189"/>
  <path d="M250 203 Q194 255 124 282 M270 203 Q326 255 396 282 M250 291 Q177 347 92 385 M270 291 Q343 347 428 385"/>
  <path d="M250 402 Q168 462 66 496 M270 402 Q352 462 454 496"/>
</g>
<path d="M194 112 C232 149 286 174 323 203 C365 236 355 277 318 306 C280 338 223 356 194 390 C163 424 181 468 220 494" fill="none" stroke="#e1c27c" stroke-width="4" stroke-opacity=".7"/>
<path d="M326 112 C288 149 234 174 197 203 C155 236 165 277 202 306 C240 338 297 356 326 390 C357 424 339 468 300 494" fill="none" stroke="#e1c27c" stroke-width="2.5" stroke-opacity=".5"/>
<g class="tree-lights" fill="#ffe7a1">
  <circle cx="212" cy="143" r="5"/><circle cx="252" cy="166" r="4"/><circle cx="302" cy="196" r="5"/><circle cx="343" cy="233" r="4"/>
  <circle cx="305" cy="281" r="5"/><circle cx="248" cy="306" r="4"/><circle cx="187" cy="337" r="5"/><circle cx="136" cy="381" r="4"/>
  <circle cx="196" cy="432" r="5"/><circle cx="260" cy="461" r="4"/><circle cx="332" cy="430" r="5"/><circle cx="394" cy="475" r="4"/>
</g>
<g stroke="#6d4a32" stroke-width="2">
  <path d="M177 212 L177 232 M347 268 L347 289 M108 394 L108 416 M409 416 L409 438"/>
</g>
<g>
  <circle cx="177" cy="239" r="15" fill="url(#red-glass-memory)"/><circle cx="171" cy="233" r="4" fill="#fff4d5" opacity=".8"/>
  <circle cx="347" cy="296" r="17" fill="url(#gold-glass-memory)"/><circle cx="341" cy="289" r="4" fill="#fff8dd" opacity=".8"/>
  <circle cx="108" cy="423" r="16" fill="url(#red-glass-memory)"/><circle cx="102" cy="417" r="4" fill="#fff4d5" opacity=".8"/>
  <circle cx="409" cy="445" r="15" fill="url(#gold-glass-memory)"/><circle cx="403" cy="439" r="4" fill="#fff8dd" opacity=".8"/>
</g>
<g transform="translate(260 30)"><path d="M0 -24 L6 -7 L24 -7 L10 4 L15 22 L0 11 L-15 22 L-10 4 L-24 -7 L-6 -7Z" fill="#f4d88d" stroke="#fff2c5" stroke-width="2"/><circle r="5" fill="#fffbe5"/></g>
</svg>
    <div class="orbs">
      <button class="orb" data-memory="0" aria-label="Abrir recuerdo: rompecabezas">✧</button>
      <button class="orb" data-memory="1" aria-label="Abrir recuerdo: pizza">✧</button>
      <button class="orb" data-memory="2" aria-label="Abrir recuerdo: árbol">✧</button>
      <button class="orb" data-memory="3" aria-label="Abrir recuerdo: sopa de letras">✧</button>
      <button class="orb" data-memory="4" aria-label="Abrir recuerdo: vitral">✧</button>
    </div>
  </div>
  <p class="tiny">ROMPECABEZAS · PIZZA · ÁRBOL · SOPA DE LETRAS · VITRAL</p>
  <div class="center"><button class="btn" onclick="go('story1')">VOLVER AL PRINCIPIO →</button></div>
</section>
<section class="scene" id="story1"><div class="kicker">7 DE SEPTIEMBRE DE 2025</div><h1 class="heading">Aquella noche de karaoke</h1><p class="sub">Todavía no sabíamos todo lo que vendría después. Solo éramos dos personajes compartiendo canciones.</p><div class="stage"><div class="stage-bg karaoke"></div><div class="curtain-top"></div><div class="stage-art"></div><span class="stage-prop mic owl-mic">🎤</span><span class="stage-prop mic fox-mic">🎤</span><span class="stage-prop music-note n1">♪</span><span class="stage-prop music-note n2">♫</span><div class="scene-text">Una canción, dos voces y el comienzo de algo inesperado.</div></div><div class="center"><button class="btn" onclick="go('story2')">SIGUIENTE RECUERDO →</button></div></section>
<section class="scene" id="story2"><div class="kicker">UNA MIRADA DIFERENTE</div><h1 class="heading">Y el zorrito lo miró...</h1><p class="sub">Entre canciones y risas, el zorrito comenzó a mirar al búho de una manera un poquito distinta.</p><div class="stage"><div class="stage-bg karaoke"></div><div class="curtain-top"></div><div class="stage-art"></div><span class="stage-prop heart-eyes">♥ ♥</span><span class="heart" style="left:23%;top:35%">♥</span><span class="heart" style="right:24%;top:25%;animation-delay:1s">♥</span><div class="scene-text">El zorrito ya tenía una mirada favorita.</div></div><div class="center"><button class="btn" onclick="go('story3')">CONTINUAR →</button></div></section>
<section class="scene" id="story3"><div class="kicker">CONOCIÉNDONOS</div><h1 class="heading">Y seguimos caminando...</h1><p class="sub">Las conversaciones se hicieron más largas. Siempre aparecía algo nuevo que contar, una razón para quedarse un ratito más.</p><div class="stage"><div class="stage-bg walk"></div><div class="curtain-top"></div><div class="stage-art"></div><div class="scene-text">Caminar, hablar y descubrir que el tiempo pasaba volando.</div></div><div class="center"><button class="btn" onclick="go('story4')">Y ENTONCES... →</button></div></section>
<section class="scene" id="story4"><div class="kicker">UN DÍA, CON EL CORAZÓN EN LA MANO</div><h1 class="heading">Compartimos lo que sentíamos</h1><p class="sub">Llegó ese momento en el que las palabras dejaron de esconder lo importante. Los dos compartieron sus sentimientos.</p><div class="stage"><div class="stage-bg confess"></div><div class="curtain-top"></div><div class="stage-art"></div><span class="heart" style="left:20%;top:30%">♥</span><span class="heart" style="left:70%;top:25%;animation-delay:1s">♥</span><span class="heart" style="left:48%;top:18%;animation-delay:2s">♥</span><div class="scene-text">Y descubrieron que sentían algo muy bonito el uno por el otro.</div></div><div class="center"><button class="btn" onclick="go('story5')">EL SIGUIENTE RECUERDO →</button></div></section>
<section class="scene" id="story5"><div class="kicker">UN MOMENTO QUE NO SE OLVIDA</div><h1 class="heading">Nuestro primer beso</h1><p class="sub">Esta vez, el búho se animó a dar el paso y acercarse al zorrito para darle su primer beso.</p><div class="stage"><div class="stage-bg kiss"></div><div class="curtain-top"></div><div class="stage-art"></div><span class="heart" style="left:23%;top:25%">♥</span><span class="heart" style="right:23%;top:20%;animation-delay:.8s">♥</span><div class="scene-text">Y así llegó aquel primer beso. ♥</div></div><div class="center"><button class="btn" onclick="go('story6')">SEGUIR →</button></div></section>
<section class="scene" id="story6"><div class="kicker">TODOS ESOS DÍAS DESPUÉS</div><h1 class="heading">Risas, juegos y más historias</h1><p class="sub">Siguieron hablando, riendo, jugando y llenando los días de pequeños momentos que también merecen quedarse.</p><div class="stage"><div class="stage-bg play"></div><div class="curtain-top"></div><div class="stage-art"></div><span class="stage-prop music-note n1">✧</span><span class="stage-prop music-note n2">✦</span><div class="scene-text">Y sin darse cuenta, fueron creando muchísimos recuerdos más.</div></div><div class="center"><button class="btn" onclick="go('story7')">LLEGAMOS A HOY →</button></div></section>
<section class="scene" id="story7"><div class="kicker">24 DE DICIEMBRE · ESTA NOCHE</div><h1 class="heading">Bajo el cielo de Navidad</h1><p class="sub">Ahora están aquí, juntos, mirando las luces y recordando todo lo que los llevó hasta esta noche.</p><div class="stage"><div class="stage-bg christmas"></div><div class="curtain-top"></div><div class="stage-art"></div><span class="shooting">✦</span><div class="scene-text">Una estrella fugaz cruza el cielo. Es momento de pedir un deseo.</div></div><div class="center"><button class="btn" onclick="go('s7')">PEDIR NUESTROS DESEOS ✦</button></div></section>
<section class="scene wish-scene" id="s7"><div class="wish-sky"></div><div class="kicker">BAJO EL MISMO CIELO</div><h1 class="heading">Los deseos que llevamos con nosotros</h1><p class="sub">Hay deseos que merecen ser escritos y guardados.</p><div class="wishes"><article class="wish"><h3>Mi deseo</h3><p id="myWish"></p></article><article class="wish"><h3>Tu deseo</h3><p id="theirWishPreview">Aquí aparecerá el deseo que escribas.</p></article></div><div class="panel" style="max-width:700px;margin:18px auto"><h2 class="heading" style="font-size:28px">Tu deseo</h2><p class="sub">Tómate tu tiempo. Puedes revisarlo antes de guardarlo.</p><textarea id="theirWish" rows="7" style="width:100%;background:#f7eddd;color:#44372c;border:1px solid #b79c74;border-radius:10px;padding:12px;resize:vertical" placeholder="Escribe aquí tu deseo…"></textarea><div class="center"><button class="btn secondary" onclick="previewWish()">REVISAR MI DESEO</button><button class="btn" onclick="saveWish()">GUARDAR DESEO</button></div><p id="wishStatus" class="tiny center"></p></div><div class="center"><button class="btn" onclick="go('s8')">VER NUESTROS DESEOS ✦</button></div></section>
<section class="scene wish-scene" id="s8"><div id="wishFinalSky"></div><div class="kicker">DOS DESEOS · UNA MISMA ESTRELLA</div><h1 class="heading">Lo que soñamos</h1><div class="wishes"><article class="wish"><h3>Mi deseo</h3><p id="wishFinalMine"></p></article><article class="wish"><h3>Tu deseo</h3><p id="wishFinalTheirs"></p></article></div><div class="center" style="font-size:34px;color:#e7c88e">✦</div><p class="sub">Que el tiempo nos encuentre construyendo, aprendiendo y soñando.</p><div class="center"><button class="btn" onclick="go('s9')">GUARDAR NUESTROS RECUERDOS →</button></div></section>
<section class="scene" id="s9"><div class="kicker">UN RECUERDO PARA CONSERVAR</div><h1 class="heading">Guardemos esta noche</h1><p class="sub">Puedes guardar nuestros deseos y un recuerdo de esta experiencia.</p><div class="center"><button class="btn" onclick="downloadWishes()">↓ NUESTROS DESEOS</button><button class="btn" onclick="downloadMemory()">↓ RECUERDO COMPLETO</button><button class="btn" onclick="go('s10')">CONTINUAR AL CIERRE ✦</button></div></section>
<section class="scene ending-scene" id="s10"><div id="endingParticles" aria-hidden="true"></div><div class="ending-content"><div class="kicker">24 DE DICIEMBRE · UNA HISTORIA QUE CONTINÚA</div><h1 class="heading" style="font-size:clamp(38px,6vw,62px);margin-top:22px">Y la historia continúa...</h1><div class="ending-crown"><span aria-label="Búho">🦉</span><span class="love">♥</span><span aria-label="Zorrito">🦊</span></div><div class="ending-divider">✦　✧　✦</div><p class="ending-message">Todo comenzó con una canción, aquella noche del 7 de septiembre. Y, sin darnos cuenta, llegaron las conversaciones interminables, las risas, los juegos y tantos pequeños momentos que hoy guardo con muchísimo cariño.</p><div class="ending-note">Gracias por hacer que aquella noche siga brillando hasta hoy.</div><p class="ending-message" style="font-size:clamp(20px,2.5vw,25px);margin-top:0">Ojalá todavía nos queden muchísimas páginas bonitas por escribir juntos. ♥</p><div class="center"><button class="btn" onclick="go('s1')">VOLVER A VIVIR LA EXPERIENCIA ✦</button></div></div></section>
</div>
<div id="memoryModal" role="dialog" aria-modal="true" aria-labelledby="memoryTitle"><div class="memory-card"><div id="memoryTitle"></div><div id="memoryImage"></div><div class="center"><button class="btn secondary" onclick="closeMemory()">VOLVER AL ÁRBOL</button></div></div></div>
<script>
const DATA=__DATA__,titles=['Rompecabezas','Pizza','Árbol','Sopa de letras','Vitral'],myWish=DATA.deseo;
let savedWish='';
function go(id){
  document.querySelectorAll('.scene').forEach(s=>s.classList.remove('active'));
  const target=document.getElementById(id);
  if(!target)return;
  target.classList.add('active');
  if(id.startsWith('story')){
    const stage=target.querySelector('.stage');
    if(stage){stage.classList.remove('open');void stage.offsetWidth;requestAnimationFrame(()=>stage.classList.add('open'));}
  }
  if(id==='s7'){
    document.getElementById('myWish').textContent=myWish;
    document.getElementById('theirWishPreview').textContent=savedWish||'Aquí aparecerá el deseo que escribas.';
  }
  if(id==='s8'){
    document.getElementById('wishFinalMine').textContent=myWish;
    document.getElementById('wishFinalTheirs').textContent=savedWish||'Aún no se ha escrito este deseo.';
  }
  if(id==='s10'){
    const ending=document.getElementById('s10');
    ending.classList.remove('ending-enter');void ending.offsetWidth;ending.classList.add('ending-enter');
    buildEndingParticles();
  }
  window.scrollTo({top:0,behavior:'smooth'});
}
const hunt=document.getElementById('hunt');
hunt.addEventListener('pointermove',e=>{const r=hunt.getBoundingClientRect();hunt.style.setProperty('--x',(e.clientX-r.left)+'px');hunt.style.setProperty('--y',(e.clientY-r.top)+'px')});
document.getElementById('hiddenStar').onclick=()=>{
  hunt.classList.add('lit');
  document.getElementById('world').classList.add('world-lit');
  document.getElementById('s1').classList.add('star-lit');
  document.getElementById('scene-welcome').style.display='block';
  document.getElementById('hiddenStar').setAttribute('aria-label','La noche está iluminada');
};
document.querySelectorAll('.orb').forEach(b=>b.addEventListener('click',()=>openMemory(Number(b.dataset.memory),b)));
function openMemory(i,button){
  const modal=document.getElementById('memoryModal');
  document.querySelectorAll('.orb').forEach(b=>b.classList.remove('selected'));
  if(button)button.classList.add('selected');
  document.getElementById('memoryTitle').textContent=titles[i];
  const src=DATA.recuerdos[i];
  document.getElementById('memoryImage').innerHTML=src?'<img src="'+src+'" alt="Recuerdo de '+titles[i]+'">':'<div class="missing">No se encontró el archivo <b>f_'+(i+1)+'</b>.<br><small>Coloca la imagen correspondiente en la misma carpeta que app.py.</small></div>';
  modal.classList.add('show');
}
function closeMemory(){document.getElementById('memoryModal').classList.remove('show');document.querySelectorAll('.orb').forEach(b=>b.classList.remove('selected'))}
document.getElementById('memoryModal').addEventListener('click',e=>{if(e.target.id==='memoryModal')closeMemory()});
function previewWish(){const v=document.getElementById('theirWish').value;document.getElementById('theirWishPreview').textContent=v||'Aún no has escrito tu deseo.';document.getElementById('wishStatus').textContent='Así se verá tu deseo en la composición final.'}
function saveWish(){savedWish=document.getElementById('theirWish').value.trim();if(!savedWish){document.getElementById('wishStatus').textContent='Escribe tu deseo antes de guardarlo.';return}try{localStorage.setItem('day24-wish',savedWish)}catch(e){}document.getElementById('theirWishPreview').textContent=savedWish;document.getElementById('wishStatus').textContent='Tu deseo quedó guardado en esta experiencia.'}
function canvasText(text,ctx,x,y,maxWidth,lineHeight){const words=text.split(/\s+/);let line='';for(let n=0;n<words.length;n++){const test=line+words[n]+' ';if(ctx.measureText(test).width>maxWidth&&n>0){ctx.fillText(line,x,y);line=words[n]+' ';y+=lineHeight}else line=test}ctx.fillText(line,x,y);return y+lineHeight}
function downloadCanvas(c,name){const a=document.createElement('a');a.download=name;a.href=c.toDataURL('image/png');a.click()}
function downloadWishes(){const c=document.createElement('canvas');c.width=1800;c.height=1250;const x=c.getContext('2d');x.fillStyle='#172c32';x.fillRect(0,0,1800,1250);x.fillStyle='#f1d9ad';x.textAlign='center';x.font='58px Georgia';x.fillText('Nuestros deseos',900,100);let y=190;for(const [t,txt] of [['Mi deseo',myWish],['Tu deseo',savedWish||'Aún no se ha escrito este deseo.']]){x.fillStyle='#eee0c9';x.fillRect(100,y,1600,450);x.fillStyle='#75523c';x.font='bold 42px Georgia';x.fillText(t,900,y+65);x.textAlign='left';x.font='30px Georgia';canvasText(txt,x,160,y+125,1480,42);x.textAlign='center';y+=480}downloadCanvas(c,'nuestros_deseos.png')}
function downloadMemory(){const c=document.createElement('canvas');c.width=1800;c.height=900;const x=c.getContext('2d');x.fillStyle='#172c32';x.fillRect(0,0,1800,900);x.fillStyle='#f1d9ad';x.textAlign='center';x.font='58px Georgia';x.fillText('Desde aquel 7 de septiembre',900,150);x.font='34px Georgia';x.fillText('Una noche de karaoke, tantos recuerdos y una Navidad más.',900,230);x.font='90px Georgia';x.fillText('♥',900,460);x.font='28px Georgia';x.fillText('Nuestros deseos',900,600);x.textAlign='left';x.font='25px Georgia';canvasText(myWish,x,150,670,1500,38);downloadCanvas(c,'recuerdo_completo.png')}
function addActor(stage,role){
  const actor=document.createElement('div');actor.className='actor '+role;
  const source=role==='owl'?DATA.buho:DATA.zorro;
  if(source){
    const img=document.createElement('img');img.alt=role==='owl'?'Búho':'Zorrito';img.src=source;img.className='individual-source';
    actor.appendChild(img);
  }else{
    const fallback=document.createElement('span');fallback.className='actor-fallback';fallback.textContent=role==='owl'?'🦉':'🦊';actor.appendChild(fallback);
  }
  actor.setAttribute('aria-label',role==='owl'?'Búho':'Zorrito');
  stage.querySelector('.stage-art').appendChild(actor);
  return actor;
}
function addStageDetails(stage,mode){
  const details=document.createElement('div');details.className='stage-details details-'+mode;
  const add=(cls,content='')=>{const el=document.createElement('i');el.className=cls;if(content)el.textContent=content;details.appendChild(el)};
  if(mode==='karaoke'){
    add('speaker left');add('speaker right');add('beam one');add('beam two');add('disco');add('floor');
  }else if(mode==='walk'){
    add('tree t1');add('tree t2');add('tree t3');add('path');add('lantern');add('floor');
  }else if(mode==='confess'){
    add('bench');add('glow g1');add('glow g2');add('floor');
  }else if(mode==='kiss'){
    add('halo');add('petal p1');add('petal p2');add('petal p3');add('floor');
  }else if(mode==='play'){
    add('blanket');add('dice','⚄');add('lantern','✦');add('floor');
  }else if(mode==='christmas'){
    add('pine left');add('pine right');add('snowline');add('lantern','✧');add('floor');
  }
  const stageArt=stage.querySelector('.stage-art');
  stage.insertBefore(details,stageArt);
}
function buildEndingParticles(){
  const sky=document.getElementById('endingParticles');
  if(!sky||sky.dataset.ready==='yes')return;
  sky.dataset.ready='yes';
  for(let i=0;i<38;i++){
    const star=document.createElement('span');star.className='fall-star';star.textContent=i%4===0?'✧':'✦';
    star.style.setProperty('--x',(Math.random()*100)+'%');
    star.style.setProperty('--size',(8+Math.random()*15)+'px');
    star.style.setProperty('--duration',(5.5+Math.random()*7)+'s');
    star.style.setProperty('--delay',(-Math.random()*12)+'s');
    star.style.setProperty('--drift',((Math.random()-.5)*130)+'px');
    sky.appendChild(star);
  }
  for(let i=0;i<19;i++){
    const heart=document.createElement('span');heart.className='fall-heart';heart.textContent=i%3===0?'♡':'♥';
    heart.style.setProperty('--x',(Math.random()*100)+'%');
    heart.style.setProperty('--size',(10+Math.random()*16)+'px');
    heart.style.setProperty('--duration',(7+Math.random()*8)+'s');
    heart.style.setProperty('--delay',(-Math.random()*14)+'s');
    heart.style.setProperty('--drift',((Math.random()-.5)*100)+'px');
    sky.appendChild(heart);
  }
}
function setupStages(){
  const map={story1:'karaoke',story2:'glance',story3:'walk',story4:'confess',story5:'kiss',story6:'play',story7:'christmas'};
  document.querySelectorAll('.stage').forEach(stage=>{
    const scene=stage.closest('.scene');const mode=map[scene&&scene.id];
    if(mode){stage.classList.add('motion-'+mode);addStageDetails(stage,mode)}
    const owl=addActor(stage,'owl');const fox=addActor(stage,'fox');
    if(scene&&scene.id==='story2'){
      const eyes=document.createElement('span');eyes.className='heart-eyes';eyes.textContent='♥ ♥';fox.appendChild(eyes);
    }
  });
  buildEndingParticles();
}
setupStages();
try{savedWish=localStorage.getItem('day24-wish')||'';document.getElementById('theirWish').value=savedWish}catch(e){}
</script></body></html>'''

        html_dia24 = html_dia24.replace("__DATA__", datos_dia24)
        components.html(html_dia24, height=1250, scrolling=True)


    # =========================
    # BOTÓN COMÚN PARA REGRESAR AL CALENDARIO
    # =========================
    st.write("")
    st.write("")

    columna1, columna2, columna3 = st.columns([1.5, 1, 1.5])

    with columna2:
        regresar = st.button(
            "Volver al calendario",
            key="volver_calendario_dia",
            use_container_width=True
        )

    if regresar:
        st.session_state.pantalla = "calendario"
        st.rerun()
