ICU Mortality Prediction Using Machine Learning


📌 Project Description
ICU mortality prediction is a critical task in healthcare analytics that helps identify high-risk patients at an early stage. This project uses machine learning techniques to predict patient mortality in an Intensive Care Unit (ICU) based on demographic information, clinical measurements, laboratory results, and comorbidities.


🎯 Problem Statement
Manual assessment of ICU patient mortality risk is complex and time-sensitive. An automated prediction system can assist clinicians in early intervention and improve patient outcomes.


🎯 Objectives
To analyze ICU patient clinical data
To preprocess and encode medical features
To build a machine learning model for mortality prediction
To evaluate the model using standard classification metrics


📊 Dataset Description
The dataset consists of ICU patient records containing:
Demographic details (Age, Race)
Comorbidities (Diabetes, Hypertension, COPD, Renal Disease, etc.)
Vital signs and laboratory values (Oxygen Saturation, Platelets, Creatinine, WBC, CRP, etc.)
Length of ICU stay and severity indicators


Target Variable:
Death
0 → Survived
1 → Died


⚙️ Methodology
Data loading from Excel file
Data preprocessing and handling missing values
Conversion of age ranges into numeric values
Encoding categorical features
Training a Random Forest classifier
Performance evaluation using accuracy, precision, recall, and F1-score


🛠 Tools & Technologies Used
Python
Pandas
Scikit-learn
OpenPyXL
VS Code
GitHub


🤖 Machine Learning Model Used
Random Forest Classifier


📈 Performance Evaluation
The model achieved:
Accuracy: ~82.5%
Weighted F1-Score: ~0.81
The results demonstrate that machine learning can effectively predict ICU mortality risk.

