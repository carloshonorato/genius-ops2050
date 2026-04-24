import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="GENIUS OPS 2050",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 GENIUS OPS 2050")
st.subheader("Simulador de Cenários para a Mandala do Observatório Permanente da Saúde")

st.markdown("""
Este MVP transforma os módulos **GENIUS** em uma resultante estratégica, gerando um cenário narrativo
e uma trajetória de backcasting até 2050.
""")

st.divider()

MODULES = {
    "G": "Governança",
    "E": "Economia",
    "N": "Necessidades",
    "I": "Inovação",
    "U": "Usuário",
    "S": "Sistema"
}

st.sidebar.header("Parâmetros GENIUS")
st.sidebar.markdown("Score: -1 deteriora, 0 neutro, +1 melhora.")

scores = {}
forces = {}
weighted = {}

for key, name in MODULES.items():
    st.sidebar.markdown(f"### {key} — {name}")
    scores[key] = st.sidebar.slider(
        f"Score {name}",
        min_value=-1,
        max_value=1,
        value=0,
        step=1,
        key=f"score_{key}"
    )
    forces[key] = st.sidebar.slider(
        f"Intensidade {name}",
        min_value=1,
        max_value=3,
        value=2,
        step=1,
        key=f"force_{key}"
    )
    weighted[key] = scores[key] * forces[key]

total = sum(weighted.values())

def classify_scenario(total):
    if total >= 8:
        return {
            "title": "Renascimento Coordenado da Saúde",
            "type": "Cenário Otimista",
            "summary": "O sistema brasileiro de saúde avança por coordenação institucional, inovação aplicada e maior sustentabilidade econômica.",
            "logic": "A governança consegue alinhar setor público, saúde suplementar, indústria, reguladores e prestadores. A inovação deixa de ser vitrine e vira produtividade.",
            "risk": "Excesso de otimismo regulatório: prometer transformação sem capacidade real de execução.",
            "decision": "Criar mecanismos permanentes de coordenação, avaliação tecnológica, financiamento sustentável e metas de acesso.",
            "color_label": "positivo"
        }
    elif total >= 2:
        return {
            "title": "Avanço Seletivo e Desigual",
            "type": "Cenário Intermediário Positivo",
            "summary": "O sistema melhora em alguns pontos, mas preserva desigualdades estruturais e gargalos de acesso.",
            "logic": "Inovação e alguns ajustes de governança produzem ganhos localizados, mas a fragmentação institucional impede transformação sistêmica.",
            "risk": "Criar ilhas de excelência cercadas por um oceano de baixa coordenação.",
            "decision": "Priorizar interoperabilidade, compras inteligentes, modelos de pagamento e escalabilidade das boas práticas.",
            "color_label": "parcialmente positivo"
        }
    elif total >= -1:
        return {
            "title": "Sistema em Disputa",
            "type": "Cenário Incerto",
            "summary": "O futuro permanece aberto. Nenhuma força domina claramente a trajetória do sistema.",
            "logic": "Há sinais positivos e negativos simultâneos. O sistema pode caminhar para coordenação ou deterioração, dependendo das escolhas até 2030.",
            "risk": "A indecisão virar estratégia involuntária. E isso costuma sair caro.",
            "decision": "Definir agenda mínima de consenso: acesso, financiamento, dados, regulação e incorporação tecnológica.",
            "color_label": "incerto"
        }
    elif total >= -7:
        return {
            "title": "Sobrevivência com Deterioração",
            "type": "Cenário Intermediário Negativo",
            "summary": "O sistema continua funcionando, mas com queda gradual de qualidade, acesso e previsibilidade.",
            "logic": "A pressão de demanda cresce mais rápido que a capacidade institucional de resposta. A saúde vira um sistema reativo, judicializado e caro.",
            "risk": "Normalizar a deterioração como se fosse estabilidade. É o tipo de desastre que usa crachá.",
            "decision": "Atacar gargalos de financiamento, judicialização, produtividade assistencial e regulação da tecnologia.",
            "color_label": "negativo controlado"
        }
    else:
        return {
            "title": "Fragmentação Crítica do Sistema",
            "type": "Cenário Pessimista",
            "summary": "O sistema entra em forte fragmentação, com perda de acesso, aumento de custos e baixa capacidade de coordenação.",
            "logic": "Governança fraca, restrição fiscal, pressão demográfica e baixa integração produzem deterioração cumulativa.",
            "risk": "Consolidar um sistema dual: alta tecnologia para poucos e espera estrutural para muitos.",
            "decision": "Reforma urgente da governança, financiamento, dados, regulação e pactuação público-privada.",
            "color_label": "crítico"
        }

scenario = classify_scenario(total)

col1, col2, col3 = st.columns(3)
col1.metric("Resultante GENIUS", total)
col2.metric("Cenário", scenario["type"])
col3.metric("Direção", scenario["color_label"].upper())

