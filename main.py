# index ki values ko change ker sekta ha like
import pandas as pd
data = ["zafar house","sania house","faira house","rabia house","hira house"]
Series = pd.Series(data, index=['apartment 0', 'apartment 1', 'apartment 2', 'apartment 3', 'apartment 4'])
print(Series)