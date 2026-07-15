import time
from typing import Tuple

import pandas as pd
import streamlit as st
from bs4 import BeautifulSoup as bs
from requests import get


st.set_page_config(page_title="CoinAfrica Scrap App", layout="wide")


def local_css(file_name: str) -> None:
    """Charge un fichier CSS local pour styliser l'app."""
    try:
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning(f"Fichier CSS non trouvé: {file_name}")


local_css("style.css")


def _clean_price_to_int(raw_price: str) -> int:
    """Nettoie un prix texte '1 000 000 CFA' -> 1000000."""
    return int(
        raw_price.replace(" ", "")
        .replace("CFA", "")
        .replace("\xa0", "")
        .strip()
    )


@st.cache_data
def scrape_coinafrica_voitures(page_debut: int, page_fin: int) -> pd.DataFrame:
    """Scrape des voitures CoinAfrica sur plusieurs pages."""
    df = pd.DataFrame()
    class_p = [
        "ad__card-description monthly-payment-description",
        "ad__card-description",
    ]

    for p in range(page_debut, page_fin + 1):
        url = f"https://sn.coinafrique.com/categorie/voitures?page={p}"
        res = get(url, timeout=10)
        soup = bs(res.text, "html.parser")
        containers = soup.find_all("div", class_="col s6 m4 l3")

        data = []
        for container in containers:
            obj = None
            for clas_p in class_p:
                try:
                    inf = container.find("p", class_=clas_p).text.split()
                    marque = " ".join(inf[:-1])
                    annee = int(inf[-1])
                    prix_txt = container.find("p", class_="ad__card-price").text
                    prix = _clean_price_to_int(prix_txt)
                    adresse = (
                        container.find("p", class_="ad__card-location")
                        .span.text.strip()
                    )
                    proprietaire = (
                        container.find("p", class_="title").text.strip()
                    )
                    image_lien = container.find(
                        "img", class_="ad__card-img"
                    )["src"]
                    obj = {
                        "marque": marque,
                        "annee": annee,
                        "prix": prix,
                        "adresse": adresse,
                        "proprietaire": proprietaire,
                        "image_lien": image_lien,
                    }
                    break
                except Exception:
                    continue
            if obj is not None:
                data.append(obj)

        if data:
            DF = pd.DataFrame(data)
            df = pd.concat([df, DF], axis=0).reset_index(drop=True)

        time.sleep(1)

    if not df.empty:
        df.drop_duplicates(inplace=True)

    return df


@st.cache_data
def scrape_coinafrica_montres(page_debut: int, page_fin: int) -> pd.DataFrame:
    """Scrape des montres connectées CoinAfrica sur plusieurs pages."""
    df = pd.DataFrame()
    base_url = "https://sn.coinafrique.com/categorie/montres-connectees-et-gps"

    for p in range(page_debut, page_fin + 1):
        url = f"{base_url}?page={p}"
        res = get(url, timeout=10)
        soup = bs(res.text, "html.parser")
        containers = soup.find_all("div", class_="col s6 m4 l3")

        data = []
        for container in containers:
            try:
                titre = (
                    container.find(
                        "p", class_="ad__card-description"
                    ).text.strip()
                )
                prix_txt = container.find(
                    "p", class_="ad__card-price"
                ).text
                prix = _clean_price_to_int(prix_txt)
                adresse = (
                    container.find("p", class_="ad__card-location")
                    .span.text.strip()
                )
                proprietaire = (
                    container.find("p", class_="title").text.strip()
                )
                image_lien = container.find(
                    "img", class_="ad__card-img"
                )["src"]
                timesince = (
                    container.find(
                        "div", class_="ad__card-timesince"
                    ).text.strip()
                )
                is_pro = "is-pro" in container.find(
                    "div", class_="card-action"
                )["class"]
                obj = {
                    "titre": titre,
                    "prix": prix,
                    "adresse": adresse,
                    "proprietaire": proprietaire,
                    "image_lien": image_lien,
                    "timesince": timesince,
                    "is_pro": is_pro,
                }
                data.append(obj)
            except Exception:
                continue

        if data:
            DF = pd.DataFrame(data)
            df = pd.concat([df, DF], axis=0).reset_index(drop=True)

        time.sleep(1)

    if not df.empty:
        df.drop_duplicates(inplace=True)

    return df


def convert_df_to_csv(df: pd.DataFrame) -> bytes:
    """Convertit un DataFrame en CSV encodé pour le téléchargement."""
    return df.to_csv(index=False).encode("utf-8")


def sidebar_controls() -> Tuple[str, int, int]:
    """Barre latérale pour choisir source et intervalle de pages."""
    st.sidebar.header("Paramètres de scraping")

    source = st.sidebar.radio(
        "Source à scraper",
        ("CoinAfrica - Voitures", "CoinAfrica - Montres connectées"),
    )

    page_debut = st.sidebar.number_input(
        "Page de début", min_value=1, max_value=500, value=1, step=1
    )
    page_fin = st.sidebar.number_input(
        "Page de fin", min_value=page_debut, max_value=500, value=3, step=1
    )

    st.sidebar.info(
        "Pour respecter le site, évitez de scraper trop de pages "
        "(gardez un intervalle raisonnable)."
    )

    return source, int(page_debut), int(page_fin)


def main() -> None:
    st.markdown(
        "<div class='big-title'>CoinAfrica Scrap App</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<div class='subtitle'>Application Streamlit pour scraper les "
        "annonces CoinAfrica (voitures et montres connectées)</div>",
        unsafe_allow_html=True,
    )
    st.write("")

    source, page_debut, page_fin = sidebar_controls()

    col1, col2 = st.columns([2, 3])

    with col1:
        st.subheader("Lancer le scraping")
        if st.button("Scraper les données"):
            with st.spinner("Scraping en cours, merci de patienter..."):
                try:
                    if source == "CoinAfrica - Voitures":
                        df = scrape_coinafrica_voitures(page_debut, page_fin)
                    else:
                        df = scrape_coinafrica_montres(page_debut, page_fin)
                except Exception as e:
                    st.error(f"Erreur pendant le scraping : {e}")
                    return

            if df.empty:
                st.warning("Aucune donnée récupérée. Vérifiez les pages ou le site.")
                return

            nb_lignes, nb_colonnes = df.shape
            st.success(
                f"Données récupérées avec succès : {nb_lignes} lignes, "
                f"{nb_colonnes} colonnes."
            )

            csv_bytes = convert_df_to_csv(df)
            st.download_button(
                label="Télécharger les données en CSV",
                data=csv_bytes,
                file_name="coinafrica_data.csv",
                mime="text/csv",
            )

            st.write("Aperçu des données :")
            st.dataframe(df)

        else:
            st.info(
                "Choisissez une source et un intervalle de pages, puis cliquez "
                "sur **Scraper les données**."
            )

    with col2:
        st.subheader("Rappel pédagogique")
        st.markdown(
            """
            - Cette application reprend la logique de scraping sur plusieurs pages :
              - boucle sur les numéros de page,
              - requêtes HTTP (`requests.get`),
              - parsing du HTML avec `BeautifulSoup`,
              - construction d'un `DataFrame` `pandas`.
            - Streamlit ajoute:
              - une interface pour choisir les paramètres,
              - des boutons et messages,
              - un bouton pour télécharger directement les données.
            """
        )


if __name__ == "__main__":
    main()

