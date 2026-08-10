from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

study_hours = [[1], [2], [3], [4], [5], [6], [7], [8], [1.5], [3.5], [5.5], [7.5]]
results = [0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1]

X_train, X_test, Y_train, Y_test = train_test_split(
    study_hours, results, test_size=0.3, random_state=42
)

model = DecisionTreeClassifier()
model.fit(X_train, Y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(Y_test, predictions)
print(f":دقت مدل{accuracy * 100:.0f}درصد ")
