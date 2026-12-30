import numpy as np

sales_data = np.array([100000, 120000, 150000, 180000])

total_sales = np.sum(sales_data)

first_quarter = sales_data[0]
fourth_quarter = sales_data[3]

percentage_increase = (
    (fourth_quarter - first_quarter) / first_quarter
) * 100

print("Total Annual Sales:", total_sales)
print("Percentage Increase:", percentage_increase, "%")
