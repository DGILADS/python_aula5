"""
Módulo de Roteirização Logística - Versão Python 3.14
----------------------------------------------------
Este script resolve a visualização de entregas utilizando NetworkX,
contornando restrições de versão de ambiente e aplicando tipagem forte.

Autor: Diego Gil & Senior AI Dev
"""

import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from typing import Dict

# --- CONSTANTES DE ESTILO (Padrão Sênior) ---
# Centralizamos cores para facilitar mudanças globais de UI/UX
CORES_LOGISTICA: Dict[str, str] = {
    'Segunda': '#3498db', # Blue
    'Terça': '#2ecc71',   # Green
    'Quarta': '#f1c40f',  # Yellow
    'Quinta': '#e67e22',  # Orange
    'Sexta': '#9b59b6'    # Purple
}

def plotar_sequencia_entregas(df: pd.DataFrame) -> None:
    """
    Gera um diagrama de rede baseado na sequência cronológica do DataFrame.
    
    Explicação Técnica:
    - Utilizamos um DiGraph (Grafo Direcionado) para representar a ordem das paradas.
    - O posicionamento 'spring_layout' simula forças físicas para evitar sobreposição.
    """
    
    # Validação simples (Fail Fast)
    if df.empty:
        print("Erro: DataFrame vazio. Nada para processar.")
        return

    G = nx.DiGraph()

    # Adicionando nós e arestas (edges)
    for i in range(len(df)):
        # Extração de dados via .iloc (conforme Aula 05)
        ponto_atual = df.iloc[i]['ponto_entrega']
        dia = df.iloc[i]['dia_semana']
        
        # Adição de meta-dados ao nó
        G.add_node(ponto_atual, color=CORES_LOGISTICA.get(dia, '#95a5a6'), dia=dia)
        
        # Se houver uma próxima entrega, cria a conexão
        if i < len(df) - 1:
            proximo_ponto = df.iloc[i+1]['ponto_entrega']
            G.add_edge(ponto_atual, proximo_ponto)

    # Preparação da renderização
    cores_dos_nos = [G.nodes[n]['color'] for n in G.nodes()]
    
    plt.figure(figsize=(12, 7))
    pos = nx.spring_layout(G, seed=42) # Seed fixa garante o mesmo layout sempre
    
    nx.draw(
        G, pos, with_labels=True, node_color=cores_dos_nos,
        node_size=3000, font_size=10, font_weight='bold',
        arrowsize=25, edge_color='#bdc3c7', width=2
    )
    
    plt.title(f"Fluxo de Entregas - Semana Python 3.14", pad=20)
    plt.show()

if __name__ == "__main__":
    # Mock de dados simulando a saída de um banco de dados de logística
    df_exemplo = pd.DataFrame({
        'ponto_entrega': ['Hub SP', 'Loja A', 'Cliente Final 1', 'Hub RJ', 'Loja B'],
        'dia_semana': ['Segunda', 'Segunda', 'Terça', 'Quarta', 'Quarta']
    })
    
    plotar_sequencia_entregas(df_exemplo)