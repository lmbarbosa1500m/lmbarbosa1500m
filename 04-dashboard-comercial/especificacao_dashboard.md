# Especificação do dashboard

## Indicadores principais
- Solicitações recebidas
- Solicitações concluídas
- Taxa de conclusão = concluídas / recebidas
- Tempo médio de conclusão (dias)
- Valor faturado

## Medidas DAX sugeridas

```dax
Solicitações Recebidas =
SUM('indicadores_mensais'[solicitacoes_recebidas])

Solicitações Concluídas =
SUM('indicadores_mensais'[solicitacoes_concluidas])

Taxa de Conclusão =
DIVIDE([Solicitações Concluídas], [Solicitações Recebidas], 0)

Valor Faturado =
SUM('indicadores_mensais'[valor_faturado])

Tempo Médio =
AVERAGE('indicadores_mensais'[tempo_medio_dias])
```

## Visuais sugeridos
1. Cartões: recebidas, concluídas, taxa de conclusão e valor faturado.
2. Linha: evolução mensal das solicitações recebidas e concluídas.
3. Linha: evolução do tempo médio de conclusão.
4. Colunas: valor faturado por mês.

## Observação
Os valores são fictícios e servem apenas para demonstrar a construção do painel.
