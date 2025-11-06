# 🏦 Sistema Bancário em Python

Sistema bancário desenvolvido em Python como parte do desafio DIO, implementando funcionalidades essenciais de um banco como criação de contas, depósitos, saques e extratos.

## ✨ Funcionalidades

### 👤 Usuários
- Criar novo usuário
- Validação de CPF (evita duplicidade)
- Armazenamento de dados como nome, CPF e data de nascimento

### 💳 Contas
- Criar conta corrente/poupança
- Vincular conta a um usuário existente
- Validações para evitar contas duplicadas
- Listagem de todas as contas

### 💰 Operações Bancárias
- **Depósito**
  - Valor positivo
  - Atualização de saldo imediata
  - Registro no extrato
  
- **Saque**
  - Limite por operação
  - Limite diário de saques
  - Validação de saldo
  - Registro no extrato
  
- **Extrato**
  - Listagem de todas as operações
  - Saldo atual
  - Formatação monetária

## 🚀 Como Usar

1. Execute o programa:
```bash
python desafio.py
```

2. Use o menu interativo:
```
[d] Depositar
[s] Sacar
[e] Extrato
[nu] Novo usuário
[nc] Nova conta
[lc] Listar contas
[q] Sair
```

3. Siga as instruções na tela para cada operação

## 🔍 Exemplos

### Criar Novo Usuário
```
=> nu
Nome do usuário: João Silva
CPF: 12345678900
Data de nascimento (opcional): 01/01/1990
```

### Criar Nova Conta
```
=> nc
Informe o CPF do titular da conta: 12345678900
Agência: 0001
Número da conta: 12345-6
Tipo (corrente/poupança) [corrente]: corrente
```

### Realizar Depósito
```
=> d
Selecione a conta para depósito: 1
Informe o valor do depósito: 500.00
```

## 🛠️ Tecnologias Utilizadas

- Python 3.x
- Estruturas de dados nativas (dicionários e listas)
- Programação orientada a funções
- Validações e tratamento de exceções

## ✅ Boas Práticas Implementadas

- Validação de dados de entrada
- Feedback claro ao usuário
- Código organizado em funções
- Documentação das funções
- Evita duplicidade de dados
- Formatação adequada de valores monetários

## 🤝 Contribuindo

Sinta-se à vontade para contribuir com este projeto. Algumas ideias:
- Persistência de dados em arquivo
- Interface gráfica
- Mais tipos de contas
- Transferências entre contas
- Investimentos

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.