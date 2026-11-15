import pandas as pd

df = pd.read_excel("questions.xlsx", sheet_name="questions")
cols = [
    "question",
    "categorie",
    "niveau",
    "reponse",
    "reponseA",
    "reponseB",
    "reponseC",
    "reponseD",
    "commentaire",
]
df = df[cols].copy()

for col in df.columns:
  df[col] = (
      df[col]
      .astype(str)
      .str.replace("\xa0", " ", regex=False)  
      .str.replace(r"[\r\n]+", " ", regex=True) 
      .str.replace(r"\s+", " ", regex=True)  
      .str.strip()
  )

df.to_csv("questions.csv", index=False, encoding="utf-8")