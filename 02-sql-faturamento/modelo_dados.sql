-- Modelo demonstrativo: todos os registros e identificadores são fictícios.
CREATE TABLE unidade_consumidora (
    uc_id        VARCHAR(20) PRIMARY KEY,
    segmento     VARCHAR(30),
    municipio    VARCHAR(80),
    situacao     VARCHAR(20)
);

CREATE TABLE contrato (
    contrato_id  VARCHAR(20) PRIMARY KEY,
    uc_id        VARCHAR(20),
    data_inicio  DATE,
    data_fim     DATE
);

CREATE TABLE fatura (
    fatura_id       VARCHAR(20) PRIMARY KEY,
    uc_id           VARCHAR(20),
    referencia      DATE,
    valor_total     DECIMAL(12,2),
    status_fatura   VARCHAR(20)
);
