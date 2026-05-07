import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Album photo", page_icon="🏆")

# Charger les comptes
def load_accounts():
    return pd.read_csv("accounts.csv")

accounts = load_accounts()

# Nettoyer les données
accounts["name"] = accounts["name"].astype(str).str.strip()
accounts["password"] = accounts["password"].astype(str).str.strip()

# Variables de session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# -----------------------------
# PAGE DE CONNEXION
# -----------------------------
if not st.session_state.logged_in:

    st.title("Connexion")

    name = st.text_input("Nom d'utilisateur")
    password = st.text_input("Mot de passe", type="password")

    if st.button("Se connecter"):

        name = name.strip()
        password = password.strip()

        user = accounts[
            (accounts["name"] == name) &
            (accounts["password"] == password)
        ]

        if not user.empty:
            st.session_state.logged_in = True
            st.session_state.username = name
            st.rerun()

        else:
            st.error("Nom d'utilisateur ou mot de passe incorrect")

# -----------------------------
# PAGE D'ACCUEIL
# -----------------------------
else:

    # Sidebar
    st.sidebar.title("Menu")
    st.sidebar.write(f"Bienvenue {st.session_state.username}")

    menu = st.sidebar.radio(
        "Navigation",
        ["Accueil", "Album"]
    )

    # Bouton déconnexion
    if st.sidebar.button("Déconnexion"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    # Page accueil
    if menu == "Accueil":
        st.title("Page d'accueil")
        st.write("Bienvenue dans l'application")

    # Page album
    elif menu == "Album":

        st.title("Bienvenue chez les champions 🏆")

        # Création des 3 colonnes
        col1, col2, col3 = st.columns(3)

        # Colonne 1
        with col1:
            st.image("images/Capture d’écran 2026-05-07 114332.jpg")

        # Colonne 2
        with col2:
            st.image("images/Capture d’écran 2026-05-07 114311.jpg")

        # Colonne 3
        with col3:
            st.image("images/Capture d’écran 2026-05-07 114421.jpg")



