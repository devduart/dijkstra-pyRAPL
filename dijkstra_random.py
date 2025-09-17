#!/usr/bin/env python3

import os, time, math, random, heapq, csv
import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass
import pyRAPL

# Conf
REPETICOES, WARMUP, WORK_FACTOR = 30, 3, 50
N_NOS, N_ARESTAS, SEED = 5000, 20000, 1234
random.seed(SEED)

# Grafo aleatório
def gerar_grafo(n, m):
    g = {i: [] for i in range(n)}
    for _ in range(m):
        u, v = random.randrange(n), random.randrange(n)
        if u != v:
            w = random.randint(1, 20)
            g[u].append((v, w)); g[v].append((u, w))
    return g

# Dijkstra
def dijkstra(graph, source):
    dist, parent = {u: math.inf for u in graph}, {u: None for u in graph}
    dist[source], pq = 0.0, [(0.0, source)]
    while pq:
        du, u = heapq.heappop(pq)
        if du != dist[u]: continue
        for v, w in graph[u]:
            alt = dist[u] + w
            if alt < dist[v]:
                dist[v], parent[v] = alt, u
                heapq.heappush(pq, (alt, v))
    return dist, parent

def reconstruct_path(parent, target):
    path = []
    while target is not None:
        path.append(target); target = parent[target]
    return path[::-1]

# pyRAPL
SUPORTE_RAPL = os.path.exists("/sys/class/powercap/intel-rapl")
if SUPORTE_RAPL:
    try: pyRAPL.setup()
    except: SUPORTE_RAPL = False
else: SUPORTE_RAPL = False

@dataclass
class Medida: tempo_s: float; energia_j: float; potencia_w: float

def medir_execucao(graph, source):
    def workload(): 
        for _ in range(WORK_FACTOR): dijkstra(graph, source)
    if SUPORTE_RAPL:
        m = pyRAPL.Measurement("run"); t0 = time.perf_counter()
        with m: workload()
        tempo = time.perf_counter() - t0
        energia = sum(getattr(m.result, f, 0) for f in m.result._fields)/1e6
        return Medida(tempo, energia, energia/tempo if tempo>0 else float("nan"))
    else:
        t0 = time.perf_counter(); workload(); tempo = time.perf_counter()-t0
        return Medida(tempo, float("nan"), float("nan"))

# Experimento
def rodar():
    graph, origem, alvo = gerar_grafo(N_NOS, N_ARESTAS), 0, N_NOS-1
    for _ in range(WARMUP): dijkstra(graph, origem)

    resultados = [medir_execucao(graph, origem) for _ in range(REPETICOES)]

    # CSV
    with open("resultados_dijkstra_random.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["tempo_s","energia_j","potencia_w"])
        for m in resultados: w.writerow([m.tempo_s,m.energia_j,m.potencia_w])
    print("[OK] CSV gerado")

    # Boxplots
    tempos  = [m.tempo_s for m in resultados]
    energias= [m.energia_j for m in resultados if not math.isnan(m.energia_j)]
    potencias=[m.potencia_w for m in resultados if not math.isnan(m.potencia_w)]

    def salvar_boxplot(data, label, titulo, nome):
        if data:
            plt.boxplot(data, tick_labels=[label], showfliers=False)
            plt.title(titulo); plt.savefig(nome,dpi=160,bbox_inches="tight"); plt.close()
            print(f"[OK] {nome}")

    salvar_boxplot(tempos,"Dijkstra","Tempo de execução (s)","box_tempo.png")
    salvar_boxplot(energias,"Dijkstra","Energia (J)","box_energia.png")
    salvar_boxplot(potencias,"Dijkstra","Potência Média (W)","box_potencia.png")

    # Exemplo caminho
    dist, parent = dijkstra(graph, origem)
    path = reconstruct_path(parent, alvo)
    print("\nResumo:")
    print(f"Origem {origem} -> Alvo {alvo}, Distância: {dist[alvo]}")
    print(f"Caminho: {path}")
    print(f"Mediana tempo: {np.median(tempos):.6f}s")
    if energias: print(f"Mediana energia: {np.median(energias):.6f} J")
    if potencias: print(f"Mediana potência: {np.median(potencias):.3f} W")

if __name__=="__main__": rodar()
