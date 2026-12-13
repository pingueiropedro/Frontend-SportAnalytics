
import streamlit as st

st.set_page_config(
    page_title="Sports AI",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Sports AI")

st.subheader("Análise de Futebol com Inteligência Artificial")

st.write(
    """
    Bem-vindo à plataforma de análise de futebol!

    Aqui você pode consultar partidas, gerar resumos
    com inteligência artificial e analisar o desempenho
    individual dos jogadores.
    """
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Resumo da Partida")
    st.write(
        "Gere resumos automáticos de partidas "
        "utilizando inteligência artificial."
    )

with col2:
    st.subheader("👤 Perfil do Jogador")
    st.write(
        "Consulte estatísticas como passes, "
        "finalizações, desarmes e minutos jogados."
    )

st.divider()

st.info(
    "Utilize o menu lateral para navegar entre as funcionalidades."
)