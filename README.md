# 📦 Invoice Intelligence System

An interactive, machine-learning-powered application for vendor invoice analytics. The system provides two prediction modules to help finance and procurement teams estimate freight expenses and identify invoices that may need additional review.

## 🚀 Project Overview

Vendor invoice verification can involve repetitive manual checks and can make it difficult to identify unusual costs consistently. This project brings two predictive workflows together in a Streamlit application:

1. **Freight Cost Prediction** – estimates the freight cost using invoice quantity and invoice value.
2. **Invoice Risk Flagging** – predicts whether an invoice should be sent for manual approval based on invoice, freight, and received-item information.

The application is designed as a decision-support tool. Its predictions should be reviewed alongside business rules and supporting invoice documents.

## ✨ Features

### 1. Freight Cost Prediction

Enter:
- **Quantity**
- **Invoice Dollars**

The application passes these values to the freight inference module and displays the estimated freight cost.

### 2. Invoice Manual Approval Flag

Enter:
- **Invoice Quantity**
- **Invoice Dollars**
- **Freight Cost**
- **Total Item Quantity**
- **Total Item Dollars**

The invoice inference module evaluates the supplied information and returns a prediction:

- **Manual Approval Required** – the invoice is flagged for review.
- **Safe for Auto-Approval** – the model does not flag the invoice.

### 3. Streamlit Interface

- Wide-layout dashboard.
- Sidebar model selection.
- Separate input forms for each prediction workflow.
- Prediction results and error messages displayed in the application.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and prediction logic |
| Pandas | Structured input data handling |
| NumPy | Numerical computing |
| Scikit-learn | Machine learning ecosystem |
| Streamlit | Interactive web application |
| Joblib | Common model-serialization dependency (if used by the inference modules) |
| Git & GitHub | Version control and project hosting |

## 🧠 Application Workflow

```text
                  User opens Streamlit app
                            |
                            v
                     Select a module
                      /           \
                     /             \
        Freight Cost Prediction   Invoice Risk Flagging
                 |                       |
          Enter quantity and       Enter invoice, freight,
          invoice dollars          and received-item details
                 |                       |
                 v                       v
        Freight inference          Invoice-risk inference
                 |                       |
                 v                       v
        Predicted freight          Manual approval flag
              cost                 (Flagged / Not flagged)
```

## 📁 Project Structure

The application entry point and inference module names are confirmed by `app.py`. Keep the model artifacts and supporting files in the locations expected by the inference code.

```text
invoice-intelligence-system/
│
├── app.py
├── inference/
│   ├── predict_freight_cost.py
│   └── predict_invoice_flag.py
│
├── requirements.txt
├── README.md
│
└── ...                    # Training scripts, notebooks, data and model files
```

> The exact names and locations of training scripts, datasets, notebooks, and saved model files depend on the files included in the repository. Update this tree to match the final committed folder structure.

## ⚙️ Getting Started

### Prerequisites

- Python 3.9 or later
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/tanish0201/invoice-intelligence-system.git
cd invoice-intelligence-system
```

If the application files are inside a nested project directory, change into that directory before running the following commands.

### 2. Create and activate a virtual environment

**Windows (PowerShell / Command Prompt):**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

If `requirements.txt` is present:

```bash
pip install -r requirements.txt
```

Otherwise, install the application's core packages:

```bash
pip install streamlit pandas numpy scikit-learn joblib
```

Add any additional packages required by the inference modules to `requirements.txt`.

### 4. Run the application

From the directory containing `app.py`, run:

```bash
streamlit run app.py
```

Streamlit will provide a local URL in the terminal. Open that URL in your browser to use the application.

## 🗂️ Model and Inference Notes

The Streamlit application imports its prediction functions from:

- `inference.predict_freight_cost`
- `inference.predict_invoice_flag`

The corresponding functions are expected to expose:

- `predict_freight(input_data)` and return a result containing `Predicted_Freight`.
- `predict_invoice_flag(input_data)` and return a result containing `Predicted_Flag`.

The required trained model files must be available at the paths used inside those inference modules. The application catches prediction exceptions and displays an error message in the interface.


## 👨‍💻 Author

**Tanish Anand**

- GitHub: [@tanish0201](https://github.com/tanish0201)
- Project: [Invoice Intelligence System](https://github.com/tanish0201/invoice-intelligence-system)

---

If you find this project useful, consider giving the repository a ⭐ on GitHub.
