import pandas as pd
from sklearn.tree import DecisionTreeClassifier

def train_model():
    # Example data (what the AI learns from)
    data = {
        "days_left": [1, 2, 3, 7, 10, 15],
        "task_type": [0, 0, 1, 1, 2, 2],  
        "priority": [2, 2, 1, 1, 0, 0]   
    }

    # Convert to table
    df = pd.DataFrame(data)

    # Inputs (features)
    X = df[["days_left", "task_type"]]

    # Output (label)
    y = df["priority"]

    # Train model
    model = DecisionTreeClassifier()
    model.fit(X, y)

    return model
