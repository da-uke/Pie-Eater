import sqlite3 as yay
import pandas as pd

conn=yay.connect(r"Database.db")

tables=pd.read_sql("""SELECT * FROM sqlite_master WHERE type = "table";""",conn)

print(tables)

df=pd.read_sql("""SELECT * FROM STUDENT;""",conn)

print(df)
print(df["ADDRESS"].value_counts())
print(df[df["ADDRESS"]=="DELHI"])
print(df.sort_values(by="AGE"))