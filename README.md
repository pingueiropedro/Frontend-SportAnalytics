# ⚽ Sports AI - Análise esportiva com Frontend e API

Projeto de análise de partidas e jogadores utilizando Python e Inteligência Artificial.

## Funcionalidades

- Resumo automático de partidas com IA.
- Perfil estatístico de jogadores.
- Consulta de eventos: gols, cartões, passes e finalizações.
- Comparação entre jogadores.
- Agente inteligente para consultas sobre futebol.
- Interface interativa com Streamlit.

## Tecnologias

- Python
- StatsBombPy
- Pandas
- FastAPI
- Streamlit
- LangChain
- Groq
- Pydantic

## Como executar

**1. Clone o repositório**

```bash
git clone https://github.com/pingueiropedro/Frontend-SportAnalytics.git
cd Frontend-SportAnalytics
```

**2. Crie o ambiente virtual**

```bash
python -m venv .venv
```

**3. Instale as dependências**

```bash
pip install -r requirements.txt
```

**4. Configure a chave da Groq**

Crie um arquivo `.env` na raiz do projeto:

```env
GROQ_API_KEY=sua_chave_aqui
```

**5. Execute a API**

```bash
python -m uvicorn app.requisitions.api:app --reload
```

**6. Execute o Streamlit** (em outro terminal):

```bash
streamlit run app/interface.py
```

**7. Execute o agente** (opcional):

```bash
python -m app.agente.agente
```

## Autor

Pedro — [GitHub](https://github.com/pingueiropedro)