# Dijkstra com Medição de Energia (pyRAPL)

## Descrição
Este projeto implementa o algoritmo de **Dijkstra** em Python, aplicado sobre um **grafo aleatório**.  
O programa mede:  

- **Tempo de execução** (sempre disponível)  
- **Energia (J)** *(se CPU Intel + Linux com suporte a RAPL)*  
- **Potência média (W)** *(idem acima)*  

Os resultados são salvos em **CSV** e apresentados em **boxplots (PNG)**.  

---

## Requisitos de Hardware/SO
- **Necessário**: CPU **Intel**  
- **Necessário**: **Linux** (para suporte a RAPL)  

---

## Como rodar

### 1. Criar ambiente virtual
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar dependências
```bash
pip install pyRAPL matplotlib numpy
```

### 3. Rodar o script
```bash
python dijkstra_random.py
```

---

## Saídas geradas
- `resultados_dijkstra_random.csv` → métricas brutas  
- `box_tempo.png` → tempo de execução  
- `box_energia.png` → energia (se CPU Intel + Linux)  
- `box_potencia.png` → potência média (idem)  

---

## Ajustando a carga
No código, altere estes parâmetros no início para controlar o tamanho do grafo e número de execuções:

```python
REPETICOES = 30      # quantas medições serão feitas
WORK_FACTOR = 10     # quantas vezes roda Dijkstra em cada medição
N_NOS = 5000         # número de vértices
N_ARESTAS = 20000    # número de arestas
```

- Aumente para deixar o teste mais pesado e ver diferenças mais claras em energia/potência.  

---

## Exemplo de execução
```bash
[OK] CSV gerado
[OK] box_tempo.png
[OK] box_energia.png
[OK] box_potencia.png

Resumo:
Origem 0 -> Alvo 4999, Distância: 29.0
Caminho: [0, 4714, 3504, 3660, 97, 245, 4133, 4999]
Mediana tempo: 0.553838s
Mediana energia: 0.124512 J
Mediana potência: 2.89 W
```
