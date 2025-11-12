from functools import lru_cache
from typing import List

def knapsack_gulosa(pesos: List[int], valores: List[int], W: int) -> int:
    """
    Estratégia gulosa (iterativa) baseada na razão valor/peso.
    A cada passo, tenta colocar o item mais "valioso por quilo" na mochila.

    Essa versão é rápida, mas, como percebi nos testes, nem sempre acha a solução ótima.
    """
    if W <= 0 or not pesos or not valores or len(pesos) != len(valores):
        return 0

    n = len(pesos)
    itens = list(range(n))
    # Ordena pela densidade de valor
    itens.sort(key=lambda i: valores[i] / pesos[i], reverse=True)

    total_peso = 0
    total_valor = 0

    for i in itens:
        if pesos[i] + total_peso <= W:
            total_peso += pesos[i]
            total_valor += valores[i]
        # Caso não caiba, simplesmente ignora — comportamento típico da heurística gulosa

    return total_valor


def knapsack_rec(pesos: List[int], valores: List[int], W: int) -> int:
    """
    Versão recursiva pura (sem memoização).
    Explora todas as combinações possíveis — didática, mas muito lenta.
    """

    def F(i: int, cap: int) -> int:
        if i < 0 or cap <= 0:
            return 0
        sem_i = F(i - 1, cap)
        com_i = 0
        if pesos[i] <= cap:
            com_i = valores[i] + F(i - 1, cap - pesos[i])
        return max(sem_i, com_i)

    return F(len(pesos) - 1, W)


def knapsack_memo(pesos: List[int], valores: List[int], W: int) -> int:
    """
    Versão recursiva com memoização (Top-Down).
    Usa cache para não recalcular subproblemas.
    """
    # Aqui eu preferi usar o lru_cache porque é mais simples e eficiente.
    @lru_cache(maxsize=None)
    def F(i: int, cap: int) -> int:
        if i < 0 or cap <= 0:
            return 0
        sem_i = F(i - 1, cap)
        com_i = 0
        if pesos[i] <= cap:
            com_i = valores[i] + F(i - 1, cap - pesos[i])
        return max(sem_i, com_i)

    # Fiz alguns testes e percebi que essa versão é bem mais rápida que a recursiva pura.
    return F(len(pesos) - 1, W)


def knapsack_pd(pesos: List[int], valores: List[int], W: int) -> int:
    """
    Programação Dinâmica (Bottom-Up).
    Constrói uma tabela dp onde cada posição representa o valor máximo possível
    para uma determinada capacidade e quantidade de itens.
    """
    n = len(pesos)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        pi, vi = pesos[i - 1], valores[i - 1]
        for cap in range(W + 1):
            if pi > cap:
                dp[i][cap] = dp[i - 1][cap]
            else:
                dp[i][cap] = max(dp[i - 1][cap], vi + dp[i - 1][cap - pi])

    # Testando percebi que essa versão é mais previsível e simples de depurar.
    return dp[n][W]


if __name__ == "__main__":
    pesos = [2, 3, 4, 1]
    valores = [10, 12, 20, 3]
    W = 6

    print("Resultado heurística gulosa:", knapsack_gulosa(pesos, valores, W))
    print("Resultado recursiva pura:", knapsack_rec(pesos, valores, W))
    print("Resultado com memoização:", knapsack_memo(pesos, valores, W))
    print("Resultado programação dinâmica:", knapsack_pd(pesos, valores, W))