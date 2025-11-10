"""
Testes unitários para consultas.py
"""
import unittest
import sqlite3
import pandas as pd
import os
from consultas import (
    executar_consulta,
    total_doacoes,
    beneficiarios_ativos,
    projetos_ativos,
    relatorio_financeiro
)
from inicializar_banco import inicializar_banco_dados
from popular_dados_exemplo import popular_dados_exemplo


class TestConsultas(unittest.TestCase):
    """Testes para as funções de consulta"""
    
    @classmethod
    def setUpClass(cls):
        """Preparação antes de todos os testes - cria banco e dados"""
        import time
        import gc
        
        # Fecha qualquer conexão existente
        gc.collect()
        time.sleep(0.2)
        
        # Tenta remover o banco existente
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
    
    def test_executar_consulta_retorna_dataframe(self):
        """Testa se executar_consulta retorna um DataFrame"""
        query = "SELECT 1 as test"
        resultado = executar_consulta(query)
        self.assertIsInstance(resultado, pd.DataFrame)
    
    def test_executar_consulta_com_params(self):
        """Testa executar_consulta com parâmetros"""
        query = "SELECT * FROM beneficiarios WHERE id = ?"
        resultado = executar_consulta(query, params=(1,))
        self.assertIsInstance(resultado, pd.DataFrame)
    
    def test_total_doacoes_retorna_dataframe(self):
        """Testa se total_doacoes retorna DataFrame"""
        resultado = total_doacoes()
        self.assertIsInstance(resultado, pd.DataFrame)
    
    def test_total_doacoes_tem_coluna_total(self):
        """Testa se total_doacoes tem a coluna 'total'"""
        resultado = total_doacoes()
        self.assertIn('total', resultado.columns)
    
    def test_beneficiarios_ativos_retorna_dataframe(self):
        """Testa se beneficiarios_ativos retorna DataFrame"""
        resultado = beneficiarios_ativos()
        self.assertIsInstance(resultado, pd.DataFrame)
    
    def test_beneficiarios_ativos_apenas_ativos(self):
        """Testa se beneficiarios_ativos retorna apenas beneficiários ativos"""
        resultado = beneficiarios_ativos()
        if not resultado.empty:
            todos_ativos = all(resultado['ativo'] == 1)
            self.assertTrue(todos_ativos, "Deveria retornar apenas beneficiários ativos")
    
    def test_projetos_ativos_retorna_dataframe(self):
        """Testa se projetos_ativos retorna DataFrame"""
        resultado = projetos_ativos()
        self.assertIsInstance(resultado, pd.DataFrame)
    
    def test_projetos_ativos_tem_responsavel_nome(self):
        """Testa se projetos_ativos inclui nome do responsável"""
        resultado = projetos_ativos()
        if not resultado.empty:
            self.assertIn('responsavel_nome', resultado.columns)
    
    def test_relatorio_financeiro_retorna_dataframe(self):
        """Testa se relatorio_financeiro retorna DataFrame"""
        resultado = relatorio_financeiro()
        self.assertIsInstance(resultado, pd.DataFrame)
    
    def test_relatorio_financeiro_tem_colunas_corretas(self):
        """Testa se relatorio_financeiro tem as colunas corretas"""
        resultado = relatorio_financeiro()
        self.assertIn('tipo', resultado.columns)
        self.assertIn('total', resultado.columns)
    
    def test_relatorio_financeiro_tem_doacoes_e_despesas(self):
        """Testa se relatorio_financeiro inclui doações e despesas"""
        resultado = relatorio_financeiro()
        tipos = resultado['tipo'].tolist()
        self.assertIn('Doações', tipos)
        self.assertIn('Despesas', tipos)


if __name__ == '__main__':
    unittest.main()

