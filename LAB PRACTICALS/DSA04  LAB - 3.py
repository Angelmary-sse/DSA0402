import numpy as np

house_data = np.array([
    [3, 1500, 250000],
    [5, 2200, 400000],
    [4, 1800, 300000],
    [6, 2500, 500000],
    [5, 2300, 450000]
])

filtered_houses = house_data[house_data[:, 0] > 4]

sale_prices = filtered_houses[:, 2]

average_price = np.mean(sale_prices)

print("Average Sale Price:", average_price)
