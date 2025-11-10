# Quality Assurance (QA) - Documentação

## 📋 Visão Geral

Este projeto inclui uma estrutura completa de Quality Assurance (QA) para garantir a qualidade dos dados, integridade do banco de dados e funcionamento correto das funcionalidades.

## 📁 Estrutura de Arquivos

### Testes

- **`test_inicializar_banco.py`**: Testes unitários para a inicialização do banco de dados
  - Validação de criação do banco
  - Verificação de tabelas
  - Teste de índices
  - Verificação de foreign keys
  - Validação de estrutura de tabelas

- **`test_consultas.py`**: Testes para as funções de consulta
  - Validação de retorno de DataFrames
  - Teste de consultas com parâmetros
  - Validação de dados retornados
  - Teste de funções específicas (total_doacoes, beneficiarios_ativos, etc.)

- **`test_validacoes.py`**: Testes de validação e integridade
  - Unicidade de CPF
  - Integridade de foreign keys
  - Valores positivos em doações e despesas
  - Campos obrigatórios
  - Validação de datas
  - Unicidade em tabelas relacionais

### Relatórios

- **`relatorio_qualidade.py`**: Gera relatório completo de qualidade
  - Estatísticas gerais
  - Validações de integridade
  - Análise de dados
  - Cobertura de dados
  - Recomendações

- **`run_tests.py`**: Script para executar todos os testes

## 🚀 Como Usar

### Executar Todos os Testes

```bash
python run_tests.py
```

### Executar Testes Específicos

```bash
# Testes de inicialização
python -m unittest test_inicializar_banco

# Testes de consultas
python -m unittest test_consultas

# Testes de validação
python -m unittest test_validacoes
```

### Gerar Relatório de Qualidade

```bash
python relatorio_qualidade.py
```

### Executar Testes com Verbosidade Detalhada

```bash
python -m unittest -v test_inicializar_banco
```

## 📊 Tipos de Testes

### 1. Testes Unitários
Testam funções individuais isoladamente:
- Criação de banco de dados
- Estrutura de tabelas
- Funções de consulta

### 2. Testes de Integração
Testam a interação entre componentes:
- Relacionamentos entre tabelas
- Foreign keys
- Consultas complexas

### 3. Testes de Validação
Verificam a integridade e qualidade dos dados:
- Unicidade de dados
- Valores válidos
- Campos obrigatórios
- Relacionamentos

## ✅ Cobertura de Testes

### Tabelas Testadas
- ✅ beneficiarios
- ✅ voluntarios
- ✅ projetos
- ✅ doacoes
- ✅ atividades
- ✅ participacao_atividades
- ✅ voluntarios_projetos
- ✅ despesas

### Funcionalidades Testadas
- ✅ Inicialização do banco
- ✅ Consultas SQL
- ✅ Integridade referencial
- ✅ Validação de dados
- ✅ Índices
- ✅ Constraints

## 🔍 Validações Realizadas

1. **CPF Único**: Verifica se não há CPFs duplicados
2. **Foreign Keys**: Valida integridade referencial
3. **Valores Positivos**: Doações e despesas devem ser > 0
4. **Campos Obrigatórios**: Nome, valores, etc. não podem ser NULL
5. **Datas Válidas**: Formato de data correto
6. **Unicidade**: Restrições UNIQUE funcionando

## 📈 Métricas de Qualidade

O relatório de qualidade fornece:
- Estatísticas de registros por tabela
- Taxa de cobertura de dados (CPF, email, etc.)
- Identificação de problemas
- Recomendações de melhoria

## 🛠️ Troubleshooting

### Erro: "PermissionError: O arquivo já está sendo usado"
- Aguarde alguns segundos e tente novamente
- Feche conexões abertas no banco de dados
- Os testes incluem retry automático

### Testes Falhando
1. Verifique se o banco de dados existe
2. Execute `python inicializar_banco.py` antes dos testes
3. Execute `python popular_dados_exemplo.py` para ter dados de teste

## 📝 Boas Práticas

1. **Execute os testes antes de commitar**
2. **Gere relatório de qualidade regularmente**
3. **Corrija problemas identificados nos relatórios**
4. **Mantenha a cobertura de testes alta**

## 🔄 Integração Contínua

Os testes podem ser integrados em pipelines CI/CD:
- Execute antes de cada deploy
- Bloquear merge se testes falharem
- Gerar relatórios automaticamente

## 📞 Suporte

Em caso de dúvidas sobre os testes ou QA:
1. Consulte esta documentação
2. Execute `python relatorio_qualidade.py` para diagnóstico
3. Verifique logs de erro dos testes

---

**Última atualização**: 02/11/2025

