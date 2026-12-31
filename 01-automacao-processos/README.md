# 01 — Automação de processos comerciais

## Objetivo
Demonstrar um fluxo de automação que lê uma fila de solicitações em Excel, valida os campos obrigatórios, simula o processamento e registra o resultado de cada item.

## Fluxo
1. Ler a planilha de entrada.
2. Validar o identificador da unidade e o tipo de solicitação.
3. Processar os registros válidos (neste exemplo, em modo simulado).
4. Registrar sucesso ou inconsistência em um arquivo de log CSV.

## Executar

```bash
python automacao_fila.py --entrada dados/solicitacoes.csv --saida resultados
```

## Evolução possível
O módulo de processamento pode ser conectado a um sistema autorizado por meio de API ou Selenium. O exemplo publicado não acessa sistemas corporativos reais e não contém credenciais.
