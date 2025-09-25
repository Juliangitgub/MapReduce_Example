def map_function(chunk):
    """
    Función Map: Procesa un chunk de datos y emite pares clave-valor
    """
    results = []
    
    for line in chunk:
        # Simulamos parsing de datos (en realidad vendría de CSV/JSON)
        # Formato: fecha,region,producto,categoria,monto
        try:
            parts = line.strip().split(',')
            if len(parts) >= 5:
                fecha = parts[0]
                region = parts[1]
                categoria = parts[3]
                monto = float(parts[4])
                
                # Extraer año de la fecha (formato: YYYY-MM-DD)
                año = fecha.split('-')[0]
                
                # Emitir clave: (region, año, categoria), valor: monto
                key = (region, año, categoria)
                results.append((key, monto))
        except (ValueError, IndexError):
            # Saltar líneas corruptas
            continue
    
    return results
