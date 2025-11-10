"""
Testes de validação de dados e integridade
"""
import unittest
import sqlite3
import os
from inicializar_banco import inicializar_banco_dados
from popular_dados_exemplo import popular_dados_exemplo


class TestValidacoes(unittest.TestCase):
    """Testes de validação e integridade dos dados"""
    
    @classmethod
    def setUpClass(cls):
        """Preparação antes de todos os testes"""
        import time
        import gc
        
        gc.collect()
        time.sleep(0.2)
        
        max_tentativas = 5
        for tentativa in range(max_tentativas):
            try:
                if os.path.exists('ong.db'):
                    os.remove('ong.db')
                break
            except PermissionError:
                if tentativa < max_tentativas - 1:
                    time.sleep(0.3)
                else:
                    pass
        
        inicializar_banco_dados()
        popular_dados_exemplo()
    
    @classmethod
    def tearDownClass(cls):
        """Limpeza após todos os testes"""
        import time
        import gc
        
        gc.collect()
        time.sleep(0.2)
        
        max_tentativas = 5
        for tentativa in range(max_tentativas):
            try:
                if os.path.exists('ong.db'):
                    os.remove('ong.db')
                break
            except PermissionError:
                if tentativa < max_tentativas - 1:
                    time.sleep(0.3)
                else:
                    pass
    
    def test_cpf_unico_beneficiarios(self):
        """Testa se CPF é único em beneficiários"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT cpf, COUNT(*) 
            FROM beneficiarios 
            WHERE cpf IS NOT NULL
            GROUP BY cpf 
            HAVING COUNT(*) > 1
        """)
        duplicados = cursor.fetchall()
        
        self.assertEqual(len(duplicados), 0, 
                        f"CPFs duplicados encontrados: {duplicados}")
        conn.close()
    
    def test_cpf_unico_voluntarios(self):
        """Testa se CPF é único em voluntários"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT cpf, COUNT(*) 
            FROM voluntarios 
            WHERE cpf IS NOT NULL
            GROUP BY cpf 
            HAVING COUNT(*) > 1
        """)
        duplicados = cursor.fetchall()
        
        self.assertEqual(len(duplicados), 0, 
                        f"CPFs duplicados encontrados: {duplicados}")
        conn.close()
    
    def test_foreign_keys_projetos_responsavel(self):
        """Testa integridade de foreign keys em projetos"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        # Verifica se há projetos com responsavel_id inválido
        cursor.execute("""
            SELECT p.id, p.responsavel_id 
            FROM projetos p
            LEFT JOIN voluntarios v ON p.responsavel_id = v.id
            WHERE p.responsavel_id IS NOT NULL AND v.id IS NULL
        """)
        invalidos = cursor.fetchall()
        
        self.assertEqual(len(invalidos), 0, 
                        f"Foreign keys inválidas em projetos: {invalidos}")
        conn.close()
    
    def test_foreign_keys_doacoes_projeto(self):
        """Testa integridade de foreign keys em doações"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT d.id, d.projeto_id 
            FROM doacoes d
            LEFT JOIN projetos p ON d.projeto_id = p.id
            WHERE d.projeto_id IS NOT NULL AND p.id IS NULL
        """)
        invalidos = cursor.fetchall()
        
        self.assertEqual(len(invalidos), 0, 
                        f"Foreign keys inválidas em doações: {invalidos}")
        conn.close()
    
    def test_valores_doacoes_positivos(self):
        """Testa se valores de doações são positivos"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, valor FROM doacoes WHERE valor <= 0")
        valores_invalidos = cursor.fetchall()
        
        self.assertEqual(len(valores_invalidos), 0, 
                        f"Valores negativos ou zero em doações: {valores_invalidos}")
        conn.close()
    
    def test_valores_despesas_positivos(self):
        """Testa se valores de despesas são positivos"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, valor FROM despesas WHERE valor <= 0")
        valores_invalidos = cursor.fetchall()
        
        self.assertEqual(len(valores_invalidos), 0, 
                        f"Valores negativos ou zero em despesas: {valores_invalidos}")
        conn.close()
    
    def test_campos_obrigatorios_beneficiarios(self):
        """Testa se campos obrigatórios não estão nulos"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("SELECT id FROM beneficiarios WHERE nome IS NULL")
        nulos = cursor.fetchall()
        
        self.assertEqual(len(nulos), 0, 
                        "Nome não pode ser nulo em beneficiários")
        conn.close()
    
    def test_datas_validas(self):
        """Testa se datas estão no formato correto"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        # Verifica se há datas inválidas
        cursor.execute("""
            SELECT id, data_nascimento 
            FROM beneficiarios 
            WHERE data_nascimento IS NOT NULL 
            AND date(data_nascimento) IS NULL
        """)
        datas_invalidas = cursor.fetchall()
        
        self.assertEqual(len(datas_invalidas), 0, 
                        f"Datas inválidas encontradas: {datas_invalidas}")
        conn.close()
    
    def test_unicidade_participacao_atividades(self):
        """Testa unicidade na tabela participacao_atividades"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT beneficiario_id, atividade_id, COUNT(*) 
            FROM participacao_atividades 
            GROUP BY beneficiario_id, atividade_id
            HAVING COUNT(*) > 1
        """)
        duplicados = cursor.fetchall()
        
        self.assertEqual(len(duplicados), 0, 
                        f"Participações duplicadas encontradas: {duplicados}")
        conn.close()
    
    def test_unicidade_voluntarios_projetos(self):
        """Testa unicidade na tabela voluntarios_projetos"""
        conn = sqlite3.connect('ong.db')
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT voluntario_id, projeto_id, COUNT(*) 
            FROM voluntarios_projetos 
            GROUP BY voluntario_id, projeto_id
            HAVING COUNT(*) > 1
        """)
        duplicados = cursor.fetchall()
        
        self.assertEqual(len(duplicados), 0, 
                        f"Associações duplicadas encontradas: {duplicados}")
        conn.close()


if __name__ == '__main__':
    unittest.main()

