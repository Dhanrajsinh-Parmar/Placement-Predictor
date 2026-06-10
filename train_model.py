import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

print("Training model...")

data = {
    "cgpa": [8,7,6,9,5,8.5,7.5,6.5],
    "internship": [1,0,0,1,0,1,1,0],
    "projects": [3,2,1,4,0,3,2,1],
    "backlogs": [0,1,2,0,3,0,1,2],
    "communication": [8,6,5,9,4,7,8,5],
    "placed": [1,0,0,1,0,1,1,0]
}

df = pd.DataFrame(data)

X = df[["cgpa","internship","projects","backlogs","communication"]]
y = df["placed"]

model = LogisticRegression()
model.fit(X,y)

with open("model.pkl","wb") as f:
    pickle.dump(model,f)

print("✅ Model trained and saved as model.pkl")