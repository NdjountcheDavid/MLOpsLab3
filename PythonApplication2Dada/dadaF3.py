import pandas as pd
import pytest
df=pd.DataFrame({"eee":[2,3,4,3],"hrekee":[3,4,3,4]})
df.head()
lala=df.shape
print(lala)
print("jhkkkr")

def test_df():
    assert df.shape()==[2,4]




