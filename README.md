# Diabetes Predictor with Machine Learning

This project is a diabetes prediction system that uses machine learning to predict diabetes risk based on various health indicators. The system includes a complete data science pipeline from data analysis to deployment as a web application.

## Features

- **Machine Learning Model**: Uses Categorical Naive Bayes algorithm for diabetes prediction
- **Interactive Web Interface**: Built with Streamlit for real-time predictions
- **Visual Analytics**: Interactive charts and graphs to understand predictions
- **Light Mode UI**: Clean, modern light-themed interface with white background and black text
- **Comprehensive Analysis**: Includes various data visualizations and statistical analysis

## Project Components

### 1. Data Set (Diabetes1.csv)
The dataset contains the following features:
- **Age**: Age group of the patient
- **BMI**: Body Mass Index of the patient
- **Blood_Sugar_Level**: Fasting blood sugar level measurement
- **Family_History**: Whether patient has family history of diabetes (Yes/No)
- **Diet**: Quality of patient's diet (Poor/Moderate/Good)
- **Diabetes**: Target variable indicating if patient has diabetes (Yes/No)

### 2. Model Training (NaiveBayes_231351030.ipynb)
- Data preprocessing and encoding
- Exploratory data analysis with multiple visualization types
- Model training using Categorical Naive Bayes
- Various data visualizations including:
  - Bar charts for diet vs diabetes analysis
  - Pie charts for family history distribution
  - Line charts for age vs blood sugar relationship
  - Scatter plots for BMI vs blood sugar correlation
  - Histograms for BMI distribution
  - Box plots for family history vs blood sugar
  - Heat maps for correlation analysis
  - Area charts for cumulative diabetes cases by age

### 3. Trained Model (cat_diabetes_mod.pkl)
- A pre-trained Categorical Naive Bayes model saved as pickle file
- Ready to make predictions on new data points

### 4. Web Application (app.py)
- Interactive Streamlit web application
- User input form with health indicators
- Real-time prediction functionality
- Visual representation of prediction probabilities
- Light mode interface with:
  - White background
  - Black text
  - Modern card-based design
  - Interactive plots using Plotly
  - Responsive layout with tabs

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

Required packages:
- streamlit
- numpy
- pandas
- matplotlib
- scikit-learn
- plotly

## Usage

1. Run the Streamlit application:
```bash
streamlit run app.py
```

2. Enter your health information in the input form:
   - Select your age group
   - Select your BMI category
   - Select your blood sugar level
   - Indicate family history of diabetes
   - Select your diet quality

3. Click the "Predict Diabetes Risk" button to get your prediction

4. View results in the prediction tab including probability breakdown and risk assessment

## Data Analysis Insights

The project includes comprehensive exploratory data analysis with various visualizations:

- **Bar Chart**: Shows relationship between diet quality and diabetes incidence
- **Pie Chart**: Shows distribution of patients with family history of diabetes
- **Line Chart**: Shows blood sugar levels across different age groups
- **Scatter Plot**: Shows correlation between BMI and blood sugar levels
- **Histogram**: Shows distribution of BMI values
- **Box Plot**: Shows blood sugar levels by family history
- **Heatmap**: Shows correlation between all numerical features
- **Area Chart**: Shows cumulative diabetes cases by age

## Model Performance

The Categorical Naive Bayes model was trained and validated on the provided dataset, providing predictions for diabetes risk based on the input health indicators. The model takes categorical inputs and provides both binary classification (diabetes/no diabetes) and probability estimates.

## Author

Bondan Banuuaji (231351030)
Informatika Pagi B

## License

This project is created for educational purposes.