#  Algerian Forest Fire Weather Index (FWI) Prediction

A machine learning web application that predicts the **Fire Weather Index (FWI)** using weather and fire-weather features from the **Algerian Forest Fires Dataset**.

The project covers the complete workflow:

- Data cleaning
- Exploratory Data Analysis (EDA)
- Feature engineering
- Correlation-based feature selection
- Feature scaling using `StandardScaler`
- Regression model comparison
- Ridge Regression model training
- Model serialization using Pickle
- Flask web application
- HTML form for user input
- Real-time FWI prediction

##  Project Overview

The application takes the following inputs from the user:

- Temperature
- Relative Humidity (RH)
- Wind Speed (Ws)
- Rain
- FFMC
- DMC
- ISI
- Classes
- Region

The trained `StandardScaler` first transforms the input features, and the saved Ridge Regression model then predicts the FWI value.

##  Project Structure

```text
fireForestPrediction/
│
├── application.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── models/
│   ├── ridge.pkl
│   └── scaler.pkl
│
├── templates/
│   ├── index.html
│   └── home.html
│
└── Notebooks/
    ├── Algerian_forest_fires_cleaned_dataset.csv
    ├── Algerian_forest_fires_dataset_UPDATE.csv
    ├── EDA And FE Algerian Forest Fires.ipynb
    └── Model Training.ipynb
```

##  Dataset

The project uses the Algerian Forest Fires dataset containing observations from two regions of Algeria:

- Bejaia Region
- Sidi-Bel Abbes Region

The cleaned dataset contains weather variables, FWI components, fire class information, and a region indicator.

The cleaned CSV used in the project contains **243 rows and 15 columns**.

## 🧹 Data Preprocessing

The EDA and feature-engineering notebook performs the following steps:

1. Loads the original dataset.
2. Creates a `Region` feature.
3. Removes missing values.
4. Removes the problematic 122nd row.
5. Removes extra spaces from column names.
6. Converts columns to appropriate numeric types.
7. Saves the cleaned dataset.
8. Encodes the `Classes` feature:
   - `0` → Not Fire
   - `1` → Fire

The EDA also examines distributions, class percentages, correlations, box plots, and monthly fire patterns.

##  Model Training

The model-training notebook:

1. Loads the cleaned dataset.
2. Removes `day`, `month`, and `year`.
3. Encodes `Classes`.
4. Uses `FWI` as the target variable.
5. Splits the data into training and testing sets.
6. Checks feature correlations and multicollinearity.
7. Removes highly correlated features using a threshold of `0.85`.
8. Standardizes the features using `StandardScaler`.
9. Compares:
   - Linear Regression
   - Lasso Regression
   - LassoCV
   - Ridge Regression
   - RidgeCV
   - ElasticNet
   - ElasticNetCV
10. Saves the scaler and Ridge model using Pickle.

The final web application loads:

```text
models/scaler.pkl
models/ridge.pkl
```

##  Flask Application

The Flask application provides two main routes.

### Home route

```text
/
```

This displays the homepage.

### Prediction route

```text
/predictdata
```

The prediction form sends the user-entered values using a `POST` request.

The application:

```text
User Input
    ↓
HTML Form
    ↓
POST /predictdata
    ↓
Flask receives form data
    ↓
Convert values to float
    ↓
StandardScaler
    ↓
Ridge Regression
    ↓
FWI Prediction
    ↓
Display result in home.html
```

##  How to Run Locally

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd fireForestPrediction
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv myenv
```

Activate it:

```powershell
.\myenv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Run the Flask application

```powershell
python application.py
```

The Flask server runs on port `5000`.

Open:

```text
http://127.0.0.1:5000
```

in your browser.

##  Important

Run the application from the project root directory:

```text
fireForestPrediction/
```

because `application.py` loads the models using relative paths:

```python
models/scaler.pkl
models/ridge.pkl
```

Therefore, the recommended workflow is:

```powershell
cd "path\to\fireForestPrediction"
python application.py
```

##  Saved Models

The `models/` directory contains:

- `scaler.pkl` — trained `StandardScaler`
- `ridge.pkl` — trained Ridge Regression model

These files are required by the Flask application.

##  Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- Matplotlib
- Seaborn
- Jupyter Notebook
- HTML
- Pickle

##  Notebooks

### EDA And FE Algerian Forest Fires

Contains:

- Dataset exploration
- Data cleaning
- Feature engineering
- Encoding
- Statistical analysis
- Correlation analysis
- Visualization
- Monthly fire analysis

### Model Training

Contains:

- Train/test split
- Correlation-based feature selection
- Standardization
- Regression model comparison
- Cross-validation
- Ridge Regression
- Model serialization

## Future Improvements

- Add better input validation and error handling.
- Improve the user interface with CSS/Bootstrap.
- Display prediction confidence or useful interpretation of the FWI value.
- Add model performance metrics to the application.
- Deploy the Flask application online.
- Add automated testing.
- Use a production WSGI server for deployment.

##  Author

**Harsh Raj**

This project was developed as an end-to-end machine learning project covering data preprocessing, model training, and Flask deployment.
