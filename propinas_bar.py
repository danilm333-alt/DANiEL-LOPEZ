import streamlit as st

st.set_page_config(page_title="Reparto de Propinas", page_icon="💶")
st.title("💶 Reparto de Propinas")

propi = st.number_input("¿Cuánta propina hay que repartir? (€):", min_value=0.0, step=1.0)
gent = st.number_input("¿Cuánta gente hay trabajando?:", min_value=1, step=1, value=2)

dicc_treballadors = {}

for x in range(int(gent)):
    col1, col2 = st.columns(2)
    with col1:
        trabajador = st.text_input(f"Nombre trabajador {x+1}:", key=f"nom_{x}")
    with col2:
        horas = st.number_input("Horas semanales:", min_value=0.0, step=0.5, key=f"hor_{x}")
    if trabajador:
        dicc_treballadors[trabajador] = horas

if st.button("Calcular reparto", type="primary"):
    total_horas = sum(dicc_treballadors.values())
    if total_horas > 0:
        valor_hora = propi / total_horas
        st.subheader("Resultados:")
        for trabajador, horas in dicc_treballadors.items():
            propi_calculada = round(valor_hora * horas, 2)
            st.success(f"A **{trabajador}** le tocan **{propi_calculada} €**")
    else:
        st.error("Introduce al menos un trabajador con horas mayores a 0.")
