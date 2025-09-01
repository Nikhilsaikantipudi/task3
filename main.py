import extract 
import transform 
import load 

import pandas as pd

raw_data=extract.read_data()

td4=transform.transform_data(raw_data)


status = load.insert_data(td4,"filtered_data")

print(status)