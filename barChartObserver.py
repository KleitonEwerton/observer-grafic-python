from observer import Observer
import matplotlib.pyplot as plt
import numpy as np

class BarChartObserver(Observer):
    def __init__(self, name="Bar Chart Observer"):
        self.name = name
        self.figure = None
        self.axes = None
    
    def update(self, subject):
        """Atualiza o gráfico de barras quando os dados da tabela mudam"""
        print(f"{self.name} atualizando gráfico de barras...")
        self.generate_bar_chart(subject)
    
    def generate_bar_chart(self, table):
        """Gera gráfico de barras mostrando cada produto com suas quantidades por ano"""
        if not table.data:
            print("Nenhum dado disponível para gerar o gráfico")
            return
        
        # Preparar dados
        products = list(table.data.keys())
        max_years = max(len(values) for values in table.data.values()) if table.data else 0
        
        if max_years == 0:
            print("Nenhum dado de anos disponível")
            return
        
        # Criar figura
        plt.figure(figsize=(12, 6))
        
        # Configurar posições das barras
        x_pos = np.arange(len(products))
        bar_width = 0.8 / max_years
        
        # Cores para cada ano
        colors = plt.cm.Set3(np.linspace(0, 1, max_years))
        
        # Plotar barras para cada ano
        for year_idx in range(max_years):
            values = []
            for product in products:
                if year_idx < len(table.data[product]):
                    values.append(table.data[product][year_idx])
                else:
                    values.append(0)
            
            plt.bar(x_pos + year_idx * bar_width, values, 
                   bar_width, label=f'Ano {year_idx + 1}', 
                   color=colors[year_idx], alpha=0.8)
        
        # Configurar gráfico
        plt.xlabel('Produtos/Registros')
        plt.ylabel('Quantidade')
        plt.title(f'Gráfico de Barras - {table.name}')
        plt.xticks(x_pos + bar_width * (max_years - 1) / 2, products, rotation=45)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        # Mostrar gráfico
        plt.show()
        print(f"Gráfico de barras atualizado com {len(products)} produtos e {max_years} anos")