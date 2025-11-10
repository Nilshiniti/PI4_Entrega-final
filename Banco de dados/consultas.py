import sqlite3
import pandas as pd

def executar_consulta(query, params=None):
    """Executa uma consulta e retorna um DataFrame"""
    conn = sqlite3.connect('ong.db')
    
    if params:
        df = pd.read_sql_query(query, conn, params=params)
    else:
        df = pd.read_sql_query(query, conn)
    
    conn.close()
    return df

# Exemplos de consultas úteis

def total_doacoes():
    """Retorna o total de doações recebidas"""
    query = "SELECT SUM(valor) as total FROM doacoes"
    return executar_consulta(query)

def beneficiarios_ativos():
    """Lista todos os beneficiários ativos"""
    query = "SELECT * FROM beneficiarios WHERE ativo = 1"
    return executar_consulta(query)

def projetos_ativos():
    """Lista todos os projetos ativos"""
    query = """
        SELECT p.*, v.nome as responsavel_nome 
        FROM projetos p
        LEFT JOIN voluntarios v ON p.responsavel_id = v.id
        WHERE p.status = 'Ativo'
    """
    return executar_consulta(query)

def relatorio_financeiro():
    """Relatório financeiro: doações vs despesas"""
    query = """
        SELECT 
            'Doações' as tipo,
            SUM(valor) as total
        FROM doacoes
        UNION ALL
        SELECT 
            'Despesas' as tipo,
            SUM(valor) as total
        FROM despesas
    """
    return executar_consulta(query)

if __name__ == "__main__":
    print("Total de Doações:")
    print(total_doacoes())
    print("\nBeneficiários Ativos:")
    print(beneficiarios_ativos())
    print("\nProjetos Ativos:")
    print(projetos_ativos())
    print("\nRelatório Financeiro:")
    print(relatorio_financeiro())

