from sklearn.ensemble import RandomForestClassifier
X=[[0,0],[1,1],[0,1],[1,0]]; y=[0,1,0,1]; m=RandomForestClassifier(random_state=42).fit(X,y); print(m.predict([[.9,.8]]))
