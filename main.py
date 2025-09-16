## Solution1 Manual Calculations
# def number_stats(nums):
#     avg = sum(nums) / len(nums)
#     var = sum((x - avg) ** 2 for x in nums) / len(nums)
#     std = var ** 0.5
#     return min(nums), max(nums), avg, var, std
#
# nums = list(map(float, input("Enter numbers separated by commas: ").split(",")))
# mn, mx, avg, var, std = number_stats(nums)
#
# print("\nNumber Statistics Report")
# print("-------------------------")
# print(f"Count: {len(nums)}")
# print(f"Min: {mn}")
# print(f"Max: {mx}")
# print(f"Average: {avg:.2f}")
# print(f"Variance: {var:.2f}")
# print(f"Standard Deviation: {std:.2f}")


## Solution2 Using Statistics module

import statistics

nums = list(map(float, input("Enter numbers separated by commas: ").split(",")))
avg = statistics.mean(nums)
var = statistics.pvariance(nums)
std = statistics.pstdev(nums)

print("\nNumber Statistics Report")
print("------------------------")
print(f"Count: {len(nums)}")
print(f"Min: {min(nums)}")
print(f"Max: {max(nums)}")
print(f"Average: {avg:.2f}")
print(f"Variance: {var:.2f}")
print(f"Standard Deviation: {std:.2f}")