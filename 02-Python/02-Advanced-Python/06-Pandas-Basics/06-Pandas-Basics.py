import pandas as pd
data = { "name": ["Ali", "Sara", "John", "Deepali", "Rakshit", "Jack", "James"],
         "marks": [85, 90, 78, 1, 23, 3, 44]
        }

df = pd.DataFrame(data)
print(df[["name", "marks"]])