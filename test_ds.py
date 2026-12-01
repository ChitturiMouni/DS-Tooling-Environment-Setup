import numpy as np
import pandas as pd
import scipy
import sklearn

print("DS Environment Setup Successful!")

print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("SciPy:", scipy.__version__)
print("Scikit-learn:", sklearn.__version__)

numbers = np.array([10, 20, 30, 40, 50])
print("Mean:", np.mean(numbers))

data = {
    "Name": ["A", "B", "C"],
    "Marks": [85, 90, 95]
}

df = pd.DataFrame(data)
print(df)