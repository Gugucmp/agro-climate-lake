# 🌦️ Agro-Climate-Lake: Data Lake para Monitoramento Meteorológico

Este projeto implementa uma **Arquitetura de Medalhão (Bronze, Silver e Gold)** para processar dados históricos do INMET (Instituto Nacional de Meteorologia), focando em análises climáticas para o Agronegócio.

## 🛠️ Tecnologias
- **Python** (Orquestração)
- **Polars** (Processamento de alta performance baseado em **Rust**)
- **DuckDB** (Consultas SQL analíticas em arquivos Parquet)
- **Apache Parquet** (Armazenamento eficiente na camada Silver)

## 🏗️ Arquitetura do Data Lake
1. **Bronze**: Dados brutos em CSV (conforme extraídos do INMET).
2. **Silver**: Dados limpos e tipados, armazenados em formato colunar (Parquet) para ganho de performance.
3. **Gold**: Agregações mensais de temperatura e pluviosidade para suporte à tomada de decisão no campo.

## 🚀 Como Executar
```bash
# Ativar ambiente virtual
.\venv\Scripts\activate
# Processar dados (Bronze -> Silver)
python ingest_climate.py
# Gerar análises (Silver -> Gold)
python analyze_climate.py