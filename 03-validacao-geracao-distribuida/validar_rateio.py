"""Validações demonstrativas de rateio de geração distribuída."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ARQUIVO_ENTRADA = BASE / "dados" / "rateio.csv"
PASTA_SAIDA = BASE / "resultados"

def validar(df):
    df = df.copy()
    df["percentual"] = pd.to_numeric(df["percentual"], errors="coerce")
    df["inconsistencias"] = ""

    def adicionar_motivo(indice, motivo):
        atual = df.at[indice, "inconsistencias"]
        df.at[indice, "inconsistencias"] = f"{atual}; {motivo}".strip("; ")

    for idx, row in df.iterrows():
        if pd.isna(row["uc_geradora"]) or not str(row["uc_geradora"]).strip():
            adicionar_motivo(idx, "UC geradora ausente")
        if pd.isna(row["uc_beneficiaria"]) or not str(row["uc_beneficiaria"]).strip():
            adicionar_motivo(idx, "UC beneficiária ausente")
        if pd.isna(row["percentual"]) or row["percentual"] <= 0:
            adicionar_motivo(idx, "Percentual inválido")
        if pd.isna(row["tipo_vinculo"]) or not str(row["tipo_vinculo"]).strip():
            adicionar_motivo(idx, "Tipo de vínculo ausente")

    totais = df.groupby("uc_geradora", dropna=False)["percentual"].transform("sum")
    excesso = totais > 100
    for idx in df.index[excesso]:
        adicionar_motivo(idx, "Rateio total da geradora supera 100%")

    df["status"] = df["inconsistencias"].apply(
        lambda x: "APROVADO_NA_VALIDACAO" if not x else "REVISAR"
    )
    return df

if __name__ == "__main__":
    dados = pd.read_csv(ARQUIVO_ENTRADA, dtype="string")
    resultado = validar(dados)
    PASTA_SAIDA.mkdir(exist_ok=True)
    arquivo = PASTA_SAIDA / "relatorio_validacao.csv"
    resultado.to_csv(arquivo, index=False, encoding="utf-8-sig")
    print(resultado[["uc_geradora", "uc_beneficiaria", "status", "inconsistencias"]])
    print(f"\nRelatório salvo em: {arquivo}")
