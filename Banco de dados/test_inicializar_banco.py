"""
Testes unitários para inicializar_banco.py
"""
import unittest
import sqlite3
import os
import tempfile
from inicializar_banco import inicializar_banco_dados


class TestInicializarBanco(unittest.TestCase):
    """Testes para a função de inicialização do banco de dados"""
    
    def setUp(self):
        """Preparação antes de cada teste"""
        self.temp_dir = tempfile.mkdtemp()
        self.original_db = 'ong.db'
        
    def tearDown(self):
        """Limpeza após cada teste"""
        # Garante que todas as conexões foram fechadas
        import gc
        gc.collect()
        import time
        time.sleep(0.1)
        
        # Tenta remover o arquivo
        max_tentativas = 5
        for tentativa in range(max_tentativas):
            try:
                if os.path.exists(self.original_db):
                    os.remove(self.original_db)
                break
            except PermissionError:
                if tentativa < max_tentativas - 1:
                    time.sleep(0.2)
                else:
                    pass  # Ignora erro na última tentativa
    
    def test_banco_foi_criado(self):
        """Testa se o banco de dados foi criado"""
        db_name = inicializar_banco_dados()
        self.assertTrue(os.path.exists(db_name), "Banco de dados não foi criado")
    
    def test_todas_tabelas_foram_criadas(self):
        """Testa se todas as tabelas necessárias foram criadas"""
        inicializar_banco_dados()
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        tabelas_esperadas = [
            'beneficiarios',
            'voluntarios',
            'projetos',
            'doacoes',
            'atividades',
            'participacao_atividades',
            'voluntarios_projetos',
            'despesas'
        ]
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tabelas_criadas = [row[0] for row in cursor.fetchall()]
        
        for tabela in tabelas_esperadas:
            self.assertIn(tabela, tabelas_criadas, f"Tabela {tabela} não foi criada")
        
        conn.close()
    
    def test_estrutura_tabela_beneficiarios(self):
        """Testa a estrutura da tabela beneficiarios"""
        inicializar_banco_dados()
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("PRAGMA table_info(beneficiarios)")
        colunas = {row[1]: row[2] for row in cursor.fetchall()}
        
        self.assertIn('id', colunas)
        self.assertIn('nome', colunas)
        self.assertIn('cpf', colunas)
        self.assertIn('email', colunas)
        self.assertIn('ativo', colunas)
        
        # Verifica se nome é NOT NULL
        cursor.execute("PRAGMA table_info(beneficiarios)")
        info = cursor.fetchall()
        for col in info:
            if col[1] == 'nome':
                self.assertTrue(col[3] == 1, "Campo nome deve ser NOT NULL")
        
        conn.close()
    
    def test_indices_foram_criados(self):
        """Testa se os índices foram criados"""
        inicializar_banco_dados()
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        indices_esperados = [
            'idx_beneficiarios_cpf',
            'idx_voluntarios_cpf',
            'idx_projetos_status',
            'idx_doacoes_data',
            'idx_atividades_data'
        ]
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='index' AND name LIKE 'idx_%'")
        indices_criados = [row[0] for row in cursor.fetchall()]
        
        for indice in indices_esperados:
            self.assertIn(indice, indices_criados, f"Índice {indice} não foi criado")
        
        conn.close()
    
    def test_foreign_keys_estao_configuradas(self):
        """Testa se as foreign keys estão configuradas"""
        inicializar_banco_dados()
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        # Verifica foreign keys nas tabelas
        cursor.execute("PRAGMA foreign_key_list(projetos)")
        fk_projetos = cursor.fetchall()
        self.assertGreater(len(fk_projetos), 0, "Foreign keys em projetos não configuradas")
        
        cursor.execute("PRAGMA foreign_key_list(doacoes)")
        fk_doacoes = cursor.fetchall()
        self.assertGreater(len(fk_doacoes), 0, "Foreign keys em doacoes não configuradas")
        
        conn.close()
    
    def test_banco_pode_ser_recriado(self):
        """Testa se o banco pode ser recriado sem erros"""
        inicializar_banco_dados()
        db_name = inicializar_banco_dados()  # Recriar
        self.assertTrue(os.path.exists(db_name))
        
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        count = cursor.fetchone()[0]
        self.assertEqual(count, 8, "Deve haver 8 tabelas")
        conn.close()


if __name__ == '__main__':
    unittest.main()

