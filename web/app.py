import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")
SYSTEM_PROMPT = os.getenv(
    "SYSTEM_PROMPT",
    "Tu es un assistant de révision pour étudiants. Réponds toujours en français, de façon concise.",
)

st.set_page_config(page_title="Mon assistant IA", page_icon="🤖", layout="centered")

st.markdown(
    """
    <style>
    /* Fond de la page */
    .stApp {
        background: linear-gradient(160deg, #fdf2f8 0%, #fff1f2 50%, #fffafc 100%);
    }

    /* Barre latérale */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #9d174d 0%, #db2777 100%);
    }
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] div {
        color: #ffffff;
    }
    .carte {
        background: rgba(255, 255, 255, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        padding: 10px 14px;
        margin-bottom: 10px;
    }
    .carte .label {
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        opacity: 0.75;
    }
    .carte .valeur {
        font-size: 1rem;
        font-weight: 600;
        word-break: break-all;
    }
    [data-testid="stSidebar"] .stButton button {
        background: #ffffff;
        border: none;
        border-radius: 10px;
        font-weight: 600;
    }
    [data-testid="stSidebar"] .stButton button p {
        color: #be185d;
    }
    [data-testid="stSidebar"] .stButton button:hover {
        background: #fce7f3;
    }
    .pied {
        margin-top: 24px;
        font-size: 0.8rem;
        opacity: 0.7;
        text-align: center;
    }

    /* Bandeau titre */
    .titre {
        background: linear-gradient(90deg, #db2777, #f472b6);
        padding: 22px 26px;
        border-radius: 16px;
        margin-bottom: 18px;
        box-shadow: 0 6px 18px rgba(219, 39, 119, 0.25);
    }
    .titre h1 {
        color: #ffffff;
        margin: 0;
        font-size: 2rem;
    }
    .titre p {
        color: #ffffff;
        margin: 6px 0 0 0;
        opacity: 0.9;
    }

    /* Bulles de chat */
    [data-testid="stChatMessage"] {
        background: #ffffff;
        border-radius: 14px;
        border-left: 4px solid #ec4899;
        padding: 12px 16px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.06);
    }

    /* Zone de saisie */
    [data-testid="stChatInput"] {
        border: 2px solid #f9a8d4;
        border-radius: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="titre">
        <h1>🤖 Mon assistant IA</h1>
        <p>Assistant de révision local · Docker Compose + Ollama</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if "msgs" not in st.session_state:
    st.session_state.msgs = []

AVATARS = {"user": "🧑‍🎓", "assistant": "🤖"}

for m in st.session_state.msgs:
    st.chat_message(m["role"], avatar=AVATARS[m["role"]]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    st.chat_message("user", avatar=AVATARS["user"]).write(prompt)
    with st.spinner("Réflexion..."):
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.msgs
        r = requests.post(
            f"{OLLAMA}/api/chat",
            json={"model": MODEL, "messages": messages, "stream": False},
            timeout=300,
        )
        answer = r.json()["message"]["content"]
    st.session_state.msgs.append({"role": "assistant", "content": answer})
    st.chat_message("assistant", avatar=AVATARS["assistant"]).write(answer)

with st.sidebar:
    st.markdown("## ⚙️ Paramètres")
    st.markdown(
        f"""
        <div class="carte"><div class="label">🧠 Modèle</div><div class="valeur">{MODEL}</div></div>
        <div class="carte"><div class="label">🌐 Serveur</div><div class="valeur">{OLLAMA}</div></div>
        <div class="carte"><div class="label">💬 Messages</div><div class="valeur">{len(st.session_state.msgs)}</div></div>
        <div class="carte"><div class="label">🎓 Rôle</div><div class="valeur">Assistant de révision</div></div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("🗑️ Nouvelle conversation", use_container_width=True):
        st.session_state.msgs = []
        st.rerun()
    st.markdown('<div class="pied">TP Docker · 2 conteneurs · 100 % local</div>', unsafe_allow_html=True)