import streamlit as st
import requests

st.set_page_config(
    page_title="Resumo da Partida",
    page_icon="⚽",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("⚽ Resumo da Partida")

st.write(
    "Informe o ID de uma partida para gerar "
    "um resumo utilizando inteligência artificial."
)

st.divider()

id_partida = st.number_input(
    "ID da partida",
    min_value=1,
    value=3869685,
    step=1
)

estilo = st.selectbox(
    "Escolha o estilo da narração",
    ["formal", "engracado", "tecnico"],
    format_func=lambda x: {
        "formal": "Formal",
        "engracado": "Engraçado",
        "tecnico": "Técnico"
    }[x]
)


if st.button("Gerar resumo"):

    with st.spinner("Gerando resumo da partida..."):

        try:
            resposta = requests.post(
                f"{API_URL}/matches/summary",
                json={
                    "id_partida": int(id_partida),
                    'estilo': estilo
                },
                timeout=180
            )

            if resposta.status_code == 200:

                resultado = resposta.json()

                st.success("Resumo gerado com sucesso!")

                st.markdown(resultado["resumo"])

            else:
                st.error(f"Erro: {resposta.text}")

        except requests.exceptions.ConnectionError:
            st.error(
                "Não foi possível conectar à API. "
                "Verifique se o FastAPI está funcionando."
            )

        except requests.exceptions.RequestException as erro:
            st.error(f"Erro na requisição: {erro}")
