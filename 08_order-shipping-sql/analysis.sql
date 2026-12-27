SELECT mode, COUNT(*) AS orders, ROUND(AVG(days), 3) AS avg_days
FROM dispatch GROUP BY mode ORDER BY avg_days DESC;

SELECT market, COUNT(*) AS orders, ROUND(AVG(days), 3) AS avg_days
FROM dispatch GROUP BY market ORDER BY orders DESC;

SELECT days, COUNT(*) AS orders FROM dispatch GROUP BY days ORDER BY days;

SELECT year, market, mode, days, COUNT(*) AS orders
FROM dispatch GROUP BY year, market, mode, days ORDER BY year, market, mode, days;
