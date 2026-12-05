import matplotlib.pyplot as plt
import streamlit as st

from algorithms.selos import minimo_selos
from algorithms.weighted_interval import weighted_interval_scheduling

st.set_page_config(
    page_title="Grupo 9 - Programação Dinâmica",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Trabalho de Programação Dinâmica — Grupo 9")
st.caption("Implementação interativa e visualização dos algoritmos clássicos de Programação Dinâmica.")

aba_selos, aba_intervalos, aba_lcs, aba_bf = st.tabs([
    "1. Problema dos Selos",
    "2. Weighted Interval Scheduling",
    "3. Subsequência Comum (LCS)",
    "4. Bellman-Ford",
])

# --- ABA 1: PROBLEMA DOS SELOS ---
with aba_selos:
    st.subheader("Problema dos Selos (Troco Mínimo)")
    col1, col2 = st.columns([1, 2])

    with col1:
        selos_str = st.text_input("Valores dos selos (separados por vírgula):", "1, 3, 4, 5")
        alvo = st.number_input("Valor alvo:", min_value=0, max_value=500, value=7, step=1)
        executar_s = st.button("Calcular Selos", type="primary")

    if executar_s:
        try:
            selos = sorted({int(x.strip()) for x in selos_str.split(",") if x.strip()})
            if not selos or any(s <= 0 for s in selos):
                st.error("Informe apenas valores inteiros positivos para os selos.")
            else:
                qtd, usados = minimo_selos(selos, int(alvo))
                with col2:
                    if qtd is None:
                        st.warning(f"Não é possível formar o valor {alvo} com os selos {selos}.")
                    else:
                        st.success(f"**Mínimo de selos:** {qtd} | **Combinação escolhida:** {usados}")

                        valores_x = list(range(int(alvo) + 1))
                        qtds_y = [minimo_selos(selos, v)[0] or 0 for v in valores_x]

                        fig, ax = plt.subplots(figsize=(7, 3.5))
                        cores = ["#2ecc71" if v == alvo else "#3498db" for v in valores_x]
                        ax.bar(valores_x, qtds_y, color=cores)
                        ax.set_title("Subproblemas DP: Mínimo de Selos por Valor")
                        ax.set_xlabel("Valor")
                        ax.set_ylabel("Qtd. Mínima de Selos")
                        ax.grid(axis="y", linestyle="--", alpha=0.4)
                        st.pyplot(fig)
                        plt.close(fig)
        except ValueError:
            st.error("Entrada inválida. Digite números inteiros separados por vírgula.")

# --- ABA 2: WEIGHTED INTERVAL SCHEDULING ---
with aba_intervalos:
    st.subheader("Weighted Interval Scheduling (Agendamento Ponderado)")
    col1, col2 = st.columns([1, 2])

    exemplo_intervalos = "1, 3, 5\n2, 5, 6\n4, 6, 5\n6, 7, 4\n5, 8, 11\n7, 9, 2"
    with col1:
        texto_int = st.text_area(
            "Intervalos (uma linha por tarefa: inicio, fim, peso):",
            value=exemplo_intervalos,
            height=180,
        )
        executar_i = st.button("Otimizar Agendamento", type="primary")

    if executar_i:
        try:
            intervalos = []
            for linha in texto_int.strip().splitlines():
                if not linha.strip():
                    continue
                ini, fim, peso = [int(p.strip()) for p in linha.split(",")]
                if fim <= ini:
                    raise ValueError("O tempo de término deve ser maior que o início.")
                intervalos.append((ini, fim, peso))

            peso_max, escolhidos = weighted_interval_scheduling(intervalos)
            with col2:
                st.success(f"**Peso Máximo Total:** {peso_max} | **Selecionados:** {escolhidos}")

                fig, ax = plt.subplots(figsize=(8, 4))
                escolhidos_set = set(escolhidos)
                for idx, (ini, fim, peso) in enumerate(intervalos):
                    selecionado = (ini, fim, peso) in escolhidos_set
                    cor = "#2ecc71" if selecionado else "#95a5a6"
                    ax.barh(idx, fim - ini, left=ini, height=0.55, color=cor, edgecolor="black")
                    ax.text(
                        ini + (fim - ini) / 2,
                        idx,
                        f"P={peso}",
                        va="center",
                        ha="center",
                        color="white" if selecionado else "black",
                        fontweight="bold",
                    )
                ax.set_yticks(range(len(intervalos)))
                ax.set_yticklabels([f"I{i+1} [{a},{b}]" for i, (a, b, _) in enumerate(intervalos)])
                ax.set_xlabel("Tempo")
                ax.set_title("Cronograma de Intervalos (Verde = Selecionados)")
                ax.grid(axis="x", linestyle="--", alpha=0.4)
                st.pyplot(fig)
                plt.close(fig)
        except Exception as e:
            st.error(f"Erro ao processar intervalos: {e}")

with aba_lcs:
    st.info("Visualização da Subsequência Comum Mais Longa em desenvolvimento.")

with aba_bf:
    st.info("Visualização do algoritmo de Bellman-Ford em desenvolvimento.")