from table import Table
from barChartObserver import BarChartObserver
from lineChartObserver import LineChartObserver
from totalBarChartObserver import TotalBarChartObserver

def main():
    print("=== Sistema de Gráficos com Observer Pattern ===\n")
    
    # Criar tabela
    table = Table("Vendas por Produto")
    
    # Criar observadores (gráficos)
    bar_chart = BarChartObserver("Gráfico de Barras por Produto")
    line_chart = LineChartObserver("Gráfico de Linhas por Produto")
    total_chart = TotalBarChartObserver("Gráfico de Totais por Ano")
    
    # Anexar observadores à tabela
    table.attach(bar_chart)
    table.attach(line_chart)
    table.attach(total_chart)
    
    print("Observadores anexados à tabela!")
    print("Todos os gráficos serão atualizados automaticamente quando os dados mudarem.\n")
    
    # Demonstração 1: Adicionar dados iniciais
    print("1. Adicionando dados iniciais...")
    table.add_record("Produto A", [10, 20, 30])
    table.add_record("Produto B", [5, 15, 25])
    table.add_record("Produto C", [8, 12, 18])
    
    print("\n" + "="*50 + "\n")
    
    # Demonstração 2: Atualizar um registro
    print("2. Atualizando Produto B...")
    table.update_record("Produto B", [7, 18, 28])
    
    print("\n" + "="*50 + "\n")
    
    # Demonstração 3: Adicionar novo produto
    print("3. Adicionando novo produto...")
    table.add_record("Produto D", [12, 22, 32])
    
    print("\n" + "="*50 + "\n")
    
    # Demonstração 4: Atualizar valor específico
    print("4. Atualizando valor específico (Produto A, Ano 2)...")
    table.update_value("Produto A", 1, 35)  # Ano 2 (índice 1)
    
    print("\n" + "="*50 + "\n")
    
    # Demonstração 5: Remover produto
    print("5. Removendo Produto C...")
    table.remove_record("Produto C")
    
    print("\n" + "="*50 + "\n")
    
    # Mostrar dados finais
    print("Dados finais da tabela:")
    for product, values in table.data.items():
        print(f"  {product}: {values}")
    
    totals = table.get_total_by_year()
    print(f"Totais por ano: {totals}")
    
    print("\n=== Demonstração concluída! ===")

def demo_without_matplotlib():
    """Demonstração sem gráficos visuais, apenas com prints"""
    print("=== Demo sem Matplotlib (apenas logs) ===\n")
    
    # Criar observador simples que apenas imprime
    class SimpleObserver:
        def __init__(self, name):
            self.name = name
        
        def update(self, subject):
            print(f"[{self.name}] Dados atualizados!")
            print(f"  Tabela: {subject.name}")
            print(f"  Registros: {len(subject.data)}")
            for product, values in subject.data.items():
                print(f"    {product}: {values}")
            print(f"  Totais por ano: {subject.get_total_by_year()}")
            print()
    
    # Criar tabela e observador
    table = Table("Vendas")
    observer = SimpleObserver("Observer Simples")
    table.attach(observer)
    
    # Demonstrar funcionamento
    table.add_record("Produto X", [100, 200, 300])
    table.add_record("Produto Y", [50, 150, 250])
    table.update_record("Produto X", [110, 220, 330])

if __name__ == "__main__":
    try:
        # Tentar executar com matplotlib
        main()
    except ImportError as e:
        print(f"Matplotlib não encontrado: {e}")
        print("Executando demonstração simplificada...\n")
        demo_without_matplotlib()