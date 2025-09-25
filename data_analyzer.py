def analyze_trends(reduced_data, año_actual, año_anterior):
    """
    Analiza las tendencias de crecimiento interanual
    """
    # Agrupar datos por región y categoría
    ventas_por_region = {}
    
    for (region, año, categoria), monto in reduced_data.items():
        if region not in ventas_por_region:
            ventas_por_region[region] = {}
        if categoria not in ventas_por_region[region]:
            ventas_por_region[region][categoria] = {'actual': 0, 'anterior': 0}
        
        if año == año_actual:
            ventas_por_region[region][categoria]['actual'] += monto
        elif año == año_anterior:
            ventas_por_region[region][categoria]['anterior'] += monto
    
    # Calcular crecimiento interanual
    tendencias = {}
    
    for region, categorias in ventas_por_region.items():
        tendencias_region = []
        
        for categoria, ventas in categorias.items():
            ventas_anterior = ventas['anterior']
            ventas_actual = ventas['actual']
            
            if ventas_anterior > 0:
                crecimiento = ((ventas_actual - ventas_anterior) / ventas_anterior) * 100
            else:
                crecimiento = float('inf') if ventas_actual > 0 else 0
            
            tendencias_region.append({
                'categoria': categoria,
                'crecimiento': crecimiento,
                'ventas_actual': ventas_actual,
                'ventas_anterior': ventas_anterior
            })
        
        # Ordenar por crecimiento descendente y tomar top 5
        tendencias_region.sort(key=lambda x: x['crecimiento'], reverse=True)
        tendencias[region] = tendencias_region[:5]
    
    return tendencias
