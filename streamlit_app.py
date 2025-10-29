import streamlit as st

st.set_page_config(
    page_title="PET Produção UFSC",
    page_icon="📘",
    layout="wide"
)

# 🔹 CSS personalizado (colocado dentro de um st.markdown)
st.markdown("""
    <style>
    /* Fundo geral */
    .stApp {
        background-color: #f9fafc;
        background-image: linear-gradient(180deg, #ffffff 0%, #f3f6fa 100%);
    }

    /* Títulos */
    h1, h2, h3 {
        font-family: 'Poppins', sans-serif;
    }

    /* Botões */
    button[kind="primary"] {
        background-color: #003366 !important;
        color: white !important;
        border-radius: 10px !important;
        padding: 0.5em 1em !important;
        font-weight: 600 !important;
    }
    button[kind="primary"]:hover {
        background-color: #FDB813 !important;
        color: #003366 !important;
    }

    /* Caixa lateral */
    [data-testid="stSidebar"] {
        background-color: #003366;
        color: white;
    }
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] label {
        color: white !important;
    }

    /* Rodapé */
    footer {
        visibility: hidden;
    }
    </style>
""", unsafe_allow_html=True)
