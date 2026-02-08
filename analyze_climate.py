import duckdb
import os

def create_gold_layer():
    print("Criando camada Gold (Analytics)...")
    
    # Conectamos ao arquivo Parquet usando SQL puro
    # O DuckDB lê arquivos Parquet diretamente com uma velocidade incrível
    query = """
    SELECT 
        strftime(data, '%Y-%m') as mes,
        ROUND(AVG(CAST(REPLACE(temp_max, ',', '.') AS FLOAT)), 2) as media_temp_max,
        SUM(precipitacao) as total_chuva
    FROM 'data/silver/clima_processado.parquet'
    GROUP BY mes
    ORDER BY mes
    """
    
    # Executa a análise
    result = duckdb.query(query).df()
    
    # Salva o resultado final para o "Dashboard"
    os.makedirs("data/gold", exist_ok=True)
    result.to_csv("data/gold/resumo_mensal.csv", index=False)
    
    print("Camada Gold gerada com sucesso em: data/gold/resumo_mensal.csv")
    print(result)

if __name__ == "__main__":
    create_gold_layer()