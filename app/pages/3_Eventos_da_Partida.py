import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Eventos da Partida",
    page_icon="⚽",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("⚽ Eventos da Partida")

st.write(
    "Consulte eventos específicos de uma partida "
    "utilizando filtros."
)

st.divider()

id_partida = st.number_input(
    "ID da partida",
    min_value=1,
    value=3869685,
    step=1
)

tipo_evento = st.selectbox(
    "Tipo de evento",
    ["todos", "gols", "cartoes", "passes", "finalizacoes"],
    format_func=lambda x: {
        "todos": "Todos os eventos",
        "gols": "Gols",
        "cartoes": "Cartões",
        "passes": "Passes",
        "finalizacoes": "Finalizações"
    }[x]
)

periodo = st.selectbox(
    "Período da partida",
    [0, 1, 2],
    format_func=lambda x: {
        0: "Partida inteira",
        1: "Primeiro tempo",
        2: "Segundo tempo"
    }[x]
)

if st.button("Consultar eventos"):

    with st.spinner("Buscando eventos..."):

        try:
            resposta = requests.post(
                f"{API_URL}/matches/events",
                json={
                    "id_partida": int(id_partida),
                    "tipo_evento": tipo_evento,
                    "periodo": periodo
                },
                timeout=180
            )

            if resposta.status_code == 200:

                resultado = resposta.json()

                st.success("Eventos encontrados!")

                st.metric(
                    "Quantidade de eventos",
                    resultado["quantidade"]
                )

                dados = pd.DataFrame(resultado["eventos"])

                if not dados.empty:
                    st.subheader("📋 Eventos encontrados")
                    st.dataframe(dados, use_container_width=True)
                else:
                    st.info("Nenhum evento encontrado.")

            else:
                st.error(f"Erro: {resposta.text}")

        except requests.exceptions.ConnectionError:
            st.error(
                "Não foi possível conectar à API. "
                "Verifique se o FastAPI está funcionando."
            )

        except requests.exceptions.RequestException as erro:
            st.error(f"Erro na requisição: {erro}")
