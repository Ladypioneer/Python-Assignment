import numpy as np
transaction_volumes=np.array([
    [5000,6000,7000,8000,7500,9000],
    [4000,5000,4500,6000,6200,6700],
    [3000,3500,4000,3100,3200,3800],
    [8000,8500,9000,9500,9400,10000]
])
print("transaction_volumes")
print(transaction_volumes)


#total per branch
total_volumes = transaction_volumes.sum(axis=1)
print(total_volumes)


#branch with the highest total
highest_branch_index=total_volumes.argmax()
print(f"Branch{highest_branch_index +1} record the highest total transaction volume.")

#average monthly volume
average_monthly_volume =transaction_volumes.mean()
print(f"The average monthly transaction volume across all branches is:{average_monthly_volume:.2f}")

#reshape3,8
reshaped_array=transaction_volumes.reshape(3,8)