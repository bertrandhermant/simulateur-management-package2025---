import streamlit as st
import pandas as pd

def simulateur_management_package(params):
    # Calculs comme dans les échanges précédents
    # Place ici toutes tes logiques métiers sur la base des paramètres modifiables
    return params # Pour l'exemple, on renvoie le dictionnaire

st.title('Simulateur Management Package')

# Champs modifiables par l'utilisateur
params = {
    'D21': st.text_input('Situation matrimoniale', 'Marié'),
    'D23': st.number_input('Quotient familial', value=3),
    'D44': st.number_input('Valeur réelle à l\'acquisition', value=1000000),
    'D45': st.number_input('Nombre de titres', value=100),
    'D46': st.number_input('Prix d\'exercice', value=10000),
    'D50': st.number_input('Valeur société à la cession', value=10000000),
    'D51': st.number_input('Dettes à la cession', value=10),
    'D52': st.number_input('Investissement', value=10000),
    'D56': st.number_input('Valeur titres à la sortie', value=150000),
    'D57': st.number_input('Multiple investissement', value=15),
    'D65': st.number_input('Prix de cession total', value=640035),
    'D66': st.number_input('Gain net', value=477020),
    'D67': st.number_input('% gain net PV', value=1.0),
    'D69': st.number_input('Montant net imposable salaire', value=0)
}

results = simulateur_management_package(params)
st.write('Résultats', results)
