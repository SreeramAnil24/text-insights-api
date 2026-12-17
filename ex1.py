import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
samples = rng.normal(0, 1, 1000)

print(np.mean(np.abs(samples) <= 1))   # share of values within 1 SD of the mean

plt.hist(samples, bins=30)
plt.axvline(samples.mean(), color="black")
plt.show()