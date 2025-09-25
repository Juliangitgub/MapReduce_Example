import concurrent.futures
from map_function import map_function
from reduce_function import reduce_function
from collections import defaultdict

class SimpleMapReduce:
    def __init__(self, num_workers=4):
        self.num_workers = num_workers
    
    def chunkify(self, data, chunk_size):
        """Divide los datos en chunks para procesamiento paralelo"""
        chunks = []
        for i in range(0, len(data), chunk_size):
            chunks.append(data[i:i + chunk_size])
        return chunks
    
    def map_phase(self, data):
        """Fase Map: Procesa chunks en paralelo"""
        print("Iniciando fase Map...")
        
        # Dividir datos en chunks
        chunk_size = max(1, len(data) // self.num_workers)
        chunks = self.chunkify(data, chunk_size)
        
        # Procesar chunks concurrentemente
        mapped_results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.num_workers) as executor:
            future_to_chunk = {executor.submit(map_function, chunk): chunk for chunk in chunks}
            
            for future in concurrent.futures.as_completed(future_to_chunk):
                try:
                    result = future.result()
                    mapped_results.extend(result)
                except Exception as e:
                    print(f"Error en fase Map: {e}")
        
        print(f"Fase Map completada. {len(mapped_results)} registros procesados.")
        return mapped_results
    
    def reduce_phase(self, mapped_data):
        """Fase Reduce: Agrupa y suma los resultados"""
        print("Iniciando fase Reduce...")
        
        # Agrupar por clave
        grouped_data = defaultdict(list)
        for key, value in mapped_data:
            grouped_data[key].append(value)
        
        # Reducir (sumar) los valores agrupados
        reduced_results = {}
        for key, values in grouped_data.items():
            reduced_results[key] = sum(values)
        
        print(f"Fase Reduce completada. {len(reduced_results)} grupos procesados.")
        return reduced_results
    
    def execute(self, data):
        """Ejecuta el proceso completo de MapReduce"""
        mapped_data = self.map_phase(data)
        reduced_data = self.reduce_phase(mapped_data)
        return reduced_data
