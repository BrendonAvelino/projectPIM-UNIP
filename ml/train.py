# Simple ML demo: patient stratification using RandomForest on synthetic data
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib, os

def generate_data(n=1000):
    rng = np.random.RandomState(42)
    age = rng.randint(18,90,size=n)
    biomarker = rng.normal(loc=0,scale=1,size=n) + age*0.01
    label = (biomarker + (age>60).astype(int)*0.5 > 0.0).astype(int)
    return pd.DataFrame({'age':age,'biomarker':biomarker,'label':label})

def train_and_save(path='models/rf_model.joblib'):
    df = generate_data(2000)
    X = df[['age','biomarker']]
    y = df['label']
    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
    clf = RandomForestClassifier(n_estimators=50, random_state=42)
    clf.fit(X_train,y_train)
    preds = clf.predict(X_test)
    acc = accuracy_score(y_test,preds)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    joblib.dump(clf, path)
    print('Model trained. Accuracy:', acc)
    return acc

if __name__ == '__main__':
    train_and_save()
