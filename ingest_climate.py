import polars as pl
import os
import glob

def process_climate_data():
    print("Iniciando processamento da camada Bronze para Silver...")
    
    # 1. Localizar o arquivo CSV na pasta bronze
    # Usamos glob para pegar qualquer arquivo CSV que você colou lá
    files = glob.glob("data/bronze/*.csv")
    if not files:
        print("Erro: Nenhum arquivo CSV encontrado em data/bronze!")
        return
    
    csv_path = files[0]
    print(f"Lendo arquivo: {csv_path}")

    # 2. Ler os dados (o INMET usa ';' como separador e latin-1 como codificação)
    # Pulamos as primeiras 8 linhas que são apenas o cabeçalho da estação
    df = pl.read_csv(
        csv_path, 
        separator=";", 
        encoding="latin-1", 
        skip_rows=8,
        ignore_errors=True
    )

    # 3. Limpeza de colunas
    # Vamos renomear as principais para facilitar o SQL depois
    # O INMET usa nomes como 'PRECIPITAÇÃO TOTAL, HORÁRIO (mm)'
    df_clean = df.select([
        pl.col(df.columns[0]).alias("data"),
        pl.col(df.columns[1]).alias("hora"),
        pl.col(df.columns[2]).alias("precipitacao"),
        pl.col(df.columns[3]).alias("temp_max"),
        pl.col(df.columns[4]).alias("temp_min")
    ])

    # 4. Tipagem: Converter data para formato real
    df_clean = df_clean.with_columns([
        pl.col("data").str.replace_all("/", "-").str.to_date(format="%Y-%m-%d"),
        pl.col("precipitacao").str.replace(",", ".").cast(pl.Float64)
    ])

    # 5. Salvar na Silver como Parquet
    os.makedirs("data/silver", exist_ok=True)
    output_path = "data/silver/clima_processado.parquet"
    df_clean.write_parquet(output_path)
    
    print(f"Sucesso! Camada Silver criada em: {output_path}")
    print(df_clean.head(5))

if __name__ == "__main__":
    process_climate_data()