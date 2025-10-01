# Sistema de Gráficos com Observer Pattern

Este projeto implementa um sistema de visualização de dados usando o padrão Observer, onde os gráficos são automaticamente atualizados quando os dados da tabela são modificados.

## Estrutura do Projeto

- **subject.py**: Interface base para o padrão Observer
- **observer.py**: Interface do observador
- **table.py**: Classe Table que herda de Subject e gerencia os dados
- **barChartObserver.py**: Observer que gera gráfico de barras por produto
- **lineChartObserver.py**: Observer que gera gráfico de linhas por produto  
- **totalBarChartObserver.py**: Observer que gera gráfico de totais por ano
- **main.py**: Demonstração do sistema

## Funcionalidades

### Tipos de Gráficos

1. **Gráfico de Barras por Produto**: Mostra cada produto com suas quantidades por ano
2. **Gráfico de Linhas**: Cada registro/produto tem sua própria linha ao longo dos anos
3. **Gráfico de Totais**: Mostra a quantidade total de todos os produtos por ano

### Operações na Tabela

- `add_record(name, values)`: Adiciona novo registro
- `update_record(name, values)`: Atualiza registro existente
- `remove_record(name)`: Remove registro
- `update_value(name, year_index, value)`: Atualiza valor específico
- `get_total_by_year()`: Calcula totais por ano

## Instalação

1. Instalar dependências:
```bash
pip install -r requirements.txt
```

## Uso

### Exemplo Básico

```python
from table import Table
from barChartObserver import BarChartObserver

# Criar tabela
table = Table("Vendas")

# Criar e anexar observador
chart = BarChartObserver()
table.attach(chart)

# Adicionar dados (gráfico será atualizado automaticamente)
table.add_record("Produto A", [10, 20, 30])
table.add_record("Produto B", [5, 15, 25])
```

### Executar Demonstração

```bash
python main.py
```

## Estrutura dos Dados

Os dados são armazenados como um dicionário onde:
- **Chave**: Nome do produto/registro
- **Valor**: Lista de quantidades por ano

Exemplo:
```python
{
    'Produto A': [10, 20, 30],  # Ano 1: 10, Ano 2: 20, Ano 3: 30
    'Produto B': [5, 15, 25],   # Ano 1: 5,  Ano 2: 15, Ano 3: 25
}
```

## Padrão Observer

O sistema usa o padrão Observer onde:
- **Subject (Table)**: Notifica observadores quando dados mudam
- **Observer (Gráficos)**: Recebem notificações e atualizam visualizações
- **Benefício**: Separação de responsabilidades e atualizações automáticas

## Sem Matplotlib

Se o matplotlib não estiver instalado, o sistema executará uma versão simplificada que apenas imprime os dados no console.