-- 1. Faturamento mensal por segmento
SELECT
    EXTRACT(YEAR FROM f.referencia) AS ano,
    EXTRACT(MONTH FROM f.referencia) AS mes,
    u.segmento,
    COUNT(*) AS quantidade_faturas,
    SUM(f.valor_total) AS faturamento_total,
    AVG(f.valor_total) AS ticket_medio
FROM fatura f
JOIN unidade_consumidora u ON u.uc_id = f.uc_id
WHERE f.status_fatura = 'PAGA'
GROUP BY
    EXTRACT(YEAR FROM f.referencia),
    EXTRACT(MONTH FROM f.referencia),
    u.segmento
ORDER BY ano, mes, u.segmento;

-- 2. Faturas em aberto por unidade consumidora
SELECT
    u.uc_id,
    u.municipio,
    COUNT(f.fatura_id) AS faturas_em_aberto,
    SUM(f.valor_total) AS saldo_em_aberto
FROM unidade_consumidora u
JOIN fatura f ON f.uc_id = u.uc_id
WHERE f.status_fatura = 'ABERTA'
GROUP BY u.uc_id, u.municipio
HAVING SUM(f.valor_total) > 0
ORDER BY saldo_em_aberto DESC;

-- 3. Visão consolidada com CTE
WITH resumo AS (
    SELECT
        uc_id,
        COUNT(*) AS total_faturas,
        SUM(CASE WHEN status_fatura = 'PAGA' THEN valor_total ELSE 0 END) AS valor_pago,
        SUM(CASE WHEN status_fatura = 'ABERTA' THEN valor_total ELSE 0 END) AS valor_aberto
    FROM fatura
    GROUP BY uc_id
)
SELECT
    u.segmento,
    COUNT(*) AS unidades,
    SUM(r.total_faturas) AS total_faturas,
    SUM(r.valor_pago) AS valor_pago,
    SUM(r.valor_aberto) AS valor_aberto
FROM unidade_consumidora u
LEFT JOIN resumo r ON r.uc_id = u.uc_id
GROUP BY u.segmento
ORDER BY u.segmento;
