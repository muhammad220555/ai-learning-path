from sklearn.tree import DecisionTreeClassifier

# ساعت مطا لعه دانشجو
study_hours = [[1], [2], [3], [4], [5], [6], [7], [8]]

# نتیجه 0=ردشده 1=قبول شده
results = [0, 0, 0, 0, 1, 1, 1, 1]


model = DecisionTreeClassifier()
model.fit(study_hours, results)

try:
    user_input=input("چند ساعت مطالعه کردی : ")
    hours=float(user_input)
    prediction = model.predict([[hours]])

    if prediction[0] == 1:
        print("قبول شدی")
    else:
        print("بیشتر تلاش کن")
except ValueError:
    print("لطفا فقط عدد وارد کنید")

