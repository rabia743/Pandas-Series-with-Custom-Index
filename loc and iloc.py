# loc concept in series
import pandas as pd
s = pd.Series([1,2,3,4], index=['a','b','c','d'])
print(s.loc["a"])
# example 2
import pandas as pd
s = pd.Series([1,2,3,4], index=['a','b','c','d'])
print(s.loc["a":"c"])
# last value include hoti ha 


# iloc concept in series
import pandas as pd
s = pd.Series([1,2,3,4], index=['a','b','c','d'])
print(s.iloc[0])

# example 2
import pandas as pd
s = pd.Series([1,2,3,4], index=['a','b','c','d'])
print(s.iloc[0:2])
# last value include nahi hoti ha