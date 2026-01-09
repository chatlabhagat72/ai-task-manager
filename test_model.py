from model import train_model

model = train_model()

result = model.predict([[2, 0]])  # 2 days left, Exam
print(result)
