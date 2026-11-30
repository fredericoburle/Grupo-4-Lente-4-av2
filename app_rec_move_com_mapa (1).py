from uuid import uuid4

import streamlit as st
import pandas as pd

import regras as R
from trajetos import ETAPAS

st.set_page_config(page_title="Rec Move", page_icon="🚌", layout="wide")
st.markdown("""
<style>
.block-container {max-width: 1040px; padding-top: 2.4rem;}
.hero {padding: clamp(1.4rem, 4vw, 3rem); border-radius: 24px;
       background: linear-gradient(120deg, #0e2d29, #17694f);
       color: #ddf4ea; margin-bottom: 1.5rem;}
.hero h1 {color: white; font-size: clamp(2.4rem, 6vw, 4rem); padding: 0;}
.hero p {margin-bottom: 0; font-size: 1.05rem;}
.hero .project {color: #b5e8d2; font-weight: 700;}
div[data-testid="stVerticalBlockBorderWrapper"] {background: #fff; border-radius: 16px;}
div[data-testid="stMetricValue"] {font-size: 1.35rem;}
</style>
<div class="hero">
    <div class="project">Projeto Lentes · Grupo 4</div>
    <h1>Rec Move</h1>
    <p>Planeje seu trajeto e compare opções de mobilidade no Recife.</p>
</div>
""", unsafe_allow_html=True)

NOMES = {local["id"]: local["nome"] for local in R.LOCAIS}

# Coordenadas aproximadas dos pontos de referência do protótipo.
# Elas servem apenas para visualização; não representam GPS ou rotas em tempo real.
COORDENADAS = {
    "boa-viagem": (-8.1260, -34.9010),
    "recife-antigo": (-8.0632, -34.8711),
    "centro": (-8.0638, -34.8780),
    "derby": (-8.0555, -34.9000),
}

def mostrar_mapa():
    pontos = []
    for local_id, nome in NOMES.items():
        lat, lon = COORDENADAS[local_id]
        pontos.append({"local": nome, "lat": lat, "lon": lon})

    st.subheader("Mapa de referência do Recife")
    st.caption(
        "Pontos aproximados dos locais cadastrados no protótipo. "
        "As rotas, tarifas e estimativas continuam sendo dados fictícios."
    )
    mapa = pd.DataFrame(pontos)
    st.map(mapa, latitude="lat", longitude="lon", size=120, zoom=11)

st.caption("Protótipo acadêmico · Rotas, veículos, tempos, tarifas e pagamentos simulados.")
estado = st.session_state


def mostrar_rota(rota, detalhar=False):
    custo, tempo, lotacao = st.columns(3)
    custo.metric("Tarifa", R.formatar_moeda(rota["custo_centavos"]))
    tempo.metric("Tempo estimado", R.formatar_tempo(rota["tempo_min"]))
    lotacao.metric("Lotação", R.ROTULOS_LOTACAO[rota["lotacao"]])

    def mostrar_etapas():
        for veiculo, caminho, minutos in ETAPAS[rota["id"]]:
            st.markdown(f"**{veiculo} · {R.formatar_tempo(minutos)}**  \n{caminho}")

    if detalhar:
        mostrar_etapas()
    else:
        with st.expander("Ver trajeto e veículos"):
            mostrar_etapas()


def planejar():
    st.header("Planeje seu deslocamento")
    mostrar_mapa()
    with st.form("busca"):
        esquerda, direita = st.columns(2)
        origem_inicial, destino_inicial = estado.get("pontos", ("boa-viagem", "recife-antigo"))
        opcoes = list(NOMES)
        estado.setdefault("campo_origem", origem_inicial)
        estado.setdefault("campo_destino", destino_inicial)
        origem = esquerda.selectbox("Origem", opcoes, format_func=NOMES.get, key="campo_origem")
        destino = direita.selectbox("Destino", opcoes, format_func=NOMES.get, key="campo_destino")
        buscar = st.form_submit_button("Consultar rotas", type="primary")
    if buscar:
        estado.pontos = (origem, destino)
        estado.consulta = R.consultar_rotas(origem, destino)
        estado.pop("rota_id", None)

    consulta = estado.get("consulta")
    if not consulta:
        return
    if not consulta["ok"]:
        st.error(consulta["mensagem"])
        return
    if not consulta["rotas"]:
        st.warning(consulta["mensagem"])
        st.caption("Neste protótipo, há alternativas entre Boa Viagem e Recife Antigo, nos dois sentidos.")
        return

    partida, chegada = estado.pontos
    st.subheader(f"{NOMES[partida]} → {NOMES[chegada]}")
    criterios = {"Ordem cadastrada": "padrao", "Menor custo": "custo", "Menor tempo": "tempo"}
    criterio = st.selectbox("Ordenar alternativas", list(criterios))
    rotas = R.ordenar_rotas(consulta["rotas"], criterios[criterio])
    st.caption(f"{len(rotas)} alternativas disponíveis")
    for rota in rotas:
        with st.container(border=True):
            st.markdown(f"### {rota['modal']}")
            mostrar_rota(rota)
            if st.button("Revisar esta rota", key=f"selecionar_{rota['id']}"):
                estado.rota_id = rota["id"]
                st.rerun()


def mostrar_resumo(rota):
    with st.container(border=True):
        st.subheader(f"{NOMES[rota['origem']]} → {NOMES[rota['destino']]}")
        st.markdown(f"**{rota['modal']}**")
        mostrar_rota(rota, detalhar=True)


def revisar(rota):
    st.header("Revise seu trajeto")
    mostrar_resumo(rota)
    voltar, confirmar = st.columns(2)
    if voltar.button("Voltar às alternativas"):
        estado.pop("rota_id", None)
        st.rerun()
    if confirmar.button("Confirmar rota e ir para pagamento", type="primary"):
        estado.etapa = "pagamento"
        st.rerun()


def pagar(rota):
    st.header("Pagamento via Pix")
    with st.container(border=True):
        st.write(f"**{NOMES[rota['origem']]} → {NOMES[rota['destino']]}** · {rota['modal']}")
        st.metric("Total", R.formatar_moeda(rota["custo_centavos"]))
        st.caption("Simulação acadêmica. Nenhuma cobrança é gerada.")
        if st.button("Simular pagamento via Pix", type="primary"):
            estado.comprovante = uuid4().hex[:8].upper()
            estado.etapa = "concluido"
            st.rerun()
    if st.button("Voltar à revisão"):
        estado.etapa = "consulta"
        st.rerun()


def concluir(rota):
    st.header("Pagamento via Pix simulado concluído")
    comprovante = estado.comprovante
    st.success(f"Confirmação da simulação · {comprovante}")
    mostrar_resumo(rota)
    if st.button("Planejar novo trajeto", type="primary"):
        for chave in ("consulta", "rota_id", "etapa", "comprovante"):
            estado.pop(chave, None)
        st.rerun()


escolha = R.escolher_rota(estado.get("consulta", {}).get("rotas", []), estado.get("rota_id"))
if not escolha["ok"]:
    planejar()
else:
    tela = {"pagamento": pagar, "concluido": concluir}.get(estado.get("etapa"), revisar)
    tela(escolha["rota"])