st.divider()

left, right = st.columns([1.1, 1])

with left:
    st.header(f"{scenario['type']}: {scenario['title']}")
    st.write(scenario["summary"])

    st.markdown("### Lógica do cenário")
    st.write(scenario["logic"])

    st.markdown("### Risco central")
    st.warning(scenario["risk"])

    st.markdown("### Decisão estratégica")
    st.success(scenario["decision"])

with right:
    st.header("Composição da Mandala")
    df = pd.DataFrame({
        "Módulo": [f"{k} — {MODULES[k]}" for k in MODULES],
        "Score": [scores[k] for k in MODULES],
        "Intensidade": [forces[k] for k in MODULES],
        "Resultado": [weighted[k] for k in MODULES]
    })
    st.dataframe(df, use_container_width=True)

    fig, ax = plt.subplots()
    ax.bar(df["Módulo"], df["Resultado"])
    ax.axhline(0)
    ax.set_ylabel("Resultado ponderado")
    ax.set_title("Força relativa por módulo GENIUS")
    plt.xticks(rotation=35, ha="right")
    st.pyplot(fig)

st.divider()

st.header("Backcasting OPS 2050")

years = [2026, 2030, 2034, 2038, 2042, 2046, 2050]

trajectory_templates = {
    "Cenário Otimista": [
        "Diagnóstico do presente e pactuação da agenda crítica.",
        "Primeiros ganhos de coordenação, dados e acesso.",
        "Reconfiguração institucional com financiamento mais previsível.",
        "Aceleração da inovação aplicada e da produtividade assistencial.",
        "Maturidade intermediária: ganhos de acesso e qualidade ficam visíveis.",
        "Consolidação de governança e integração sistêmica.",
        "Sistema mais coordenado, sustentável e tecnologicamente incorporador."
    ],
    "Cenário Intermediário Positivo": [
        "Diagnóstico do presente e definição parcial da agenda.",
        "Avanços localizados em tecnologia, acesso e gestão.",
        "Reconfiguração desigual: alguns polos avançam, outros ficam para trás.",
        "Aceleração seletiva, com ilhas de excelência.",
        "Maturidade parcial, ainda com desigualdade regional e setorial.",
        "Consolidação de boas práticas, mas sem universalização plena.",
        "Sistema melhor que o atual, porém ainda fragmentado."
    ],
    "Cenário Incerto": [
        "Diagnóstico do presente sem consenso pleno sobre prioridades.",
        "Primeira inflexão ainda aberta: coordenação ou paralisia.",
        "Disputa institucional entre agendas concorrentes.",
        "Ponto crítico: aceleração reformista ou deterioração gradual.",
        "Maturidade indefinida, com resultados heterogêneos.",
        "Consolidação parcial, dependente das decisões acumuladas.",
        "Futuro ambíguo: sistema pode estabilizar ou piorar."
    ],
    "Cenário Intermediário Negativo": [
        "Diagnóstico do presente com baixa capacidade de resposta.",
        "Crescem custos, filas, judicialização e pressão fiscal.",
        "Reconfiguração defensiva, mais reativa do que estratégica.",
        "Aceleração da deterioração em acesso e previsibilidade.",
        "Maturidade negativa: gargalos viram normalidade institucional.",
        "Consolidação de um sistema funcional, porém pior.",
        "Sistema sobrevive, mas com qualidade e equidade reduzidas."
    ],
    "Cenário Pessimista": [
        "Diagnóstico do presente ignorado ou politicamente capturado.",
        "Primeira inflexão negativa: custo cresce e coordenação cai.",
        "Fragmentação institucional e perda de capacidade regulatória.",
        "Ruptura parcial: acesso, financiamento e confiança entram em crise.",
        "Maturidade crítica: sistema dual se torna dominante.",
        "Consolidação da exclusão e da imprevisibilidade.",
        "Sistema fragmentado, caro e socialmente regressivo."
    ]
}

timeline = pd.DataFrame({
    "Ano": years,
    "Marco": trajectory_templates[scenario["type"]]
})

st.table(timeline)

fig2, ax2 = plt.subplots()
# Curva simples ilustrativa: começa em 0 e caminha até a resultante total.
values = [round((i / (len(years)-1)) * total, 2) for i in range(len(years))]
ax2.plot(years, values, marker="o")
ax2.axhline(0)
ax2.set_title("Trajetória ilustrativa da resultante GENIUS")
ax2.set_xlabel("Ano")
ax2.set_ylabel("Resultante acumulada")
st.pyplot(fig2)

st.divider()

st.caption("MVP conceitual. A próxima versão pode incluir pesos diferentes por módulo, funções temporais não lineares, banco de dados de artefatos e navegação visual em mandala.")
