import numpy as np
import pandas as pd


# Part 1: NumPy Array Manipulation



product_ids = np.array([
    1001, 1002, 1003, 1004, 1005,
    1006, 1007, 1008, 1009, 1010
])

inventory_data = np.array([
    [50, 15.5, 10.99],
    [120, 3.2, 50.50],
    [30, 25.0, 5.00],
    [80, 10.0, 20.00],
    [25, 12.5, 8.75],
    [200, 5.0, 15.00],
    [60, 18.0, 9.50],
    [90, 7.5, 30.00],
    [40, 20.0, 6.25],
    [70, 8.0, 12.00]
])

print("Inventory Data Shape:", inventory_data.shape)
print("Inventory Data Type:", inventory_data.dtype)

total_value = inventory_data[:, 0] * inventory_data[:, 2]
print("\nTotal Stock Value per Product:")
print(total_value)


print("\nProducts 3 through 7:")
print(inventory_data[2:7])

average_sales = np.mean(inventory_data[:, 1])
print("\nAverage Weekly Sales:", average_sales)

print("\nUnit Cost of First Product:", inventory_data[0, 2])


# Part 2: Advanced NumPy Analysis



weeks_of_stock = inventory_data[:, 0] / inventory_data[:, 1]
low_stock_mask = weeks_of_stock < 4

print("\nLow Stock Products:")
print(inventory_data[low_stock_mask])


reorder_quantity = (4 * inventory_data[:, 1]) - inventory_data[:, 0]
reorder_quantity = np.maximum(reorder_quantity, 0)
reorder_quantity = reorder_quantity.reshape(10, 1)

updated_inventory = np.concatenate((inventory_data, reorder_quantity), axis=1)

print("\nUpdated Inventory Data (with Reorder Quantity):")
print(updated_inventory)

# Part 3: Pandas DataFrame


df = pd.DataFrame(
    updated_inventory,
    columns=['Stock', 'Sales', 'Cost', 'Reorder Qty']
)

print("\nFull DataFrame:")
print(df)

print("\nStock and Reorder Quantity Only:")
print(df[['Stock', 'Reorder Qty']])

print("\nFirst 5 Rows of the DataFrame:")
print(df.head())
