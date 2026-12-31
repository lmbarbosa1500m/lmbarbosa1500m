"""Exemplo seguro de automação de fila comercial usando dados fictícios."""
from pathlib import Path
from datetime import datetime
import argparse
import pandas as pd

CAMPOS_OBRIGATORIOS = {"uc", "tipo_solicitacao", "email_contato"}

def validar_registro(registro):
    """Retorna uma mensagem de validação; None significa registro válido."""
    if pd.isna(registro.get("uc")) or not str(registro["uc"]).strip():
        return "Identificador da unidade não informado"
    if pd.isna(registro.get("tipo_solicitacao")) or not str(registro["tipo_solicitacao"]).strip():
        return "Tipo de solicitação não informado"
    if pd.isna(registro.get("email_contato")) or not str(registro["email_contato"]).strip():
        return "Contato não informado"
    return None

def processar(registro):
    """Simula o processamento. Substituir por integração autorizada em ambiente real."""
    return f"SIM-{str(registro['uc']).strip()}"

def executar(entrada, pasta_saida):
    df = pd.read_csv(entrada, dtype={"uc": "string"})
    faltantes = CAMPOS_OBRIGATORIOS - set(df.columns)
    if faltantes:
        raise ValueError(f"Colunas obrigatórias ausentes: {', '.join(sorted(faltantes))}")

    resultados = []
    for _, registro in df.iterrows():
        erro = validar_registro(registro)
        if erro:
            status, protocolo = "INCONSISTENTE", ""
            detalhe = erro
        else:
            status = "PROCESSADO_SIMULADO"
            protocolo = processar(registro)
            detalhe = "Processamento demonstrativo concluído"

        resultados.append({
            "uc": registro.get("uc", ""),
            "tipo_solicitacao": registro.get("tipo_solicitacao", ""),
            "status": status,
            "protocolo": protocolo,
            "detalhe": detalhe,
            "data_processamento": datetime.now().isoformat(timespec="seconds")
        })

    pasta_saida = Path(pasta_saida)
    pasta_saida.mkdir(parents=True, exist_ok=True)
    destino = pasta_saida / "log_processamento.csv"
    pd.DataFrame(resultados).to_csv(destino, index=False, encoding="utf-8-sig")
    print(f"Concluído. Relatório salvo em: {destino}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Processa uma fila comercial fictícia.")
    parser.add_argument("--entrada", default="dados/solicitacoes.csv")
    parser.add_argument("--saida", default="resultados")
    args = parser.parse_args()
    executar(args.entrada, args.saida)
