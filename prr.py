import pandas as pd
df = pd.read_csv("IMDb_Movies_story.csv")# Remove nulls
df.dropna(inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove empty storyline
df = df[df["Storyline"].str.strip() != ""]

print("Final dataset size:", len(df))

df.to_csv("clean_movies.csv", index=False)