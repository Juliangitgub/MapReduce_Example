from map_reduce_engine import SimpleMapReduce
from data_analyzer import analyze_trends
import random
from datetime import datetime

def generate_sample_data(num_records=1000):
    """
    Genera datos de ejemplo para pruebas
    """
    regions = ['Norte', 'Sur', 'Este', 'Oeste', 'Centro']
    categorias = ['Electrónicos', 'Ropa', 'Alimentos', 'Hogar', 'Deportes', 'Libros']
    
    data = []
    for i in range(num_records):
        fecha = f"202{random.randint(2,3)}-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
        region = random.choice(regions)
        producto = f"Producto_{random.randint(1,100)}"
        categoria = random.choice(categorias)
        monto = round(random.uniform(10, 1000), 2)
        
        data.append(f"{fecha},{region},{producto},{categoria},{monto}")
    
    return data

def main():
    print("=== Análisis de Tendencias de Ventas con MapReduce ===\n")
    
    # Generar datos de ejemplo
    print("Generando datos de ejemplo...")
    sample_data = generate_sample_data(50000)
    print(f"Datos generados: {len(sample_data)} registros")
    
    # Configurar y ejecutar MapReduce
    map_reduce = SimpleMapReduce(num_workers=4)
    
    start_time = datetime.now()
    resultados = map_reduce.execute(sample_data)
    end_time = datetime.now()
    
    print(f"\nTiempo de procesamiento: {(end_time - start_time).total_seconds():.2f} segundos")
    
    # Analizar tendencias
    print("\nAnalizando tendencias...")
    tendencias = analyze_trends(resultados, "2023", "2022")
    
    # Mostrar resultados
    print("\n=== TOP 5 CATEGORÍAS CON MAYOR CRECIMIENTO POR REGIÓN ===")
    
    for region, categorias in tendencias.items():
        print(f"\n🔹 REGIÓN: {region}")
        print("-" * 50)
        
        for i, cat_data in enumerate(categorias, 1):
            crecimiento = cat_data['crecimiento']
            simbolo = "↑" if crecimiento > 0 else "↓"
            
            print(f"{i}. {cat_data['categoria']}: {simbolo} {crecimiento:+.1f}% "
                  f"(2023: ${cat_data['ventas_actual']:,.0f} | "
                  f"2022: ${cat_data['ventas_anterior']:,.0f})")

if __name__ == "__main__":
    main()
