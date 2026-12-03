from typing import Dict, List, Optional, Tuple

# Aresta direcionada: (origem, destino, peso)
Aresta = Tuple[str, str, int]


def bellman_ford(
    vertices: List[str],
    arestas: List[Aresta],
    origem: str,
) -> Tuple[bool, Dict[str, float], Dict[str, Optional[str]]]:
    """
    Calcula o caminho mínimo a partir de um vértice de origem usando Bellman-Ford.
    Retorna: (tem_ciclo_negativo, distancias, predecessores).
    """
    if origem not in vertices:
        raise ValueError(f"O vértice de origem '{origem}' não pertence ao grafo.")

    distancias: Dict[str, float] = {v: float("inf") for v in vertices}
    predecessores: Dict[str, Optional[str]] = {v: None for v in vertices}
    distancias[origem] = 0

    for _ in range(len(vertices) - 1):
        atualizou = False
        for u, v, peso in arestas:
            if distancias[u] != float("inf") and distancias[u] + peso < distancias[v]:
                distancias[v] = distancias[u] + peso
                predecessores[v] = u
                atualizou = True
        if not atualizou:
            break

    # Verificação de ciclo de peso negativo acessível a partir da origem
    for u, v, peso in arestas:
        if distancias[u] != float("inf") and distancias[u] + peso < distancias[v]:
            return True, distancias, predecessores

    return False, distancias, predecessores


def reconstruir_caminho(
    predecessores: Dict[str, Optional[str]],
    origem: str,
    destino: str,
) -> List[str]:
    """Reconstrói o caminho mínimo da origem até o destino."""
    if destino not in predecessores:
        return []

    caminho: List[str] = []
    atual: Optional[str] = destino
    visitados = set()

    while atual is not None and atual not in visitados:
        visitados.add(atual)
        caminho.append(atual)
        atual = predecessores[atual]

    caminho.reverse()
    if not caminho or caminho[0] != origem:
        return []
    return caminho