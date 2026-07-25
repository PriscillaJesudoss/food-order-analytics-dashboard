query = """
SELECT Restaurant,
       SUM(Order_Amount) AS Revenue
FROM orders
GROUP BY Restaurant
ORDER BY Revenue DESC;
"""