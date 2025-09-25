from collections import defaultdict

def reduce_function(mapped_data):
    """
    Función Reduce: Agrupa y suma los montos por clave
    """
    reduced_data = defaultdict(float)
    
    for key, monto in mapped_data:
        reduced_data[key] += monto
    
    return reduced_data
