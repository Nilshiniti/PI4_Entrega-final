"""
Relatório de Qualidade e Garantia de Qualidade (QA)
Gera relatórios sobre a qualidade dos dados e integridade do sistema
"""
import sqlite3
import pandas as pd
from datetime import datetime
import os


def gerar_relatorio_qualidade():
    """Gera relatório completo de qualidade"""
    
    if not os.path.exists('ong.db'):
        print("❌ Erro: Banco de dados não encontrado!")
        return
    
    conn = sqlite3.connect('ong.db')
    
    print("=" * 70)
    print("RELATÓRIO DE QUALIDADE E GARANTIA DE QUALIDADE (QA)")
    print("=" * 70)
    print(f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print()
    
    # 1. Estatísticas Gerais
    print("📊 ESTATÍSTICAS GERAIS")
    print("-" * 70)
    
    tabelas = [
        'beneficiarios', 'voluntarios', 'projetos', 
        'doacoes', 'atividades', 'despesas'
    ]
    
    for tabela in tabelas:
        try:
            cursor = conn.cursor()
            cursor.execute(f"SELECT COUNT(*) FROM {tabela}")
            count = cursor.fetchone()[0]
            print(f"  {tabela.capitalize():20s}: {count:>5} registros")
        except sqlite3.OperationalError:
            print(f"  {tabela.capitalize():20s}: Tabela não encontrada")
    
    print()
    
    # 2. Validações de Integridade
    print("🔍 VALIDAÇÕES DE INTEGRIDADE")
    print("-" * 70)
    
    problemas = []
    
    # CPFs duplicados
    cursor = conn.cursor()
    cursor.execute("""
        SELECT cpf, COUNT(*) 
        FROM beneficiarios 
        WHERE cpf IS NOT NULL
        GROUP BY cpf 
        HAVING COUNT(*) > 1
    """)
    cpf_dup_benef = cursor.fetchall()
    if cpf_dup_benef:
        problemas.append(f"❌ CPFs duplicados em beneficiários: {len(cpf_dup_benef)}")
    else:
        print("  ✓ CPFs únicos em beneficiários")
    
    cursor.execute("""
        SELECT cpf, COUNT(*) 
        FROM voluntarios 
        WHERE cpf IS NOT NULL
        GROUP BY cpf 
        HAVING COUNT(*) > 1
    """)
    cpf_dup_vol = cursor.fetchall()
    if cpf_dup_vol:
        problemas.append(f"❌ CPFs duplicados em voluntários: {len(cpf_dup_vol)}")
    else:
        print("  ✓ CPFs únicos em voluntários")
    
    # Foreign Keys
    cursor.execute("""
        SELECT COUNT(*) 
        FROM projetos p
        LEFT JOIN voluntarios v ON p.responsavel_id = v.id
        WHERE p.responsavel_id IS NOT NULL AND v.id IS NULL
    """)
    fk_invalidas = cursor.fetchone()[0]
    if fk_invalidas > 0:
        problemas.append(f"❌ Foreign keys inválidas em projetos: {fk_invalidas}")
    else:
        print("  ✓ Foreign keys válidas em projetos")
    
    cursor.execute("""
        SELECT COUNT(*) 
        FROM doacoes d
        LEFT JOIN projetos p ON d.projeto_id = p.id
        WHERE d.projeto_id IS NOT NULL AND p.id IS NULL
    """)
    fk_doacoes = cursor.fetchone()[0]
    if fk_doacoes > 0:
        problemas.append(f"❌ Foreign keys inválidas em doações: {fk_doacoes}")
    else:
        print("  ✓ Foreign keys válidas em doações")
    
    # Valores negativos
    cursor.execute("SELECT COUNT(*) FROM doacoes WHERE valor <= 0")
    doacoes_inv = cursor.fetchone()[0]
    if doacoes_inv > 0:
        problemas.append(f"❌ Valores inválidos em doações: {doacoes_inv}")
    else:
        print("  ✓ Todos os valores de doações são válidos")
    
    cursor.execute("SELECT COUNT(*) FROM despesas WHERE valor <= 0")
    despesas_inv = cursor.fetchone()[0]
    if despesas_inv > 0:
        problemas.append(f"❌ Valores inválidos em despesas: {despesas_inv}")
    else:
        print("  ✓ Todos os valores de despesas são válidos")
    
    # Campos obrigatórios
    cursor.execute("SELECT COUNT(*) FROM beneficiarios WHERE nome IS NULL")
    nome_nulo = cursor.fetchone()[0]
    if nome_nulo > 0:
        problemas.append(f"❌ Nomes nulos em beneficiários: {nome_nulo}")
    else:
        print("  ✓ Campos obrigatórios preenchidos")
    
    print()
    
    # 3. Análise de Dados
    print("📈 ANÁLISE DE DADOS")
    print("-" * 70)
    
    # Total de doações
    cursor.execute("SELECT SUM(valor) FROM doacoes")
    total_doacoes = cursor.fetchone()[0] or 0
    print(f"  Total de Doações: R$ {total_doacoes:,.2f}")
    
    # Total de despesas
    cursor.execute("SELECT SUM(valor) FROM despesas")
    total_despesas = cursor.fetchone()[0] or 0
    print(f"  Total de Despesas: R$ {total_despesas:,.2f}")
    
    # Saldo
    saldo = total_doacoes - total_despesas
    print(f"  Saldo: R$ {saldo:,.2f}")
    
    # Beneficiários ativos vs inativos
    cursor.execute("SELECT COUNT(*) FROM beneficiarios WHERE ativo = 1")
    ativos = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM beneficiarios WHERE ativo = 0")
    inativos = cursor.fetchone()[0]
    print(f"  Beneficiários Ativos: {ativos}")
    print(f"  Beneficiários Inativos: {inativos}")
    
    # Voluntários ativos vs inativos
    cursor.execute("SELECT COUNT(*) FROM voluntarios WHERE ativo = 1")
    vol_ativos = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM voluntarios WHERE ativo = 0")
    vol_inativos = cursor.fetchone()[0]
    print(f"  Voluntários Ativos: {vol_ativos}")
    print(f"  Voluntários Inativos: {vol_inativos}")
    
    print()
    
    # 4. Cobertura de Dados
    print("📋 COBERTURA DE DADOS")
    print("-" * 70)
    
    cursor.execute("SELECT COUNT(*) FROM beneficiarios WHERE cpf IS NULL")
    cpf_null = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM beneficiarios")
    total_benef = cursor.fetchone()[0]
    if total_benef > 0:
        cobertura_cpf = ((total_benef - cpf_null) / total_benef) * 100
        print(f"  Cobertura de CPF (beneficiários): {cobertura_cpf:.1f}%")
    
    cursor.execute("SELECT COUNT(*) FROM beneficiarios WHERE email IS NULL")
    email_null = cursor.fetchone()[0]
    if total_benef > 0:
        cobertura_email = ((total_benef - email_null) / total_benef) * 100
        print(f"  Cobertura de Email (beneficiários): {cobertura_email:.1f}%")
    
    cursor.execute("SELECT COUNT(*) FROM doacoes WHERE projeto_id IS NULL")
    doacoes_sem_projeto = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM doacoes")
    total_doacoes_count = cursor.fetchone()[0]
    if total_doacoes_count > 0:
        cobertura_projeto = ((total_doacoes_count - doacoes_sem_projeto) / total_doacoes_count) * 100
        print(f"  Cobertura de Projeto (doações): {cobertura_projeto:.1f}%")
    
    print()
    
    # 5. Resumo de Problemas
    if problemas:
        print("⚠️  PROBLEMAS ENCONTRADOS")
        print("-" * 70)
        for problema in problemas:
            print(f"  {problema}")
        print()
    else:
        print("✓ Nenhum problema encontrado!")
        print()
    
    # 6. Recomendações
    print("💡 RECOMENDAÇÕES")
    print("-" * 70)
    
    recomendacoes = []
    
    if cpf_null > 0:
        recomendacoes.append(f"  • Preencher CPF dos {cpf_null} beneficiários sem CPF")
    
    if email_null > 0:
        recomendacoes.append(f"  • Adicionar email dos {email_null} beneficiários sem email")
    
    if doacoes_sem_projeto > 0:
        recomendacoes.append(f"  • Associar {doacoes_sem_projeto} doações a projetos específicos")
    
    if total_despesas > total_doacoes:
        recomendacoes.append("  • Atenção: Despesas excedem doações!")
    
    if inativos > ativos * 0.5:
        recomendacoes.append("  • Revisar beneficiários inativos")
    
    if recomendacoes:
        for rec in recomendacoes:
            print(rec)
    else:
        print("  • Nenhuma recomendação no momento")
    
    print()
    print("=" * 70)
    print("Relatório gerado com sucesso!")
    print("=" * 70)
    
    conn.close()


if __name__ == "__main__":
    gerar_relatorio_qualidade()

