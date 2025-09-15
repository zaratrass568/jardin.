import streamlit as st
import random
from datetime import datetime

# Configuración de la página
st.set_page_config(page_title="Jardín Poético", page_icon="🌸", layout="centered")

# 🌄 Fondo dinámico según la hora
def aplicar_fondo_dinamico():
    hora = datetime.now().hour
    if 6 <= hora < 12:
        fondo = "https://images.unsplash.com/photo-1502082553048-f009c37129b9"  # Mañana
    elif 12 <= hora < 18:
        fondo = "https://images.unsplash.com/photo-1506744038136-46273834b3fb"  # Tarde
    elif 18 <= hora < 21:
        fondo = "https://images.unsplash.com/photo-1503264116251-35a269479413"  # Atardecer
    else:
        fondo = "https://images.unsplash.com/photo-1503264116251-35a269479413"  # Noche

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("{fondo}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

aplicar_fondo_dinamico()

# 🌸 Animación de pétalos continuos
petalos_css = """
<style>
@keyframes fall {
  0% {transform: translateY(-10px) rotate(0deg);}
  100% {transform: translateY(100vh) rotate(360deg);}
}
.petal {
  position: fixed;
  top: -10px;
  color: #ffb7c5;
  font-size: 22px;
  animation-name: fall;
  animation-timing-function: linear;
  animation-iteration-count: infinite;
}
</style>
"""

petalos_html = "".join([
    f'<div class="petal" style="left: {random.randint(0,100)}%; '
    f'animation-duration: {random.randint(8,18)}s; '
    f'animation-delay: {random.randint(0,15)}s;">🌸</div>'
    for _ in range(40)
])

st.markdown(petalos_css + petalos_html, unsafe_allow_html=True)

# Bancos de palabras
sujetos = ["Tus ojos", "Tu sonrisa", "Nuestro amor", "Mi corazón",
           "El universo", "Tu voz", "La luna", "Tus manos", "Tu risa", "Mis sueños"]

acciones = ["ilumina", "abraza", "hace florecer", "susurra", "enciende",
            "acaricia", "inspira", "guía", "transforma", "acompaña"]

complementos = ["mis días", "mi alma", "mis sueños", "cada instante", "mi destino",
                "mi camino", "mi universo", "mi esperanza", "mis latidos", "mi silencio"]

finales = [
    "cada pétalo habla de nuestro amor",
    "el viento lleva tu nombre",
    "mi corazón late solo por ti",
    "el universo sonríe contigo",
    "la luna guarda tus secretos",
    "mis sueños florecen contigo",
    "el amanecer me recuerda a ti",
    "la eternidad empieza en tu mirada",
    "la brisa susurra tu voz",
    "mis latidos son versos para ti"
]

# Funciones poéticas
def generar_poema_flor():
    versos = [f"{random.choice(sujetos)} {random.choice(acciones)} {random.choice(complementos)}"
              for _ in range(random.randint(2, 3))]
    versos.append(random.choice(finales))
    return "\n".join(versos)

def generar_poema_final():
    return "\n".join([
        f"{random.choice(sujetos)} {random.choice(acciones)} {random.choice(complementos)}"
        for _ in range(random.randint(4, 6))
    ])

# Estado inicial
if "poema_secreto" not in st.session_state:
    st.session_state.poema_secreto = generar_poema_final().upper()
    st.session_state.progreso = {i: 0 for i, ch in enumerate(st.session_state.poema_secreto) if ch not in [" ", "\n"]}
    st.session_state.crecidas = {i: False for i in st.session_state.progreso}
    st.session_state.versos_flor = ""

# Vista del jardín (solo letras o 🌱)
def mostrar_jardin():
    jardin = ""
    for i, ch in enumerate(st.session_state.poema_secreto):
        if ch == " ":
            jardin += "  "
        elif ch == "\n":
            jardin += "\n"
        elif st.session_state.crecidas[i]:
            jardin += f"{ch} "
        else:
            jardin += "🌱 "
    return jardin

# 🌸 Interfaz principal
st.title("🌿 Jardín Poético Interactivo 🌿")
st.write("Cada flor que riegues florecerá con un mini-poema 🌸")

st.markdown("### Vista del jardín")
st.text_area("🌸 Jardín panorámico", mostrar_jardin(), height=300)

# Botón de riego
if not all(st.session_state.crecidas.values()):
    if st.button("💧 Regar una planta"):
        for i in range(len(st.session_state.poema_secreto)):
            if st.session_state.poema_secreto[i] not in [" ", "\n"] and not st.session_state.crecidas[i]:
                st.session_state.progreso[i] += 1
                st.session_state.versos_flor = generar_poema_flor()
                if st.session_state.progreso[i] >= 1:
                    st.session_state.crecidas[i] = True
                break

    st.markdown("### 🌸 Poema florecido")
    st.text_area("Versos revelados", st.session_state.versos_flor, height=150)

else:
    st.success("✨ El jardín ha florecido por completo ✨")

    # 🌹 Espectáculo de rosas final
    show_css = """
    <style>
    @keyframes roseFall {
      0% {transform: translateY(-10px) rotate(0deg);}
      100% {transform: translateY(100vh) rotate(720deg);}
    }
    .rose {
      position: fixed;
      top: -10px;
      color: #ff4d6d;
      font-size: 28px;
      animation-name: roseFall;
      animation-timing-function: linear;
      animation-iteration-count: infinite;
    }
    .poema-final {
      background: rgba(0,0,0,0.6);
      padding: 30px;
      border-radius: 20px;
      font-size: 22px;
      font-weight: bold;
      color: white;
      text-align: center;
      line-height: 1.8em;
      box-shadow: 0px 0px 25px rgba(255,77,109,0.8);
      margin-top: 30px;
    }
    </style>
    """

    rose_html = "".join([
        f'<div class="rose" style="left: {random.randint(0,100)}%; '
        f'animation-duration: {random.randint(6,12)}s; '
        f'animation-delay: {random.randint(0,10)}s;">🌹</div>'
        for _ in range(50)
    ])

    st.markdown(show_css + rose_html, unsafe_allow_html=True)

    st.markdown(
        f'<div class="poema-final">{st.session_state.poema_secreto.replace("\\n","<br>")}</div>',
        unsafe_allow_html=True
    )
