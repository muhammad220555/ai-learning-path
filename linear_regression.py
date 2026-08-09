from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib

matplotlib.use("Tkagg")
import matplotlib.pyplot as plt

# متراژه خونه
sizes = np.array([50, 60, 70, 80, 90, 100]).reshape(-1, 1)

# قیمت
prices = np.array([500, 600, 700, 800, 900, 1000])

model = LinearRegression()
model.fit(sizes, prices)
try:
    user_input = input(" متراژه خانه دلخاه را وارد کنید تا قیمت را به شما بگو یم : ")
    size_value = float(user_input)
    new_size = np.array([[size_value]])
    predicted_price = model.predict(new_size)
    print(f"قیمت پیش بینی شده برای خونه{size_value:.0f}:متری {predicted_price[0]:.0f}میلیون تومان")
except ValueError:
    print("لطفاً فقط عدد وارد کن! (مثلاً 75)")

# new_size = np.array([[75]])
# predicted_price = model.predict(new_size)
# print(f"قیمت پیش‌بینی‌شده برای خونه ۷۵ متری: {predicted_price[0]:.0f} میلیون تومان")

plt.scatter(sizes, prices, color="blue", label="داده های واقعی")
plt.plot(sizes, model.predict(sizes), color="red", label="خط پیش بینی مدل")
plt.xlabel("متراژه(متر مربع)")
plt.ylabel("قیمت (میلیون تومان)")
plt.legend()
plt.show()
