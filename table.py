from subject import Subject

class Table(Subject):
    def __init__(self, name):
        super().__init__()
        self.name = name
        # Map  colunas da tabela
        # Nome de registro | Quantidade dele no ano 1 | Quantidade dele no ano 2 | Quantidade dele no ano 3 | ...
        self.data = {}
        # ex: {'Registro1': [10, 20, 30], 'Registro2': [5, 15, 25]}
    
    def add_record(self, record_name, values):
        """Adiciona um novo registro à tabela"""
        self.data[record_name] = values[:]
        self.notify()
    
    def update_record(self, record_name, values):
        """Atualiza um registro existente"""
        if record_name in self.data:
            self.data[record_name] = values[:]
            self.notify()
    
    def remove_record(self, record_name):
        """Remove um registro da tabela"""
        if record_name in self.data:
            del self.data[record_name]
            self.notify()
    
    def update_value(self, record_name, year_index, value):
        """Atualiza um valor específico de um registro"""
        if record_name in self.data and 0 <= year_index < len(self.data[record_name]):
            self.data[record_name][year_index] = value
            self.notify()
    
    def get_total_by_year(self):
        """Retorna o total de registros por ano"""
        if not self.data:
            return []
        
        years_count = max(len(values) for values in self.data.values()) if self.data else 0
        totals = [0] * years_count
        
        for values in self.data.values():
            for i, value in enumerate(values):
                if i < years_count:
                    totals[i] += value
        
        return totals