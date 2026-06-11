import numpy as np
import pandas as pd

x = np.arange(-50, 50, 7)

f = x**3 + 2*x + 1
df = pd.DataFrame(f,x)

print(df)