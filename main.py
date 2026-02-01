from math_utils import square, mean
from mystats import StatisticsTool
import numpy as np

num = 3
result = square(num)

# print('Mean is', mean([2, 3, 4]))
# print(result)

stats = StatisticsTool([2, 3, 4])
stats.calculate_mean()
print(mean)

np_ls = np.array([2,3,4])
stats_numpy = StatisticsTool(np_ls)
print(stats_numpy.calculate_mean())