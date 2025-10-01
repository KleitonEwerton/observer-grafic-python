from observer import Observer
import matplotlib.pyplot as plt

class TotalBarChartObserver(Observer):
    def __init__(self, name="Total Bar Chart Observer"):
        self.name = name
        self.figure = None
        self.axes = None
    
    def update(self, subject):
        """Atualiza o gráfico de barras de totais quando os dados da tabela mudam"""
        print(f"{self.name} atualizando gráfico de totais por ano...")
        self.generate_total_bar_chart(subject)
    
    def generate_total_bar_chart(self, table):
        """Gera gráfico de barras com quantidade total de registros por ano"""
        if not table.data:
            print("Nenhum dado disponível para gerar o gráfico")
            return
        
        # Obter totais por ano
        totals = table.get_total_by_year()
        
        if not totals:
            print("Nenhum dado de totais disponível")
            return
        
        # Preparar dados
        years = [f'Ano {i+1}' for i in range(len(totals))]
        
        # Criar figura
        plt.figure(figsize=(10, 6))
        
        # Criar gráfico de barras
        bars = plt.bar(years, totals, color='steelblue', alpha=0.7, edgecolor='navy')
        
        # Adicionar valores no topo das barras
        for bar, total in zip(bars, totals):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(totals)*0.01,
                    str(total), ha='center', va='bottom', fontweight='bold')
        
        # Configurar gráfico
        plt.xlabel('Anos')
        plt.ylabel('Quantidade Total')
        plt.title(f'Total de Registros por Ano - {table.name}')
        plt.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        
        # Mostrar gráfico
        plt.show()
        print(f"Gráfico de totais atualizado com {len(totals)} anos")