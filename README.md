Heart Disease Prediction System

Project Overview
This project focuses on building a **Machine Learning-based Heart Disease Prediction System** that can determine whether a patient is likely to have heart disease based on medical parameters. The system uses historical health data and applies a **Logistic Regression model** to perform binary classification (presence or absence of heart disease).
The main goal of this project is to demonstrate how machine learning can be used to assist in early detection of heart disease and support healthcare decision-making.

Objectives
* Build a machine learning model to predict heart disease.
* Process and clean medical data for accurate predictions.
* Train a classification model using historical patient data.
* Evaluate model performance using accuracy metrics.
* Create a predictive system where users can input health values and get predictions.

Dataset Information
* The dataset was collected from **Kaggle**.
* It contains medical attributes such as:

  * Age
  * Sex
  * Cholesterol Level
  * Resting Blood Pressure
  * ECG Results
  * Maximum Heart Rate
  * Chest Pain Type
  * Other clinical parameters

These features help the model learn patterns associated with heart disease.

Technologies Used
* Python
* NumPy – For numerical operations
* Pandas – For data processing and analysis
* Scikit-learn – For building the Logistic Regression model
* Google Colab/ VS Code – For development

Project Workflow
1️⃣ Data Collection
 The heart disease dataset was imported from Kaggle.
2️⃣ Data Preprocessing
* Data cleaning and handling missing values.
* Feature selection and formatting.
* Data converted into a structured format using Pandas and NumPy.
3️⃣ Data Splitting
* Dataset divided into:

  * Training Data
  * Testing Data
* This helps evaluate how well the model performs on unseen data.
4️⃣ Model Training
* A Logistic Regression algorithm was used.
* The model was trained using the training dataset.

5️⃣ Model Evaluation
* Model performance was evaluated using **Accuracy Score**.
* The trained model was tested on unseen data to ensure reliability.

6️⃣ Predictive System
* A predictive system was created that allows users to input medical values.
* The system outputs whether the patient is likely to have heart disease or not.

 Model Performance
* Algorithm Used: **Logistic Regression**
* Evaluation Metric: **Accuracy Score**
* The model demonstrates reliable performance in predicting heart disease based on input features.
*Accuracy: 85%

How to Run the Project

1. Clone the repository
bash
git clone https://github.com/your-username/heart-disease-prediction.git

2. Navigate to the project folder
bash
cd heart-disease-prediction

3. Install required libraries
bash
pip install -r requirements.txt

4. Run the Python file

bash
python heart_disease_prediction.py


Example Prediction

User inputs medical details such as cholesterol, heart rate, and ECG results.
The system processes the input and returns:
Output:

* `0` → No Heart Disease
* `1` → Heart Disease Detected

Future Improvements

* Add more machine learning models for comparison.
* Deploy the model using Streamlit or a web application.
* Improve prediction accuracy using advanced algorithms.
* Integrate real-time patient data input.

