import math
import matplotlib.pyplot as plt
import streamlit as st

from algorithms.selos import minimo_selos
from algorithms.weighted_interval import weighted_interval_scheduling
from algorithms.subsequencia import longest_common_subsequence
from algorithms.bellman_ford import bellman_ford, reconstruir_caminho

st.set_page_config(
    page_title="Grupo 9 - Programação Dinâmica",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Trabalho de Programação Dinâmica — Grupo 9")
st.caption("Implementação interativa, análise de recorrência e visualização dos algoritmos de Programação Dinâmica.")

aba_selos, aba_intervalos, aba_lcs, aba_bf = st.tabs([
    "1. Problema dos Selos",
    "2. Weighted Interval Scheduling",
    "3. Subsequência Comum (LCS)",
    "4. Bellman-Ford",
])

# --- ABA 1: PROBLEMA DOS SELOS ---
with aba_selos:
    st.subheader("Problema dos Selos (Troco Mínimo)")
    with st.expander("📐 Formulação Matemática e Complexidade"):
        st.latex(r"DP[v] = \min_{s \in S,\; s \le v} (1 + DP[v - s]), \quad DP[0] = 0")
        st.markdown("- **Tempo:** $O(V \\cdot \vert{}S\vert{})$ | **Espaço:** $O(V)$")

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
    with st.expander("📐 Formulação Matemática e Complexidade"):
        st.latex(r"OPT(j) = \max\big(w_j + OPT(p(j)),\; OPT(j - 1)\big), \quad OPT(0) = 0")
        st.markdown("- **Tempo:** $O(n \\log n)$ (ordenação + busca binária) | **Espaço:** $O(n)$")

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

# --- ABA 3: LCS ---
with aba_lcs:
    st.subheader("Subsequência Comum Mais Longa (LCS)")
    with st.expander("📐 Formulação Matemática e Complexidade"):
        st.latex(r"DP[i][j] = \begin{cases} 1 + DP[i-1][j-1] & \text{se } X_i = Y_j \\ \max(DP[i-1][j],\; DP[i][j-1]) & \text{caso contrário} \end{cases}")
        st.markdown("- **Tempo:** $O(m \\cdot n)$ | **Espaço:** $O(m \\cdot n)$")

    col1, col2 = st.columns([1, 2])
    with col1:
        s1 = st.text_input("Primeira sequência:", "AGGTAB")
        s2 = st.text_input("Segunda sequência:", "GXTXAYB")
        executar_l = st.button("Encontrar LCS", type="primary")

    if executar_l:
        tam, subseq, dp_mat = longest_common_subsequence(s1, s2)
        with col2:
            st.success(f"**Tamanho da LCS:** {tam} | **Subsequência:** `{subseq}`")

            fig, ax = plt.subplots(figsize=(6, 4.5))
            im = ax.imshow(dp_mat, cmap="Blues")
            ax.set_xticks(range(len(s2) + 1))
            ax.set_yticks(range(len(s1) + 1))
            ax.set_xticklabels(["∅"] + list(s2))
            ax.set_yticklabels(["∅"] + list(s1))
            for i in range(len(s1) + 1):
                for j in range(len(s2) + 1):
                    ax.text(j, i, str(dp_mat[i][j]), ha="center", va="center", color="black")
            ax.set_title("Tabela de Programação Dinâmica (LCS)")
            fig.colorbar(im, ax=ax, shrink=0.75)
            st.pyplot(fig)
            plt.close(fig)

# --- ABA 4: BELLMAN-FORD ---
with aba_bf:
    st.subheader("Algoritmo de Bellman-Ford (Caminho Mínimo com Pesos Negativos)")
    with st.expander("📐 Formulação Matemática e Complexidade"):
        st.latex(r"d^{(k)}[v] = \min\Big(d^{(k-1)}[v],\; \min_{(u,v) \in E} \big(d^{(k-1)}[u] + w(u,v)\big)\Big)")
        st.markdown("- **Tempo:** $O(\vert{}V\vert{} \\cdot \vert{}E\vert{})$ | **Espaço:** $O(\vert{}V\vert{})$")

    col1, col2 = st.columns([1, 2])
    exemplo_arestas = (
        "A, B, -1\nA, C, 4\nB, C, 3\nB, D, 2\nB, E, 2\nD, B, 1\nD, C, 5\nE, D, -3"
    )
    with col1:
        vertices_str = st.text_input("Vértices (separados por vírgula):", "A, B, C, D, E")
        arestas_str = st.text_area("Arestas (origem, destino, peso):", value=exemplo_arestas, height=180)
        origem = st.text_input("Vértice de origem:", "A").strip()
        destino = st.text_input("Vértice de destino:", "D").strip()
        executar_b = st.button("Executar Bellman-Ford", type="primary")

    if executar_b:
        try:
            vertices = [v.strip() for v in vertices_str.split(",") if v.strip()]
            arestas = []
            for linha in arestas_str.strip().splitlines():
                if not linha.strip():
                    continue
                u, v, w = [p.strip() for p in linha.split(",")]
                arestas.append((u, v, int(w)))

            ciclo_neg, dist, pred = bellman_ford(vertices, arestas, origem)
            with col2:
                if ciclo_neg:
                    st.error("⚠️ Ciclo de peso negativo detectado! Não há solução finita.")
                else:
                    caminho = reconstruir_caminho(pred, origem, destino)
                    st.success(f"**Distâncias a partir de `{origem}`:** {dist}")
                    if caminho:
                        st.info(f"**Menor caminho `{origem}` → `{destino}`:** {' → '.join(caminho)} (Custo: {dist[destino]})")
                    else:
                        st.warning(f"Não existe caminho de `{origem}` até `{destino}`.")

                    n = len(vertices)
                    pos = {
                        v: (math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n))
                        for i, v in enumerate(vertices)
                    }
                    arestas_caminho = set(zip(caminho, caminho[1:]))

                    fig, ax = plt.subplots(figsize=(6, 5))
                    for u, v, w in arestas:
                        if u in pos and v in pos:
                            x1, y1 = pos[u]
                            x2, y2 = pos[v]
                            destaque = (u, v) in arestas_caminho
                            cor = "#e74c3c" if destaque else "#7f8c8d"
                            largura = 2.4 if destaque else 1.2
                            ax.annotate(
                                "",
                                xy=(x2, y2),
                                xytext=(x1, y1),
                                arrowprops=dict(arrowstyle="->", color=cor, lw=largura, shrinkA=16, shrinkB=16),
                            )
                            ax.text((x1 + x2) / 2, (y1 + y2) / 2, str(w), color=cor, fontweight="bold")

                    for v, (x, y) in pos.items():
                        ax.scatter(x, y, s=550, color="#2980b9", zorder=3)
                        ax.text(x, y, v, color="white", ha="center", va="center", fontweight="bold", zorder=4)

                    ax.set_title("Grafo Direcionado (Vermelho = Caminho Mínimo)")
                    ax.axis("off")
                    st.pyplot(fig)
                    plt.close(fig)
        except Exception as e:
            st.error(f"Erro ao executar Bellman-Ford: {e}")