import streamlit as st
import requests

# ===== CONFIGURACIÓN DE PÁGINA =====
st.set_page_config(page_title="🎬 Pelis Kids", page_icon="🍿", layout="centered")

# ===== ESTILOS PERSONALIZADOS =====
st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(135deg, #89f7fe, #66a6ff);
            background-attachment: fixed;
            color: #000000;
            font-family: 'Comic Sans MS', cursive, sans-serif;
        }
        .titulo {
            text-align: center;
            font-size: 46px;
            font-weight: bold;
            color: #000000;
            text-shadow: 2px 2px 8px rgba(255,255,255,0.4);
            margin-bottom: 10px;
        }
        .subtitulo {
            text-align: center;
            font-size: 18px;
            color: #000000;
            margin-bottom: 25px;
        }
        .tarjeta {
            background: rgba(255, 255, 255, 0.7);
            border-radius: 20px;
            padding: 20px;
            backdrop-filter: blur(6px);
            border: 2px solid rgba(255, 255, 255, 0.5);
            margin-top: 15px;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
        }
        div.stButton > button {
            background: linear-gradient(90deg, #ff9a9e, #fad0c4);
            color: #000000;
            border: none;
            border-radius: 25px;
            font-size: 18px;
            font-weight: bold;
            padding: 10px 30px;
            transition: all 0.3s ease;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
        }
        div.stButton > button:hover {
            background: linear-gradient(90deg, #fad0c4, #ff9a9e);
            transform: scale(1.08);
        }
        .stSelectbox label, .stTextInput label {
            color: #000000 !important;
            font-weight: 600;
        }
        /* Texto dentro del select (blanco) */
        .stSelectbox div[data-baseweb="select"] div {
            color: #ffffff !important;
            background-color: rgba(0, 0, 0, 0.6);
        }
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #ffecd2, #fcb69f);
            color: #000000;
        }
    </style>
""", unsafe_allow_html=True)

# ===== CABECERA =====
st.markdown('<div class="titulo">🎈 Pelis Kids</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitulo">Descubrí información divertida sobre tus películas favoritas 🍿✨</div>', unsafe_allow_html=True)

# ===== LISTA DE PELÍCULAS =====
pelis_sugeridas = [
    "Los Pingüinos de Madagascar 🐧",
    "Toy Story 🤠",
    "Shrek 🧅",
    "El Rey León 🦁",
    "Buscando a Nemo 🐠",
    "Frozen ❄️",
    "Encanto 🌸",
    "Coco 🎸",
    "Monsters Inc 👾",
    "Zootopia 🦊"
]

# ===== ENTRADA PRINCIPAL =====
pelicula_seleccionada = st.selectbox("🎬 Elegí una película de la lista o escribí otra:", pelis_sugeridas)
pelicula_input = st.text_input("✏️ O escribí otra película si querés buscar diferente:")

# ===== API KEY =====
API_KEY = "a8542d47"
pelicula = pelicula_input if pelicula_input else pelicula_seleccionada.replace("🦁", "").replace("🎸", "").replace("❄️", "").replace("🧅", "").replace("🐧", "").replace("🐠", "").replace("👾", "").replace("🌸", "").replace("🦊", "").replace("🤠", "").strip()

# ===== BOTÓN PRINCIPAL =====
if st.button("🍭 Buscar Película"):
    if pelicula:
        url = f"http://www.omdbapi.com/?t={pelicula}&apikey={API_KEY}&plot=short"
        response = requests.get(url).json()

        if response.get("Response") == "True":
            st.markdown(f"""
                <div class="tarjeta">
                    <h3>🎬 {response["Title"]}</h3>
                    <p><b>📅 Año:</b> {response['Year']}</p>
                    <p><b>🎭 Género:</b> {response['Genre']}</p>
                    <p><b>⭐ IMDB:</b> {response['imdbRating']}</p>
                    <p><b>📝 Sinopsis:</b> {response['Plot']}</p>
                </div>
            """, unsafe_allow_html=True)
            if response.get("Poster") and response["Poster"] != "N/A":
                st.image(response["Poster"], caption=response["Title"])
        else:
            st.error("😅 No se encontró la película. Probá con otro nombre o revisá la ortografía.")
    else:
        st.warning("🎈 Escribí o elegí una película primero.")

# ===== SIDEBAR =====
with st.sidebar:
    st.header("🌟 Acerca de esta App")
    st.write("Esta app usa la **OMDb API** para mostrar información divertida de películas infantiles.")
    st.write("Creada por: 👩‍💻 *Genesis Saravia* 💖")
    st.image("https://cdn-icons-png.flaticon.com/512/616/616408.png", width=120)
