
import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Comparação de Jogadores",
    page_icon="⚽",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("⚽ Comparação de Jogadores")

st.write(
    "Compare o desempenho de dois jogadores "
    "em uma mesma partida."
)

st.divider()

id_partida = st.number_input(
    "ID da partida",
    min_value=1,
    value=3869685,
    step=1
)

jogador1 = st.text_input(
    "Primeiro jogador",
    placeholder="Exemplo: Lionel Messi"
)

jogador2 = st.text_input(
    "Segundo jogador",
    placeholder="Exemplo: Kylian Mbappé"
)

if st.button("Comparar jogadores"):

    if not jogador1.strip() or not jogador2.strip():
        st.warning("Digite o nome dos dois jogadores.")

    elif jogador1.strip().lower() == jogador2.strip().lower():
        st.warning("Informe dois jogadores diferentes.")

    else:

        with st.spinner("Comparando jogadores..."):

            try:

                resposta = requests.post(
                    f"{API_URL}/players/compare",
                    json={
                        "id_partida": int(id_partida),
                        "jogador1": jogador1,
                        "jogador2": jogador2
                    },
                    timeout=180
                )

                if resposta.status_code == 200:

                    resultado = resposta.json()

                    primeiro = resultado["jogador1"]
                    segundo = resultado["jogador2"]

                    st.success("Comparação realizada!")

                    st.subheader("📊 Resultado da comparação")

                    dados = pd.DataFrame({
                        primeiro["jogador"]: [
                            primeiro["passes"],
                            primeiro["finalizacoes"],
                            primeiro["desarmes"]
                        ],
                        segundo["jogador"]: [
                            segundo["passes"],
                            segundo["finalizacoes"],
                            segundo["desarmes"]
                        ]
                    }, index=[
                        "Passes",
                        "Finalizações",
                        "Desarmes"
                    ])

                    st.dataframe(
                        dados,
                        use_container_width=True
                    )

                    st.subheader("📈 Gráfico comparativo")

                    st.bar_chart(dados)

                    st.subheader("⏱️ Minutos jogados")

                    st.write(
                        f'{primeiro["jogador"]}: '
                        f'{primeiro["minutos_jogados"]} minutos'
                    )

                    st.write(
                        f'{segundo["jogador"]}: '
                        f'{segundo["minutos_jogados"]} minutos'
                    )

                else:
                    st.error(f"Erro: {resposta.text}")

            except requests.exceptions.ConnectionError:
                st.error(
                    "Não foi possível conectar à API. "
                    "Verifique se o FastAPI está funcionando."
                )

            except requests.exceptions.RequestException as erro:
                st.error(f"Erro na requisição: {erro}")
