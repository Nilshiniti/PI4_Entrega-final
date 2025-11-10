import sqlite3
from datetime import datetime, timedelta

def popular_dados_exemplo():
    """Popula o banco de dados com dados de exemplo"""
    
    conn = sqlite3.connect('ong.db')
    cursor = conn.cursor()
    
    # Beneficiários de exemplo
    beneficiarios = [
        ('João Silva', '12345678900', 'joao@email.com', '11999999999', '1990-05-15', 'Rua A, 100', 'São Paulo', 'SP', '01234-567', 1),
        ('Maria Santos', '98765432100', 'maria@email.com', '11988888888', '1985-08-20', 'Rua B, 200', 'São Paulo', 'SP', '01234-568', 1),
        ('Pedro Oliveira', '11122233344', 'pedro@email.com', '11977777777', '1992-03-10', 'Rua C, 300', 'São Paulo', 'SP', '01234-569', 1),
    ]
    
    cursor.executemany('''
        INSERT INTO beneficiarios (nome, cpf, email, telefone, data_nascimento, endereco, cidade, estado, cep, ativo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', beneficiarios)
    
    # Voluntários de exemplo
    voluntarios = [
        ('Ana Costa', '55566677788', 'ana@email.com', '11966666666', '1988-11-25', 'Educação', 10, 1),
        ('Carlos Mendes', '22233344455', 'carlos@email.com', '11955555555', '1980-07-12', 'Administração', 15, 1),
        ('Julia Ferreira', '33344455566', 'julia@email.com', '11944444444', '1995-02-18', 'Saúde', 8, 1),
    ]
    
    cursor.executemany('''
        INSERT INTO voluntarios (nome, cpf, email, telefone, data_nascimento, area_atuacao, horas_semanais, ativo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', voluntarios)
    
    # Projetos de exemplo
    projetos = [
        ('Projeto Educação Básica', 'Apoio educacional para crianças carentes', '2024-01-01', '2024-12-31', 50000.00, 'Ativo', 'Educação', 1),
        ('Projeto Saúde Comunitária', 'Atendimento médico básico em comunidades', '2024-02-01', '2024-11-30', 75000.00, 'Ativo', 'Saúde', 3),
        ('Projeto Alimentação', 'Distribuição de cestas básicas', '2024-01-15', '2024-12-15', 30000.00, 'Ativo', 'Assistência Social', 2),
    ]
    
    cursor.executemany('''
        INSERT INTO projetos (nome, descricao, data_inicio, data_fim, orcamento, status, categoria, responsavel_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', projetos)
    
    # Doações de exemplo
    doacoes = [
        ('Empresa XYZ', '12345678000190', 'contato@empresaxyz.com', 10000.00, 'Monetária', '2024-01-10', 'Transferência', 1, 'Doação para projeto de educação'),
        ('Fulano de Tal', '99988877766', 'fulano@email.com', 500.00, 'Monetária', '2024-01-15', 'PIX', 1, None),
        ('Cicrano Silva', '88877766655', 'cicrano@email.com', 2500.00, 'Monetária', '2024-02-01', 'Cartão', 2, None),
    ]
    
    cursor.executemany('''
        INSERT INTO doacoes (doador_nome, doador_cpf, doador_email, valor, tipo_doacao, data_doacao, metodo_pagamento, projeto_id, observacoes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', doacoes)
    
    # Atividades de exemplo
    atividades = [
        ('Aula de Matemática', 'Aula básica de matemática para crianças', '2024-03-15', 'Escola Comunitária', 1, 1, 25, 500.00),
        ('Consulta Médica', 'Consulta médica preventiva', '2024-03-20', 'Posto de Saúde', 2, 3, 30, 800.00),
        ('Distribuição de Cestas', 'Entrega de cestas básicas', '2024-03-25', 'Sede da ONG', 3, 2, 50, 1200.00),
    ]
    
    cursor.executemany('''
        INSERT INTO atividades (nome, descricao, data_atividade, local, projeto_id, responsavel_id, num_participantes, custo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', atividades)
    
    # Participações de exemplo
    participacoes = [
        (1, 1, 1, 'Bom desempenho'),
        (2, 1, 1, None),
        (1, 2, 1, 'Compareceu'),
        (3, 3, 1, None),
    ]
    
    cursor.executemany('''
        INSERT INTO participacao_atividades (beneficiario_id, atividade_id, presenca, avaliacao)
        VALUES (?, ?, ?, ?)
    ''', participacoes)
    
    # Voluntários em projetos
    voluntarios_projetos = [
        (1, 1, 'Coordenador', '2024-01-01', None),
        (2, 1, 'Assistente', '2024-01-01', None),
        (3, 2, 'Coordenador', '2024-02-01', None),
        (1, 3, 'Assistente', '2024-01-15', None),
    ]
    
    cursor.executemany('''
        INSERT INTO voluntarios_projetos (voluntario_id, projeto_id, funcao, data_inicio, data_fim)
        VALUES (?, ?, ?, ?, ?)
    ''', voluntarios_projetos)
    
    # Despesas de exemplo
    despesas = [
        ('Material escolar', 1500.00, 'Material', '2024-03-01', 1, 'Papelaria ABC', 'NF001'),
        ('Medicamentos', 2000.00, 'Saúde', '2024-03-05', 2, 'Farmácia XYZ', 'NF002'),
        ('Alimentos', 2500.00, 'Alimentação', '2024-03-10', 3, 'Supermercado DEF', 'NF003'),
    ]
    
    cursor.executemany('''
        INSERT INTO despesas (descricao, valor, categoria, data_despesa, projeto_id, fornecedor, nota_fiscal)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', despesas)
    
    conn.commit()
    conn.close()
    
    print("✓ Dados de exemplo inseridos com sucesso!")

if __name__ == "__main__":
    popular_dados_exemplo()

