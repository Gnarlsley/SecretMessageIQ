import pandas
import lxml

url = "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"

tables = pandas.read_html(url, encoding="utf-8")
print(tables[0])
df = tables[0]
df = df.iloc[1:]
df.columns = ["x","char","y"]
df["x"] = df["x"].astype(int)
df["y"] = df["y"].astype(int)
print(df)