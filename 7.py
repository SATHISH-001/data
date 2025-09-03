import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import statistics

x_axis = np.arange(-20, 20, 0.01)

mean = statistics.mean(x_axis)
sd = statistics.stdev(x_axis)
plt.plot(x_axis, norm.pdf(x_axis, mean, sd))
plt.show()

from scipy.stats import norm
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb
data = np.arange(1, 10, 0.01)
pdf = norm.pdf(data, loc=5.3, scale=1)
sb.set_style('whitegrid')
sb.lineplot(x=data, y=pdf, color='black')
plt.xlabel('Heights')
plt.ylabel('Probability Density')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sb
sb.set_style('white')
def f(x, y):
    return np.sin(x) ** 10 + np.cos(10 + y * x) * np.cos(x)
x = np.linspace(0, 5, 50)
y = np.linspace(0, 5, 40)
x, y = np.meshgrid(x, y)
z = f(x, y)
plt.contour(x, y, z, colors='black')
plt.contourf(x, y, z, cmap='RdGy')
plt.colorbar()
plt.show()
