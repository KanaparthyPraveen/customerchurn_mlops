# Customer Churn Prediction - MLOps

An end-to-end Machine Learning Operations (MLOps) project that predicts customer churn probability and risk levels based on customer account parameters, contracts, and usage patterns.

The project features a high-performance **Gradient Boosting** classification pipeline, an interactive **anti-slop web frontend**, and a unified **FastAPI** backend service with full test coverage, Docker containerization, and Vercel serverless deployment support.

---

## 🚀 Quick Start (Local Setup)

### 1. Clone the Repository
```bash
git clone https://github.com/KanaparthyPraveen/customerchurn_mlops.git
cd customerchurn_mlops
```

### 2. Create and Activate a Virtual Environment

**On Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**On macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
*(Optional: For MLflow experiment tracking, install `pip install -r requirements-dev.txt`)*

---

## 💻 How to Run the Project (Standard Command)

Running the standard entrypoint starts both the backend API and serves the interactive frontend web application in one command:

```bash
python main.py
```

*Your default browser (Google Chrome, Edge, etc.) will automatically open to `http://localhost:8000/`.*

### Alternative Commands

* **Using Uvicorn with auto-reload (Development Mode):**
  ```bash
  uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
  ```

* **Running the FastAPI application module directly:**
  ```bash
  python app/main.py
  ```

---

## 🌐 Application URL Reference

Once the server is running, open your browser and navigate to:

| Interface | URL | Description |
|---|---|---|
| **Landing Page** | [http://localhost:8000/](http://localhost:8000/) | Clean, anti-slop overview with model metrics and schema |
| **Prediction Form** | [http://localhost:8000/prediction](http://localhost:8000/prediction) | Interactive form to input customer details and run inference |
| **Prediction Result** | [http://localhost:8000/result](http://localhost:8000/result) | Visual risk score, probability, risk breakdown, and actions |
| **API Documentation** | [http://localhost:8000/docs](http://localhost:8000/docs) | Interactive Swagger UI for testing API endpoints |
| **Health Check** | [http://localhost:8000/health](http://localhost:8000/health) | API health and status check endpoint |

*(Note: `http://127.0.0.1:8000/` also works interchangeably with `http://localhost:8000/`)*

---

## 🐳 Docker Containerization

Run the entire application in a container without configuring a local Python environment.

### Option 1: Docker CLI
```bash
# Build the Docker image
docker build -t customer-churn-app .

# Run the container
docker run -p 8000:8000 customer-churn-app
```
Then open [http://localhost:8000](http://localhost:8000) in your browser.

### Option 2: Docker Compose
```bash
docker compose up --build
```

---

## ☁️ Deploying to Vercel (Backend + Frontend)

### Can you deploy the Python backend to Vercel?
**Yes!** Vercel natively supports Python Serverless Functions via the `@vercel/python` runtime. This project is pre-configured with:
* `vercel.json`: Directs all incoming web requests to the ASGI serverless handler.
* `api/index.py`: Serverless handler bridging Vercel to the FastAPI `app`.
* Lean `requirements.txt`: Tailored to stay well within Vercel's 250MB serverless bundle limit.

### How to Deploy to Vercel:

1. **Push your code to GitHub:**
   ```bash
   git push origin main
   ```
2. **Import into Vercel:**
   * Go to [vercel.com](https://vercel.com) and log in.
   * Click **"Add New Project"** -> **"Import Git Repository"**.
   * Select `customerchurn_mlops`.
   * Leave default settings (Vercel automatically detects `vercel.json` and Python).
   * Click **"Deploy"**.

3. **Important notes about Vercel for ML:**
   * **Cold Starts:** Because Vercel is serverless, the first request after being idle may take 2–3 seconds while Python initializes `scikit-learn` and loads the model into RAM. Subsequent requests will be instant.
   * **Alternative (Continuous Containers):** If you prefer zero cold starts and a 24/7 running server, platforms like **Render**, **Railway**, **Fly.io**, or **Koyeb** can run the included `Dockerfile` directly for free or low cost.

---

## 🛠️ Machine Learning Pipeline Commands

All data processing, model training, evaluation, and experiment tracking scripts are organized in the `src/` directory:

### 1. Data Preprocessing & Feature Engineering
Inspect and test dataset encoding and engineered features:
```bash
python src/preprocessing.py
```

### 2. Train the Model
Train the Gradient Boosting pipeline on the 6,000-record dataset and save the serialized model to `models/churn_model.pkl`:
```bash
python src/train.py
```
*Current test accuracy: **90.0%** with 5-fold cross-validation.*

### 3. Model Evaluation
Evaluate the trained model on the full dataset, computing classification metrics and confusion matrix:
```bash
python src/evaluate.py
```

### 4. MLflow Experiment Tracking
Log model hyperparameters, accuracy metrics, and artifacts to MLflow:
```bash
# Ensure MLflow is installed:
pip install -r requirements-dev.txt

# Run tracking:
python src/mlflow_tracking.py

# Launch dashboard:
mlflow ui --backend-store-uri sqlite:///mlflow.db
```
Then visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

---

## 🧪 Running Unit Tests

Run the automated test suite with pytest:
```bash
pytest -v
```

---

## 📊 Dataset Schema (`data/customer_churn.csv`)

The dataset contains 6,000 customer records with balanced churn patterns:

| Feature | Type | Range / Values | Description |
|---|---|---|---|
| `customer_id` | String | `C0001` - `C6000` | Unique customer identifier |
| `gender` | String / Int | `Male` (1), `Female` (0) | Account holder gender |
| `senior_citizen` | Int | `0`, `1` | Senior citizen indicator (65+ years) |
| `tenure` | Integer | `1` - `72` | Months subscribed with the service |
| `monthly_charges`| Float | `18.0` - `120.0` | Recurring monthly bill in USD |
| `contract` | String / Int | `Month-to-month` (0), `One year` (1), `Two year` (2) | Account commitment type |
| `internet_service` | String / Int | `DSL` (0), `Fiber optic` (1) | Internet connection type |
| `churn` | String / Int | `Yes` (1), `No` (0) | Target variable: whether customer cancelled |

---

## 📁 Project Structure

```text
customerchurn_mlops/
├── api/
│   └── index.py             # Vercel serverless function entrypoint
├── app/
│   └── main.py              # FastAPI application & prediction endpoints
├── data/
│   └── customer_churn.csv   # 6,000-row customer dataset
├── frontend/
│   ├── index.html           # Anti-slop landing page
│   ├── prediction.html      # Customer information & prediction form
│   └── result.html          # Prediction outcome & retention recommendations
├── models/
│   └── churn_model.pkl      # Trained Gradient Boosting pipeline artifact
├── src/
│   ├── preprocessing.py     # Data transformation & feature engineering
│   ├── train.py             # Model training with cross-validation
│   ├── evaluate.py          # Comprehensive evaluation & confusion matrix
│   └── mlflow_tracking.py   # MLflow experiment tracking
├── tests/
│   └── test_api.py          # Automated API and endpoint unit tests
├── .dockerignore            # Docker build ignore patterns
├── .gitignore               # Git ignored files & directories
├── docker-compose.yml       # Docker compose orchestration
├── Dockerfile               # Production container definition
├── main.py                  # Standard unified entrypoint
├── requirements.txt         # Core dependencies (production & Vercel friendly)
├── requirements-dev.txt     # Development & MLflow dependencies
├── vercel.json              # Vercel deployment configuration
└── README.md                # Project documentation
```
