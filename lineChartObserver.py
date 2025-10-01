from observer import Observer
import matplotlib.pyplot as plt
import numpy as np

class LineChartObserver(Observer):
    def __init__(self, name="Line Chart Observer"):
        self.name = name
        self.figure = None
        self.axes = None
    
    def update(self, subject):
        """Atualiza o gráfico de linhas quando os dados da tabela mudam"""
        print(f"{self.name} atualizando gráfico de linhas...")
        self.generate_line_chart(subject)
    
    def generate_line_chart(self, table):
        """Gera gráfico de linhas onde cada registro tem sua própria linha"""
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
        
        # Eixo X - anos
        years = list(range(1, max_years + 1))
        
        # Cores para cada produto
        colors = plt.cm.tab10(np.linspace(0, 1, len(products)))
        
        # Plotar linha para cada produto
        for i, product in enumerate(products):
            values = table.data[product][:]
            # Completar com zeros se necessário
            while len(values) < max_years:
                values.append(0)
            
            plt.plot(years, values, marker='o', linewidth=2, 
                    label=product, color=colors[i], markersize=6)
        
        # Configurar gráfico
        plt.xlabel('Anos')
        plt.ylabel('Quantidade')
        plt.title(f'Gráfico de Linhas - {table.name}')
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.grid(True, alpha=0.3)
        plt.xticks(years)
        plt.tight_layout()
        
        # Mostrar gráfico
        plt.show()
        print(f"Gráfico de linhas atualizado com {len(products)} produtos e {max_years} anos")