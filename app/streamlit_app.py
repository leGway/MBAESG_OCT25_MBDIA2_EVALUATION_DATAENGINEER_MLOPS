import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session
from snowflake.ml.registry import Registry

# 1. Configuration
st.set_page_config(
    layout="wide", 
    page_title="Système d'Expertise Immobilière", 
    page_icon=" "
)

st.markdown("""
    <style>
    .report-card { 
        padding: 20px; 
        border: 1px solid #3d3d3d; /* Bordure discrète au lieu du bloc blanc */
        border-radius: 8px;
        background-color: rgba(255, 255, 255, 0.05); /* Fond très légèrement clair pour le relief */
    }
    .price-display { 
        font-size: 42px; 
        font-weight: 800; 
        color: #2ECC71; /* Vert Émeraude pour le montant */
        margin: 0;
    }
    .currency {
        font-size: 24px;
        color: #2ECC71;
    }
    </style>
    """, unsafe_allow_html=True)

# --- BARRE LATÉRALE ---
with st.sidebar:
    st.title("Administration")
    st.info("**Statut :** Connecté à Snowflake")
    st.write("**Modèle :** `HOUSE_PRICE_PREDICTOR`")
    st.write("**Version :** `V1.0` (Production)")
    st.divider()
    st.caption("Dernière mise à jour : 03/04/2026")

# --- TITRE ---
st.title("Simulateur de Valeur Foncière")
st.caption("Analyse prédictive basée sur l'algorithme RandomForest de Snowflake.")

st.divider()

# --- FORMULAIRE ---
with st.form("estimation_form"):
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write("**Structure**")
        area = st.number_input("Surface (m²)", 50, 500, 150)
        stories = st.selectbox("Nombre d'étages", [1, 2, 3, 4], index=0)
        
    with col2:
        st.write("**Aménagements**")
        rooms = st.slider("Chambres", 1, 6, 3)
        parking = st.number_input("Stationnement", 0, 4, 1)

    with col3:
        st.write("**Options & État**")
        airco = st.checkbox("Climatisation réversible")
        furnish = st.selectbox("Statut Mobilier", ["Non meublé", "Semi-meublé", "Meublé"], index=1)

    submit_button = st.form_submit_button("ÉVALUER LE BIEN", use_container_width=True)

# --- RÉSULTATS ---
if submit_button:
    with st.spinner("Analyse du dossier..."):
        
        airco_val = 1 if airco else 0
        mapping_meubles = {"Non meublé": 0, "Semi-meublé": 1, "Meublé": 2}
        
        data = pd.DataFrame([{
            "AREA": area, "BEDROOMS": rooms, "BATHROOMS": 2, "STORIES": stories,
            "MAINROAD": 1, "GUESTROOM": 0, "BASEMENT": 1, "HOTWATERHEATING": 0,
            "AIRCONDITIONING": airco_val, "PARKING": parking, "PREFAREA": 1,
            "FURNISHINGSTATUS": mapping_meubles[furnish],
            "PRICE": 0 
        }])

        try:
            session = get_active_session()
            registry = Registry(session=session, database_name="HOUSE_PRICING_DB", schema_name="ML_WORKSPACE")
            model = registry.get_model("HOUSE_PRICE_PREDICTOR").version("V1")
            
            snow_df = session.create_dataframe(data)
            prediction = model.run(snow_df, function_name="predict")
            prix_estime = prediction.collect()[0]['PREDICTED_PRICE']
            
            st.divider()
            res_col1, res_col2 = st.columns([2, 1])
            
            with res_col1:
                # Affichage du cadre propre sans la "barre blanche"
                st.markdown(f"""
                    <div class="report-card">
                        <span style="color: #888888;">Rapport d'estimation</span><br>
                        <span class="price-display">{prix_estime:,.0f} <span class="currency">€</span></span>
                        <p style="color: #666666; font-size: 14px; margin-top: 10px;">
                            Valeur vénale estimée basée sur les caractéristiques fournies.
                        </p>
                    </div>
                """, unsafe_allow_html=True)
                
            with res_col2:
                st.write("**Synthèse des inputs**")
                recap = {
                    "Surface": f"{area} m²",
                    "Chambres": rooms,
                    "Étages": stories,
                    "Climatisation": "Activée" if airco else "Aucune"
                }
                st.table(pd.Series(recap, name="Audit"))

        except Exception as e:
            st.error(f"Incident technique : {str(e)}")