import sqlite3
import os
from datetime import datetime

def inicializar_banco_dados():
    """Cria o banco de dados SQLite para a ONG"""
    
    # Nome do arquivo do banco de dados
    db_name = 'ong.db'
    
    # Remove o banco existente se houver
    if os.path.exists(db_name):
        os.remove(db_name)
        print(f"Banco de dados antigo removido: {db_name}")
    
    # Conecta ao banco de dados (cria se não existir)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # 1. Tabela de Beneficiários
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS beneficiarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT UNIQUE,
            email TEXT,
            telefone TEXT,
            data_nascimento DATE,
            endereco TEXT,
            cidade TEXT,
            estado TEXT,
            cep TEXT,
            data_cadastro DATE DEFAULT (date('now')),
            ativo BOOLEAN DEFAULT 1
        )
    ''')
    
    # 2. Tabela de Voluntários
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS voluntarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT UNIQUE,
            email TEXT,
            telefone TEXT,
            data_nascimento DATE,
            area_atuacao TEXT,
            horas_semanais INTEGER,
            data_cadastro DATE DEFAULT (date('now')),
            ativo BOOLEAN DEFAULT 1
        )
    ''')
    
    # 3. Tabela de Projetos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projetos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT,
            data_inicio DATE,
            data_fim DATE,
            orcamento DECIMAL(10, 2),
            status TEXT DEFAULT 'Ativo',
            categoria TEXT,
            responsavel_id INTEGER,
            FOREIGN KEY (responsavel_id) REFERENCES voluntarios(id)
        )
    ''')
    
    # 4. Tabela de Doações
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS doacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doador_nome TEXT NOT NULL,
            doador_cpf TEXT,
            doador_email TEXT,
            valor DECIMAL(10, 2) NOT NULL,
            tipo_doacao TEXT,
            data_doacao DATE DEFAULT (date('now')),
            metodo_pagamento TEXT,
            projeto_id INTEGER,
            observacoes TEXT,
            FOREIGN KEY (projeto_id) REFERENCES projetos(id)
        )
    ''')
    
    # 5. Tabela de Atividades/Eventos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS atividades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT,
            data_atividade DATE NOT NULL,
            local TEXT,
            projeto_id INTEGER,
            responsavel_id INTEGER,
            num_participantes INTEGER,
            custo DECIMAL(10, 2),
            FOREIGN KEY (projeto_id) REFERENCES projetos(id),
            FOREIGN KEY (responsavel_id) REFERENCES voluntarios(id)
        )
    ''')
    
    # 6. Tabela de Participação (Beneficiários em Atividades)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS participacao_atividades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            beneficiario_id INTEGER NOT NULL,
            atividade_id INTEGER NOT NULL,
            data_participacao DATE DEFAULT (date('now')),
            presenca BOOLEAN DEFAULT 1,
            avaliacao TEXT,
            FOREIGN KEY (beneficiario_id) REFERENCES beneficiarios(id),
            FOREIGN KEY (atividade_id) REFERENCES atividades(id),
            UNIQUE(beneficiario_id, atividade_id)
        )
    ''')
    
    # 7. Tabela de Participação de Voluntários em Projetos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS voluntarios_projetos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            voluntario_id INTEGER NOT NULL,
            projeto_id INTEGER NOT NULL,
            funcao TEXT,
            data_inicio DATE DEFAULT (date('now')),
            data_fim DATE,
            FOREIGN KEY (voluntario_id) REFERENCES voluntarios(id),
            FOREIGN KEY (projeto_id) REFERENCES projetos(id),
            UNIQUE(voluntario_id, projeto_id)
        )
    ''')
    
    # 8. Tabela de Despesas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS despesas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor DECIMAL(10, 2) NOT NULL,
            categoria TEXT,
            data_despesa DATE DEFAULT (date('now')),
            projeto_id INTEGER,
            fornecedor TEXT,
            nota_fiscal TEXT,
            FOREIGN KEY (projeto_id) REFERENCES projetos(id)
        )
    ''')
    
    # Cria índices para melhorar performance
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_beneficiarios_cpf ON beneficiarios(cpf)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_voluntarios_cpf ON voluntarios(cpf)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_projetos_status ON projetos(status)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_doacoes_data ON doacoes(data_doacao)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_atividades_data ON atividades(data_atividade)')
    
    # Salva as alterações
    conn.commit()
    
    print(f"✓ Banco de dados criado com sucesso: {db_name}")
    print("\nTabelas criadas:")
    print("  - beneficiarios")
    print("  - voluntarios")
    print("  - projetos")
    print("  - doacoes")
    print("  - atividades")
    print("  - participacao_atividades")
    print("  - voluntarios_projetos")
    print("  - despesas")
    
    conn.close()
    return db_name

if __name__ == "__main__":
    inicializar_banco_dados()

