import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Magazyn – Dostawy", layout="centered")

st.title("🚚 Magazyn – Rejestr Dostaw")

# Inicjalizacja danych
if "dostawy" not in st.session_state:
    st.session_state.dostawy = pd.DataFrame(
        columns=["Data", "Towar", "Ilość", "Dostawca"]
    )

# =========================
# Dodawanie dostawy
# =========================
st.header("➕ Dodaj dostawę")

with st.form("formularz_dostawy"):
    data = st.date_input("Data dostawy", value=date.today())
    towar = st.text_input("Nazwa towaru")
    ilosc = st.number_input("Ilość", min_value=1, step=1)
    dostawca = st.text_input("Dostawca")
    zapis = st.form_submit_button("Zapisz dostawę")

    if zapis and towar:
        nowa_dostawa = pd.DataFrame(
            [[data, towar, ilosc, dostawca]],
            columns=st.session_state.dostawy.columns
        )

        st.session_state.dostawy = pd.concat(
            [st.session_state.dostawy, nowa_dostawa],
            ignore_index=True
        )

        st.success("Dostawa dodana")

# =========================
# Historia dostaw
# =========================
st.header("📋 Historia dostaw")

if st.session_state.dostawy.empty:
    st.info("Brak zarejestrowanych dostaw")
else:
    st.dataframe(st.session_state.dostawy, use_container_width=True)

# =========================
# Podsumowanie ilości
# =========================
st.header("📦 Podsumowanie dostaw")

if not st.session_state.dostawy.empty:
    podsumowanie = (
        st.session_state.dostawy
        .groupby("Towar")["Ilość"]
        .sum()
        .reset_index()
        .rename(columns={"Ilość": "Łączna ilość"})
    )

    st.dataframe(podsumowanie, use_container_width=True)

# =========================
# Usuwanie dostawy
# =========================
st.header("🗑️ Usuń dostawę")

if st.session_state.dostawy.empty:
    st.info("Brak dostaw do usunięcia")
else:
    index = st.selectbox(
        "Wybierz dostawę",
        st.session_state.dostawy.index
    )

    if st.button("Usuń dostawę"):
        st.session_state.dostawy = st.session_state.dostawy.drop(index)
        st.success("Dostawa usunięta")
