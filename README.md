# AI Task Manager

## Overview
This project is an AI-based Task Manager that predicts task priority using a machine learning model. It helps users decide which tasks to complete first based on deadlines and task type.

## Features
- Predicts task priority (High, Medium, Low)
- Simple and interactive web interface
- Stores tasks locally using CSV
- Beginner-friendly AI implementation

## Technologies Used
- Python
- Scikit-learn
- Pandas
- Streamlit

## How It Works
1. User enters task details (name, deadline, type)
2. Inputs are converted into numerical values
3. A Decision Tree model predicts task priority
4. Priority is displayed to the user
5. Task is saved and displayed in the task list

## How to Run the Project
1. Clone or download the project
2. Open terminal and navigate to project folder
3. Activate virtual environment  
   `source venv/bin/activate`
4. Install dependencies  
   `pip install -r requirements.txt`
5. Run the application  
   `streamlit run app.py`

## Dataset
The dataset used for training is manually created for demonstration. User-added tasks are stored in a CSV file.

## Limitations
- Model trained on small sample data
- No user authentication
- Local storage only

## Future Scope
- Train model using real user data
- Add reminder notifications
- Integrate database
- Deploy on cloud

## Author
chatla bhagat
