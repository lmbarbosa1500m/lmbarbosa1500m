# 03 — Validação de cadastros de geração distribuída

## Objetivo
Demonstrar validações de consistência em uma base fictícia de unidades geradoras e beneficiárias.

## Regras demonstrativas
- Identificador da unidade deve estar preenchido.
- Percentual de rateio deve ser numérico e maior que zero.
- A soma dos percentuais por unidade geradora não deve ultrapassar 100%.
- Tipo de vínculo deve estar preenchido.

> As regras são didáticas e não substituem análise regulatória, contrato ou procedimento oficial.

## Executar

```bash
python validar_rateio.py
```

O programa lê `dados/rateio.csv` e gera `resultados/relatorio_validacao.csv`.
