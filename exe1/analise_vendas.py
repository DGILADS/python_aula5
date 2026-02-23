"""
=============================================================
  ANÁLISE ESTATÍSTICA DE DADOS DE VENDA
  Módulo 11 - Aula 05 | Alpha Ed/Tech
  Conceitos: NumPy, Pandas, Medidas Estatísticas, Histograma
=============================================================
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec

# =============================================================
# 1. CRIAÇÃO DO DATAFRAME COM OS DADOS DA ATIVIDADE
# =============================================================
# Usamos pd.DataFrame() para construir a tabela em memória,
# assim como uma planilha Excel — conforme visto na aula de Pandas.
# Cada chave do dicionário vira uma coluna, cada lista é a coluna.

dados = pd.DataFrame({
    'Dia': range(1, 21),
    'Vendas_Diarias': [210, 180, 240, 200, 190, 300, 260,
                       220, 170, 250, 230, 210, 290, 280,
                       225, 195, 265, 220, 205, 310],
    'Dia_da_Semana': ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta',
                      'Sábado', 'Domingo', 'Segunda', 'Terça', 'Quarta',
                      'Quinta', 'Sexta', 'Sábado', 'Domingo', 'Segunda',
                      'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado'],
    'Promocao': ['Não', 'Não', 'Sim', 'Não', 'Não',
                 'Sim', 'Não', 'Não', 'Não', 'Sim',
                 'Não', 'Não', 'Sim', 'Não', 'Não',
                 'Não', 'Sim', 'Não', 'Não', 'Sim']
})

# Extraímos apenas os valores de vendas como array NumPy.
# O NumPy é ideal para operações matemáticas vetorizadas (sem loops manuais).
vendas = dados['Vendas_Diarias'].to_numpy()

print("=" * 60)
print("       ANÁLISE ESTATÍSTICA — DADOS DE VENDA")
print("=" * 60)
print(f"\n{'DataFrame completo':^60}")
print(dados.to_string(index=False))

# =============================================================
# 2. MEDIDAS DE TENDÊNCIA CENTRAL
# =============================================================
# Conforme a aula: Média, Mediana e Moda são as três principais
# medidas de tendência central da estatística descritiva.

media    = np.mean(vendas)       # Soma de todos / quantidade
mediana  = np.median(vendas)     # Valor central após ordenar
moda_val = pd.Series(vendas).mode().values  # Valor(es) mais frequentes

print("\n" + "=" * 60)
print("  📊 MEDIDAS DE TENDÊNCIA CENTRAL")
print("=" * 60)
print(f"  Média:   R$ {media:.2f}")
print(f"  Mediana: R$ {mediana:.2f}")
print(f"  Moda:    R$ {moda_val}")

# Interpretação da diferença média x mediana:
# Se média > mediana → distribuição assimétrica à direita (cauda alta)
dif = media - mediana
if abs(dif) < 5:
    tendencia = "Distribuição aproximadamente SIMÉTRICA."
elif dif > 0:
    tendencia = "Assimetria à DIREITA — valores altos puxam a média."
else:
    tendencia = "Assimetria à ESQUERDA — valores baixos puxam a média."

print(f"\n  💡 Análise: {tendencia}")

# =============================================================
# 3. MEDIDAS DE DISPERSÃO
# =============================================================
# Conforme a aula: Amplitude, Variância, Desvio Padrão e CV
# mostram o quanto os dados estão espalhados em torno da média.

amplitude      = np.max(vendas) - np.min(vendas)          # Máximo - Mínimo
variancia      = np.var(vendas)                            # Média dos quadrados das diferenças
desvio_padrao  = np.std(vendas)                            # Raiz quadrada da variância
cv             = (desvio_padrao / media) * 100             # Dispersão relativa em %

print("\n" + "=" * 60)
print("  📐 MEDIDAS DE DISPERSÃO")
print("=" * 60)
print(f"  Mínimo:          R$ {np.min(vendas):.2f}")
print(f"  Máximo:          R$ {np.max(vendas):.2f}")
print(f"  Amplitude:       R$ {amplitude:.2f}")
print(f"  Variância:       {variancia:.2f}")
print(f"  Desvio Padrão:   R$ {desvio_padrao:.2f}")
print(f"  Coef. Variação:  {cv:.2f}%")

# CV abaixo de 15% → baixa dispersão (dados homogêneos)
# CV entre 15-30% → dispersão moderada
# CV acima de 30% → alta dispersão (dados heterogêneos)
if cv < 15:
    dispersao_msg = "Baixa dispersão — vendas HOMOGÊNEAS e previsíveis."
elif cv < 30:
    dispersao_msg = "Dispersão MODERADA — alguma variação entre os dias."
else:
    dispersao_msg = "Alta dispersão — vendas muito HETEROGÊNEAS."

print(f"\n  💡 Análise: {dispersao_msg}")

# =============================================================
# 4. ANÁLISE SEGMENTADA: COM PROMOÇÃO x SEM PROMOÇÃO
# =============================================================
# Aqui usamos a filtragem de DataFrame do Pandas (boolean indexer)
# para separar os dias com e sem promoção e comparar as médias.

com_promo  = dados[dados['Promocao'] == 'Sim']['Vendas_Diarias']
sem_promo  = dados[dados['Promocao'] == 'Não']['Vendas_Diarias']

media_com  = com_promo.mean()
media_sem  = sem_promo.mean()
impacto    = ((media_com - media_sem) / media_sem) * 100  # % de aumento

print("\n" + "=" * 60)
print("  🏷️  IMPACTO DA PROMOÇÃO NAS VENDAS")
print("=" * 60)
print(f"  Média COM promoção:  R$ {media_com:.2f}  ({len(com_promo)} dias)")
print(f"  Média SEM promoção:  R$ {media_sem:.2f}  ({len(sem_promo)} dias)")
print(f"  Aumento médio:        {impacto:.1f}%")

# =============================================================
# 5. ANÁLISE POR DIA DA SEMANA
# =============================================================
# groupby() do Pandas agrupa os dados por categoria e aplica
# uma função de agregação — aqui usamos mean() para a média.

media_dia = (dados.groupby('Dia_da_Semana')['Vendas_Diarias']
             .mean()
             .reindex(['Segunda', 'Terça', 'Quarta', 'Quinta',
                       'Sexta', 'Sábado', 'Domingo']))

print("\n" + "=" * 60)
print("  📅 MÉDIA DE VENDAS POR DIA DA SEMANA")
print("=" * 60)
for dia, valor in media_dia.items():
    barra = "█" * int(valor / 10)
    print(f"  {dia:<10} R$ {valor:>6.2f}  {barra}")

# =============================================================
# 6. DISTRIBUIÇÃO DE FREQUÊNCIA (tabela de bins)
# =============================================================
# Conforme a aula: criamos intervalos iguais (bins) e contamos
# quantas vendas caem em cada intervalo — base do histograma.

bins = [160, 200, 240, 280, 320]   # Limites dos intervalos
labels = ['160-200', '201-240', '241-280', '281-320']

# pd.cut() categoriza os valores em intervalos definidos
dados['Faixa_Vendas'] = pd.cut(vendas, bins=bins, labels=labels, right=True)
freq_table = dados['Faixa_Vendas'].value_counts().sort_index()

print("\n" + "=" * 60)
print("  📋 DISTRIBUIÇÃO DE FREQUÊNCIA")
print("=" * 60)
print(f"  {'Faixa (R$)':<15} {'Frequência':>10} {'% Relativa':>12}")
print("  " + "-" * 40)
for faixa, freq in freq_table.items():
    pct = (freq / len(vendas)) * 100
    print(f"  {str(faixa):<15} {freq:>10}      {pct:>6.1f}%")

# =============================================================
# 7. VISUALIZAÇÕES — DASHBOARD COM 4 GRÁFICOS
# =============================================================
# Criamos um layout 2x2 com GridSpec para organizar os gráficos.
# Cada subplot foca em um aspecto diferente da análise.

VERDE_PROMO  = '#2ecc71'
AZUL_NORMAL  = '#3498db'
COR_FUNDO    = '#1a1a2e'
COR_PAINEL   = '#16213e'
COR_TEXTO    = '#e0e0e0'
COR_GRID     = '#2d3561'
COR_HIST     = '#e94560'
COR_MEDIA    = '#f5a623'

plt.style.use('dark_background')
fig = plt.figure(figsize=(16, 12), facecolor=COR_FUNDO)
fig.suptitle('Análise Estatística de Dados de Venda',
             fontsize=20, fontweight='bold', color=COR_TEXTO,
             y=0.98, fontfamily='monospace')

gs = GridSpec(2, 2, figure=fig, hspace=0.45, wspace=0.35)

# ---- GRÁFICO 1: HISTOGRAMA DE FREQUÊNCIA ----
# O histograma mostra a distribuição dos valores de venda.
# Cada barra = um bin (intervalo); altura = frequência.
ax1 = fig.add_subplot(gs[0, 0])
ax1.set_facecolor(COR_PAINEL)

n, bin_edges, patches = ax1.hist(
    vendas, bins=bins, color=COR_HIST, edgecolor='white',
    linewidth=1.2, alpha=0.85
)
# Linha vertical da média — referência visual da tendência central
ax1.axvline(media, color=COR_MEDIA, linewidth=2.5,
            linestyle='--', label=f'Média: R${media:.0f}')
ax1.axvline(mediana, color=VERDE_PROMO, linewidth=2.5,
            linestyle=':', label=f'Mediana: R${mediana:.0f}')

ax1.set_title('📊 Histograma — Distribuição das Vendas',
              color=COR_TEXTO, fontsize=11, pad=10)
ax1.set_xlabel('Faixa de Vendas (R$)', color=COR_TEXTO)
ax1.set_ylabel('Frequência (dias)', color=COR_TEXTO)
ax1.tick_params(colors=COR_TEXTO)
ax1.legend(fontsize=9, facecolor=COR_PAINEL, labelcolor=COR_TEXTO)
ax1.grid(axis='y', color=COR_GRID, linestyle='--', alpha=0.5)
for spine in ax1.spines.values():
    spine.set_edgecolor(COR_GRID)
# Rótulo de frequência em cima de cada barra
for count, patch in zip(n, patches):
    ax1.text(patch.get_x() + patch.get_width() / 2,
             count + 0.1, f'{int(count)}',
             ha='center', va='bottom', color=COR_TEXTO, fontsize=10,
             fontweight='bold')

# ---- GRÁFICO 2: VENDAS DIÁRIAS COM DESTAQUE DE PROMOÇÃO ----
# Linha temporal das vendas com pontos coloridos por promoção.
ax2 = fig.add_subplot(gs[0, 1])
ax2.set_facecolor(COR_PAINEL)

cores_pontos = [VERDE_PROMO if p == 'Sim' else AZUL_NORMAL
                for p in dados['Promocao']]

ax2.plot(dados['Dia'], vendas, color='#aaaaaa', linewidth=1.5,
         alpha=0.6, zorder=1)
ax2.scatter(dados['Dia'], vendas, c=cores_pontos, s=80,
            zorder=2, edgecolors='white', linewidths=0.8)
ax2.axhline(media, color=COR_MEDIA, linewidth=1.8,
            linestyle='--', alpha=0.8, label=f'Média: R${media:.0f}')

# Legenda manual para as cores dos pontos
patch_sim = mpatches.Patch(color=VERDE_PROMO, label='Com Promoção')
patch_nao = mpatches.Patch(color=AZUL_NORMAL, label='Sem Promoção')
ax2.legend(handles=[patch_sim, patch_nao],
           fontsize=9, facecolor=COR_PAINEL, labelcolor=COR_TEXTO)

ax2.set_title('📈 Evolução Diária das Vendas',
              color=COR_TEXTO, fontsize=11, pad=10)
ax2.set_xlabel('Dia', color=COR_TEXTO)
ax2.set_ylabel('Vendas (R$)', color=COR_TEXTO)
ax2.tick_params(colors=COR_TEXTO)
ax2.grid(color=COR_GRID, linestyle='--', alpha=0.5)
for spine in ax2.spines.values():
    spine.set_edgecolor(COR_GRID)

# ---- GRÁFICO 3: MÉDIA POR DIA DA SEMANA ----
# Gráfico de barras horizontais para comparar os dias da semana.
ax3 = fig.add_subplot(gs[1, 0])
ax3.set_facecolor(COR_PAINEL)

dias_ordenados = ['Segunda', 'Terça', 'Quarta', 'Quinta',
                  'Sexta', 'Sábado', 'Domingo']
valores_dias = [media_dia[d] for d in dias_ordenados]
# Barra mais alta recebe destaque visual
cores_barras = [VERDE_PROMO if v == max(valores_dias) else '#5dade2'
                for v in valores_dias]

barras = ax3.barh(dias_ordenados, valores_dias, color=cores_barras,
                  edgecolor='white', linewidth=0.8, height=0.6)

for bar, val in zip(barras, valores_dias):
    ax3.text(val + 2, bar.get_y() + bar.get_height() / 2,
             f'R${val:.0f}', va='center', color=COR_TEXTO, fontsize=9)

ax3.set_title('📅 Média de Vendas por Dia da Semana',
              color=COR_TEXTO, fontsize=11, pad=10)
ax3.set_xlabel('Média de Vendas (R$)', color=COR_TEXTO)
ax3.tick_params(colors=COR_TEXTO)
ax3.grid(axis='x', color=COR_GRID, linestyle='--', alpha=0.5)
ax3.set_xlim(0, max(valores_dias) * 1.15)
for spine in ax3.spines.values():
    spine.set_edgecolor(COR_GRID)

# ---- GRÁFICO 4: PAINEL DE RESUMO ESTATÍSTICO ----
# Box com as métricas calculadas, apresentado como texto formatado.
ax4 = fig.add_subplot(gs[1, 1])
ax4.set_facecolor(COR_PAINEL)
ax4.axis('off')  # Desativa eixos — só queremos exibir texto

metricas = [
    ("TENDÊNCIA CENTRAL", ""),
    ("Média",          f"R$ {media:.2f}"),
    ("Mediana",        f"R$ {mediana:.2f}"),
    ("Moda",           f"R$ {moda_val[0]:.0f}"),
    ("", ""),
    ("DISPERSÃO", ""),
    ("Mínimo",         f"R$ {np.min(vendas):.0f}"),
    ("Máximo",         f"R$ {np.max(vendas):.0f}"),
    ("Amplitude",      f"R$ {amplitude:.0f}"),
    ("Desvio Padrão",  f"R$ {desvio_padrao:.2f}"),
    ("Coef. Variação", f"{cv:.2f}%"),
    ("", ""),
    ("PROMOÇÃO", ""),
    ("Média c/ Promo", f"R$ {media_com:.2f}"),
    ("Média s/ Promo", f"R$ {media_sem:.2f}"),
    ("Impacto",        f"+{impacto:.1f}%"),
]

y_pos = 0.97
for label, valor in metricas:
    if valor == "" and label != "":   # É um cabeçalho de seção
        ax4.text(0.05, y_pos, label, fontsize=9.5, fontweight='bold',
                 color=COR_MEDIA, transform=ax4.transAxes, va='top',
                 fontfamily='monospace')
        y_pos -= 0.06
        ax4.plot([0.03, 0.97], [y_pos + 0.01, y_pos + 0.01],
                 color=COR_GRID, linewidth=0.8,
                 transform=ax4.transAxes)
    elif label == "":                 # Linha em branco (espaçamento)
        y_pos -= 0.03
    else:                             # Linha de métrica normal
        ax4.text(0.05, y_pos, label, fontsize=9, color='#aaaaaa',
                 transform=ax4.transAxes, va='top')
        ax4.text(0.72, y_pos, valor, fontsize=9, fontweight='bold',
                 color=COR_TEXTO, transform=ax4.transAxes, va='top',
                 ha='right')
        y_pos -= 0.065

ax4.set_title('🗂️  Resumo Estatístico Completo',
              color=COR_TEXTO, fontsize=11, pad=10)
ax4.set_xlim(0, 1)
ax4.set_ylim(0, 1)

# Salva o gráfico em alta resolução
plt.savefig('analise_vendas_dashboard.png',
            dpi=150, bbox_inches='tight', facecolor=COR_FUNDO)
plt.close()

# =============================================================
# 8. INTERPRETAÇÃO FINAL DOS RESULTADOS
# =============================================================
print("\n" + "=" * 60)
print("  🔍 INTERPRETAÇÃO E TOMADA DE DECISÃO")
print("=" * 60)

print(f"""
  1. TENDÊNCIA CENTRAL
     A média de R${media:.2f} e mediana de R${mediana:.2f} estão próximas,
     indicando uma distribuição {('relativamente simétrica' if abs(media-mediana) < 10 else 'com alguma assimetria')}.
     A diferença pequena mostra que não há outliers extremos
     distorcendo os resultados.

  2. DISPERSÃO
     Com desvio padrão de R${desvio_padrao:.2f} e CV de {cv:.1f}%,
     as vendas têm dispersão {'baixa' if cv < 15 else 'moderada'} — padrão previsível e 
     estável para o gestor planejar estoques e equipe.

  3. IMPACTO DA PROMOÇÃO
     Dias com promoção vendem em média R${media_com:.2f} vs R${media_sem:.2f}
     sem promoção — um aumento de {impacto:.1f}%. A promoção é
     ALTAMENTE eficaz e deve ser mantida/expandida.

  4. MELHOR DIA DA SEMANA
     {media_dia.idxmax()} é o dia de maior venda (R${media_dia.max():.2f}).
     Concentrar promoções nesse dia pode potencializar ainda mais
     o faturamento.

  5. DISTRIBUIÇÃO DE FREQUÊNCIA
     A maioria dos dias (histograma) concentra vendas na faixa
     R$200-280, com picos nos dias de promoção atingindo R$300+.
""")

print("  ✅ Análise concluída! Dashboard salvo em: analise_vendas_dashboard.png")
print("=" * 60)
