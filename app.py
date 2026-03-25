import streamlit as st
from datetime import datetime
import logika


st.set_page_config(page_title="Zawodowiec PRO", page_icon="🎓", layout="wide")

st.title("Zawodowiec PRO - Nauka do egzaminu")
st.markdown("Aplikacja wspierająca przygotowania do praktycznego egzaminu zawodowego.")


data_egzaminu = datetime(2026, 6, 15)  # Przykładowa data egzaminu
dni_do_egzaminu = logika.oblicz_dni(data_egzaminu)

st.sidebar.header("Twój Cel ")
st.sidebar.info(f"Do egzaminu pozostało: **{dni_do_egzaminu} dni!**")
st.sidebar.progress(min(100, (100 - dni_do_egzaminu)), text="Presja rośnie!")


st.subheader("Wybierz zagadnienie do nauki")
pytania = logika.wczytaj_baze()

if pytania:

    dzialy = list(set([p["dzial"] for p in pytania]))
    wybrany_dzial = st.selectbox("Wybierz dział:", dzialy)

    st.divider()


    for p in pytania:
        if p["dzial"] == wybrany_dzial:
            st.write(f"###  Pytanie: {p['pytanie']}")


            with st.expander("💡 Pokaż rozwiązanie krok po kroku"):
                st.write(p["rozwiazanie"])


            if st.button(f" Umiem to! (Zadanie {p['id']})", key=p['id']):
                st.toast("Zapisano postęp!", icon="🎉")
else:
    st.warning("Baza pytań jest pusta. Czekamy na Osobę 3!")