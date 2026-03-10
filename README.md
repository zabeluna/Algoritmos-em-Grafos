# Projeto de Algoritmos em Grafos

## Objetivo

O objetivo deste projeto é aplicar algoritmos de grafos tanto em ambientes controlados (problemas do LeetCode) quanto em cenários do mundo real utilizando APIs públicas.

Integrantes do grupo:
- Izabelle Luna

# Fase 1 – Problemas do LeetCode

Selecionamos dois problemas de grafos de nível **Medium (Médio)** da plataforma LeetCode.

## Problema 1 – Number of Islands

Algoritmo utilizado: **DFS (Depth First Search / Busca em Profundidade)**

### Descrição

O problema consiste em encontrar o número de **ilhas** em uma matriz 2D. Cada ilha é formada por células conectadas que contêm o valor **"1"**.

### Lógica

Percorremos toda a matriz e, sempre que encontramos um **"1"**, iniciamos uma busca em profundidade (**DFS**) para marcar todas as células conectadas como visitadas.

### Complexidade de Tempo

O(V + E)

### Complexidade de Espaço

O(V)

---

## Problema 2 – Course Schedule

Algoritmo utilizado: **DFS (Detecção de Ciclos)**

### Descrição

Precisamos determinar se é possível concluir todos os cursos considerando seus **pré-requisitos**.

### Lógica

Modelamos os cursos como um **grafo direcionado** e utilizamos **DFS** para detectar ciclos.

Se existir um ciclo, significa que há dependências circulares, tornando impossível concluir todos os cursos.

### Complexidade de Tempo

O(V + E)

### Complexidade de Espaço

O(V)

---

# Fase 2 – Aplicação no Mundo Real

API utilizada:  
**GitHub Public API**

https://api.github.com

### Modelo do Grafo

Nós (Nodes) → Usuários do GitHub  
Arestas (Edges) → Relação de seguidores entre usuários

### Objetivo

Utilizar **BFS (Breadth First Search / Busca em Largura)** para calcular a distância de conexão entre dois usuários do GitHub.

### Exemplo

User A → User B → User C

Distância = 2

### Algoritmo utilizado

**Breadth First Search (BFS)**

### Complexidade de Tempo

O(V + E)

### Complexidade de Espaço

O(V)

---

# Conclusão

Este projeto demonstra como algoritmos de grafos como **DFS** e **BFS** podem ser aplicados tanto em problemas teóricos quanto em cenários reais utilizando dados de **APIs públicas**.# Algoritmos-em-Grafos
