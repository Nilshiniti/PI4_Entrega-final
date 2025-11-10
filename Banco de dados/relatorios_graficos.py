import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Configuração do estilo dos gráficos
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def conectar_banco():
    """Conecta ao banco de dados"""
    return sqlite3.connect('ong.db')

def grafico_total_doacoes():
    """Gráfico de total de doações ao longo do tempo"""
    conn = conectar_banco()
    
    query = """
        SELECT 
            DATE(data_doacao) as data,
            SUM(valor) as total
        FROM doacoes
        GROUP BY DATE(data_doacao)
        ORDER BY data
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        print("Não há dados de doações para exibir.")
        return
    
    plt.figure(figsize=(12, 6))
    plt.plot(df['data'], df['total'], marker='o', linewidth=2, markersize=8)
    plt.title('Total de Doações ao Longo do Tempo', fontsize=16, fontweight='bold')
    plt.xlabel('Data', fontsize=12)
    plt.ylabel('Valor (R$)', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('relatorio_doacoes_tempo.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico salvo: relatorio_doacoes_tempo.png")
    plt.close()

def grafico_doacoes_por_projeto():
    """Gráfico de doações por projeto"""
    conn = conectar_banco()
    
    query = """
        SELECT 
            p.nome as projeto,
            COALESCE(SUM(d.valor), 0) as total_doacoes
        FROM projetos p
        LEFT JOIN doacoes d ON p.id = d.projeto_id
        GROUP BY p.id, p.nome
        ORDER BY total_doacoes DESC
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty or df['total_doacoes'].sum() == 0:
        print("Não há dados de doações por projeto para exibir.")
        return
    
    plt.figure(figsize=(10, 6))
    bars = plt.barh(df['projeto'], df['total_doacoes'], color=sns.color_palette("husl", len(df)))
    plt.xlabel('Total de Doações (R$)', fontsize=12)
    plt.title('Doações por Projeto', fontsize=16, fontweight='bold')
    plt.grid(axis='x', alpha=0.3)
    
    # Adicionar valores nas barras
    for i, v in enumerate(df['total_doacoes']):
        plt.text(v + 100, i, f'R$ {v:,.2f}', va='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('relatorio_doacoes_projeto.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico salvo: relatorio_doacoes_projeto.png")
    plt.close()

def grafico_financeiro_comparativo():
    """Gráfico comparativo de doações vs despesas"""
    conn = conectar_banco()
    
    query_doacoes = "SELECT SUM(valor) as total FROM doacoes"
    query_despesas = "SELECT SUM(valor) as total FROM despesas"
    
    total_doacoes = pd.read_sql_query(query_doacoes, conn)['total'].iloc[0] or 0
    total_despesas = pd.read_sql_query(query_despesas, conn)['total'].iloc[0] or 0
    conn.close()
    
    if total_doacoes == 0 and total_despesas == 0:
        print("Não há dados financeiros para exibir.")
        return
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Gráfico de barras comparativo
    categorias = ['Doações', 'Despesas']
    valores = [total_doacoes, total_despesas]
    cores = ['#2ecc71', '#e74c3c']
    
    bars = ax1.bar(categorias, valores, color=cores, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax1.set_ylabel('Valor (R$)', fontsize=12)
    ax1.set_title('Doações vs Despesas', fontsize=14, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    
    # Adicionar valores nas barras
    for bar, valor in zip(bars, valores):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'R$ {valor:,.2f}',
                ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    # Gráfico de pizza
    saldo = total_doacoes - total_despesas
    if saldo > 0:
        labels = ['Despesas', 'Saldo Disponível']
        sizes = [total_despesas, saldo]
        colors_pie = ['#e74c3c', '#2ecc71']
    else:
        labels = ['Doações', 'Saldo Negativo']
        sizes = [total_doacoes, abs(saldo)]
        colors_pie = ['#2ecc71', '#f39c12']
    
    ax2.pie(sizes, labels=labels, colors=colors_pie, autopct='%1.1f%%',
            startangle=90, textprops={'fontsize': 11})
    ax2.set_title('Distribuição Financeira', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('relatorio_financeiro_comparativo.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico salvo: relatorio_financeiro_comparativo.png")
    plt.close()

def grafico_beneficiarios_por_cidade():
    """Gráfico de beneficiários por cidade"""
    conn = conectar_banco()
    
    query = """
        SELECT 
            cidade,
            COUNT(*) as quantidade
        FROM beneficiarios
        WHERE ativo = 1
        GROUP BY cidade
        ORDER BY quantidade DESC
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        print("Não há dados de beneficiários para exibir.")
        return
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(df['cidade'], df['quantidade'], color=sns.color_palette("husl", len(df)))
    plt.xlabel('Cidade', fontsize=12)
    plt.ylabel('Quantidade de Beneficiários', fontsize=12)
    plt.title('Beneficiários por Cidade', fontsize=16, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3)
    
    # Adicionar valores nas barras
    for bar, valor in zip(bars, df['quantidade']):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(valor)}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('relatorio_beneficiarios_cidade.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico salvo: relatorio_beneficiarios_cidade.png")
    plt.close()

def grafico_voluntarios_por_area():
    """Gráfico de voluntários por área de atuação"""
    conn = conectar_banco()
    
    query = """
        SELECT 
            area_atuacao,
            COUNT(*) as quantidade,
            SUM(horas_semanais) as total_horas
        FROM voluntarios
        WHERE ativo = 1
        GROUP BY area_atuacao
        ORDER BY quantidade DESC
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        print("Não há dados de voluntários para exibir.")
        return
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Gráfico de quantidade
    bars1 = ax1.bar(df['area_atuacao'], df['quantidade'], color=sns.color_palette("husl", len(df)))
    ax1.set_xlabel('Área de Atuação', fontsize=12)
    ax1.set_ylabel('Quantidade de Voluntários', fontsize=12)
    ax1.set_title('Voluntários por Área de Atuação', fontsize=14, fontweight='bold')
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(axis='y', alpha=0.3)
    
    for bar, valor in zip(bars1, df['quantidade']):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(valor)}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # Gráfico de horas semanais
    bars2 = ax2.bar(df['area_atuacao'], df['total_horas'], color=sns.color_palette("pastel", len(df)))
    ax2.set_xlabel('Área de Atuação', fontsize=12)
    ax2.set_ylabel('Total de Horas Semanais', fontsize=12)
    ax2.set_title('Horas Voluntárias por Área', fontsize=14, fontweight='bold')
    ax2.tick_params(axis='x', rotation=45)
    ax2.grid(axis='y', alpha=0.3)
    
    for bar, valor in zip(bars2, df['total_horas']):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(valor)}h',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('relatorio_voluntarios_area.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico salvo: relatorio_voluntarios_area.png")
    plt.close()

def grafico_projetos_status():
    """Gráfico de projetos por status"""
    conn = conectar_banco()
    
    query = """
        SELECT 
            status,
            COUNT(*) as quantidade,
            SUM(orcamento) as total_orcamento
        FROM projetos
        GROUP BY status
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        print("Não há dados de projetos para exibir.")
        return
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Gráfico de pizza - quantidade
    ax1.pie(df['quantidade'], labels=df['status'], autopct='%1.1f%%',
            startangle=90, textprops={'fontsize': 11})
    ax1.set_title('Distribuição de Projetos por Status', fontsize=14, fontweight='bold')
    
    # Gráfico de barras - orçamento
    bars = ax2.bar(df['status'], df['total_orcamento'], 
                   color=sns.color_palette("husl", len(df)))
    ax2.set_xlabel('Status', fontsize=12)
    ax2.set_ylabel('Orçamento Total (R$)', fontsize=12)
    ax2.set_title('Orçamento por Status de Projeto', fontsize=14, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    
    for bar, valor in zip(bars, df['total_orcamento']):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'R$ {valor:,.2f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('relatorio_projetos_status.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico salvo: relatorio_projetos_status.png")
    plt.close()

def grafico_despesas_por_categoria():
    """Gráfico de despesas por categoria"""
    conn = conectar_banco()
    
    query = """
        SELECT 
            categoria,
            SUM(valor) as total
        FROM despesas
        GROUP BY categoria
        ORDER BY total DESC
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        print("Não há dados de despesas para exibir.")
        return
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(df['categoria'], df['total'], color=sns.color_palette("husl", len(df)))
    plt.xlabel('Categoria', fontsize=12)
    plt.ylabel('Valor Total (R$)', fontsize=12)
    plt.title('Despesas por Categoria', fontsize=16, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3)
    
    for bar, valor in zip(bars, df['total']):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'R$ {valor:,.2f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('relatorio_despesas_categoria.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico salvo: relatorio_despesas_categoria.png")
    plt.close()

def grafico_atividades_participacao():
    """Gráfico de participação em atividades"""
    conn = conectar_banco()
    
    query = """
        SELECT 
            a.nome as atividade,
            COUNT(pa.beneficiario_id) as total_participantes,
            SUM(CASE WHEN pa.presenca = 1 THEN 1 ELSE 0 END) as presentes
        FROM atividades a
        LEFT JOIN participacao_atividades pa ON a.id = pa.atividade_id
        GROUP BY a.id, a.nome
        ORDER BY total_participantes DESC
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    if df.empty:
        print("Não há dados de atividades para exibir.")
        return
    
    plt.figure(figsize=(12, 6))
    x = range(len(df))
    width = 0.35
    
    bars1 = plt.bar([i - width/2 for i in x], df['total_participantes'], 
                    width, label='Total de Participantes', color='#3498db')
    bars2 = plt.bar([i + width/2 for i in x], df['presentes'], 
                    width, label='Presentes', color='#2ecc71')
    
    plt.xlabel('Atividade', fontsize=12)
    plt.ylabel('Quantidade', fontsize=12)
    plt.title('Participação em Atividades', fontsize=16, fontweight='bold')
    plt.xticks(x, df['atividade'], rotation=45, ha='right')
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('relatorio_atividades_participacao.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico salvo: relatorio_atividades_participacao.png")
    plt.close()

def gerar_todos_relatorios():
    """Gera todos os relatórios gráficos"""
    print("=" * 60)
    print("GERANDO RELATÓRIOS GRÁFICOS")
    print("=" * 60)
    print()
    
    grafico_total_doacoes()
    grafico_doacoes_por_projeto()
    grafico_financeiro_comparativo()
    grafico_beneficiarios_por_cidade()
    grafico_voluntarios_por_area()
    grafico_projetos_status()
    grafico_despesas_por_categoria()
    grafico_atividades_participacao()
    
    print()
    print("=" * 60)
    print("✓ Todos os relatórios gráficos foram gerados com sucesso!")
    print("=" * 60)

if __name__ == "__main__":
    gerar_todos_relatorios()

