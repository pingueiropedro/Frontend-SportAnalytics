import pandas as pd 
import streamlit as st
import requests

st.set_page_config(
    page_title="Perfil do Jogador",
    page_icon="👤",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("👤 Perfil do Jogador")

st.write(
    "Consulte as estatísticas individuais de um jogador "
    "em determinada partida."
)

st.divider()

id_partida = st.number_input(
    "ID da partida",
    min_value=1,
    value=3869685,
    step=1
)

nome_jogador = st.text_input(
    "Nome do jogador",
    placeholder="Exemplo: Lionel Messi"
)

if st.button("Consultar jogador"):

    if not nome_jogador.strip():

        st.warning("Digite o nome de um jogador.")

    else:

        with st.spinner("Buscando estatísticas..."):

            try:
                resposta = requests.post(
                    f"{API_URL}/players/profile",
                    json={
                        "id_partida": int(id_partida),
                        "nome_jogador": nome_jogador
                    },
                    timeout=180
                )

                if resposta.status_code == 200:

                    resultado = resposta.json()

                    if isinstance(resultado, dict):

                        st.success("Jogador encontrado!")

                        st.subheader(resultado["jogador"])

                        st.metric(
                            "Passes",
                            resultado["passes"]
                        )

                        st.metric(
                            "Finalizações",
                            resultado["finalizacoes"]
                        )

                        st.metric(
                            "Desarmes",
                            resultado["desarmes"]
                        )

                        st.metric(
                            "Minutos jogados",
                            resultado["minutos_jogados"]
                        )
                        st.divider()
                        st.subheader("📊 Estatísticas do jogador")

                        dados = pd.DataFrame({
                            "Estatística": [
                                "Passes",
                                "Finalizações",
                                "Desarmes"
                            ],
                            "Quantidade": [
                                resultado["passes"],
                                resultado["finalizacoes"],
                                resultado["desarmes"]
                            ]
                        })

                        dados = dados.set_index("Estatística")

                        st.bar_chart(dados)

                    else:
                        st.warning(str(resultado))

                else:
                    st.error(f"Erro: {resposta.text}")

            except requests.exceptions.ConnectionError:
                st.error(
                    "Não foi possível conectar à API. "
                    "Verifique se o FastAPI está funcionando."
                )

            except requests.exceptions.RequestException as erro:
                st.error(f"Erro na requisição: {erro}")
