# CHECKPOINT DYNAMIC PROGRAMMING 2025

# O Desafio da Mochila 0/1

---

## 1. Introdução e Contextualização do Problema

### O Problema da Mochila

O problema da **Mochila 0/1 (Knapsack Problem)** é um dos exemplos clássicos de otimização combinatória.  
A ideia é simples: escolher alguns itens (cada um com um peso e um valor) para colocar em uma mochila, sem ultrapassar sua capacidade máxima, buscando **o maior valor total possível**.

Durante os testes, ficou bem claro como uma escolha errada de combinação muda completamente o resultado final.  
Cada item só pode ser levado inteiro ou deixado de fora — não há meio-termo.

### Natureza do Problema

Esse é um típico **Problema de Otimização**, pois busca a melhor solução possível dentro de um conjunto limitado de alternativas viáveis, respeitando uma restrição (o peso máximo).

### Definição de Programação Dinâmica

A **Programação Dinâmica (PD)** é uma técnica de resolução de problemas que resolve primeiro subproblemas menores e reutiliza essas respostas em vez de recalcular tudo.  
Na prática, ela funciona como uma forma de "memória inteligente".

- **Subestrutura Ótima:** a melhor solução total depende das melhores soluções parciais.
- **Subproblemas Sobrepostos:** os mesmos subproblemas aparecem várias vezes, e armazenar suas respostas evita desperdício de processamento.

---

## 2. Análise das Abordagens Implementadas

### Função 1: Estratégia Gulosa (Iterativa)

#### Conceito
A estratégia gulosa escolhe os itens com **melhor razão valor/peso** e tenta preencher a mochila até não caber mais nada.  
É rápida, mas não necessariamente perfeita.

#### Experiência e Resultado
Testando no Python, percebi que, em alguns casos, o resultado não é o melhor possível — especialmente quando um item mais pesado com valor alto poderia melhorar o total.

#### Demonstração do Fracasso da Abordagem Gulosa

```python
pesos = [10, 20, 30]
valores = [60, 100, 120]
W = 50
```

A estratégia gulosa seleciona os itens de 10 e 20 kg (valor 160), mas a combinação ideal seria 20 + 30 (valor 220).  
Esse teste prático mostra claramente que a abordagem é rápida, porém não garante o resultado ótimo.

#### Complexidade
- Tempo médio: O(n log n) (por causa da ordenação inicial)
- É simples e prática, mas não confiável para todos os casos.

---

### Função 2: Recursiva Pura (Ingênua)

#### Conceito
Essa foi a mais trabalhosa.  
Ela tenta **todas as combinações possíveis** de itens, o que é ótimo para entender o problema, mas péssimo em desempenho.  
Faz o mesmo cálculo diversas vezes, o que deixa o algoritmo muito lento conforme o número de itens cresce.

#### Ilustração da Árvore de Recursão

```
F(i=1, cap=6)
├── não pega item 1 → F(0, 6)
│   ├── não pega item 0 → F(-1, 6) = 0
│   └── pega item 0 → F(-1, 6 - p0) + v0
└── pega item 1 → v1 + F(0, 6 - p1)
    ├── não pega item 0 → F(-1, 6 - p1) = 0
    └── pega item 0 → F(-1, 6 - p1 - p0) + v0
```

Durante os testes, ficou claro como várias chamadas repetem exatamente o mesmo cálculo.

---

### Função 3: Recursiva com Memoização (Top Down)

#### Conceito
Aqui comecei a perceber a força da Programação Dinâmica.  
Com **memoização**, o algoritmo “lembra” resultados anteriores, evitando repetir subproblemas.  
Usei o `lru_cache` do Python, que facilitou muito.

Essa versão é basicamente a recursiva pura, mas otimizada com um cache.

#### Observações pessoais
Testando no mesmo conjunto de dados, percebi que o tempo de execução caiu absurdamente — de segundos para milissegundos.

---

### Função 4: Programação Dinâmica (Bottom Up)

#### Conceito
Essa é a versão “tabela”.  
Monte uma matriz onde cada linha representa um item e cada coluna, uma capacidade possível.  
Fui preenchendo de forma iterativa, aproveitando as soluções anteriores.

Essa abordagem é direta e eficiente, sem recursão.

#### Observações
Mesmo sendo parecida com a versão memoizada em tempo, achei mais fácil de visualizar o processo.  
Inclusive, testei reduzir o espaço para um vetor 1D — funciona bem também.

---

## 3. Conclusão

### Comparativo das Abordagens

| Abordagem | Tipo | Complexidade | Observação prática |
|------------|------|---------------|--------------------|
| Gulosa | Iterativa | O(n log n) | Simples, mas não garante ótimo |
| Recursiva Pura | Recursiva | O(2^n) | Didática, porém lenta |
| Recursiva com Memoização | Top-Down | O(n * W) | Muito mais eficiente |
| Programação Dinâmica | Bottom-Up | O(n * W) | Rápida e fácil de entender |

### Reflexão Final
Ao implementar todas, percebi que **entender o problema primeiro é mais importante que decorar a fórmula**.  
A recursiva pura ajuda a enxergar o raciocínio, e a PD mostra como isso pode ser otimizado.  
No fim, é um ótimo exemplo de como pensar de forma estruturada em algoritmos de otimização.

---

## 4. Integrantes do Grupo

| Nome Completo | RA |
|----------------|------|
| Victoria Moura | RM555474 |
| Renato Luiz | RM556403 |