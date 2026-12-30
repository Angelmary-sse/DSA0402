import numpy as np

sales_data = np.array([
    [100, 150, 200],
    [120, 180, 220],
    [140, 160, 240]
])


average_price = np.mean(sales_data)

print("Average Price:", average_price)
