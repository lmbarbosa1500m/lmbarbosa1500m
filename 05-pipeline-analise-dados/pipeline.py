"""Pipeline ETL de exemplo com dados comerciais fictícios."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ENTRADA = BASE / "dados" / "vendas.csv"
SAIDA = BASE / "resultados"

def executar_pipeline():
    df = pd.read_csv(ENTRADA)
    df.columns = [c.strip().lower() for c in df.columns]

    # Transformação e padronização
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df["canal"] = df["canal"].astype("string").str.strip().str.title()
    df = df.dropna(subset=["data", "valor", "canal"])
    df = df[df["valor"] >= 0]

    # Agregação analítica
    resumo = (
        df.assign(mes=df["data"].dt.to_period("M").astype(str))
          .groupby(["mes", "canal"], as_index=False)
          .agg(quantidade_vendas=("id_venda", "count"),
               faturamento=("valor", "sum"),
               ticket_medio=("valor", "mean"))
    )

    SAIDA.mkdir(exist_ok=True)
    df.to_csv(SAIDA / "base_tratada.csv", index=False, encoding="utf-8-sig")
    resumo.to_csv(SAIDA / "resumo_mensal_canal.csv", index=False, encoding="utf-8-sig")
    print(f"Registros válidos: {len(df)}")
    print(f"Arquivos gerados em: {SAIDA}")

if __name__ == "__main__":
    executar_pipeline()
