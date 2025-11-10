"""
Script para executar todos os testes de QA
"""
import unittest
import sys
import os


def executar_testes():
    """Executa todos os testes de QA"""
    
    print("=" * 70)
    print("EXECUTANDO TESTES DE QUALIDADE E GARANTIA (QA)")
    print("=" * 70)
    print()
    
    # Carrega todos os testes
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Adiciona testes de cada módulo
    try:
        from test_inicializar_banco import TestInicializarBanco
        suite.addTests(loader.loadTestsFromTestCase(TestInicializarBanco))
        print("✓ Testes de inicialização do banco carregados")
    except ImportError as e:
        print(f"⚠️  Erro ao carregar testes de inicialização: {e}")
    
    try:
        from test_consultas import TestConsultas
        suite.addTests(loader.loadTestsFromTestCase(TestConsultas))
        print("✓ Testes de consultas carregados")
    except ImportError as e:
        print(f"⚠️  Erro ao carregar testes de consultas: {e}")
    
    try:
        from test_validacoes import TestValidacoes
        suite.addTests(loader.loadTestsFromTestCase(TestValidacoes))
        print("✓ Testes de validação carregados")
    except ImportError as e:
        print(f"⚠️  Erro ao carregar testes de validação: {e}")
    
    print()
    print("-" * 70)
    print()
    
    # Executa os testes
    runner = unittest.TextTestRunner(verbosity=2)
    resultado = runner.run(suite)
    
    print()
    print("=" * 70)
    print("RESUMO DOS TESTES")
    print("=" * 70)
    print(f"Testes executados: {resultado.testsRun}")
    print(f"Sucessos: {resultado.testsRun - len(resultado.failures) - len(resultado.errors)}")
    print(f"Falhas: {len(resultado.failures)}")
    print(f"Erros: {len(resultado.errors)}")
    
    if resultado.failures:
        print("\nFalhas:")
        for test, traceback in resultado.failures:
            print(f"  ❌ {test}")
    
    if resultado.errors:
        print("\nErros:")
        for test, traceback in resultado.errors:
            print(f"  ❌ {test}")
    
    if resultado.wasSuccessful():
        print("\n✓ Todos os testes passaram!")
        return 0
    else:
        print("\n❌ Alguns testes falharam!")
        return 1


if __name__ == "__main__":
    sys.exit(executar_testes())

