import pandas as pd
import sqlite3
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def load_vendor_invoice_data():
    "Load vendor invoice data from sqlite db"

    db_path = PROJECT_ROOT / "data" / "inventory.db"
    conn = sqlite3.connect(db_path)
    query = """
    WITH purchase_agg AS (
        SELECT
            p.PONumber,
            COUNT(DISTINCT p.Brand) AS total_brands,
            SUM(p.Quantity) AS total_item_quantity,
            SUM(p.Dollars) AS total_item_dollars,
            AVG(JULIANDAY(p.ReceivingDate) - JULIANDAY(p.PODate)) AS avg_receiving_delay
        FROM purchases p
        GROUP BY p.PONumber
        
    )

    SELECT
        vi.PONumber,
        vi.Quantity AS invoice_quantity,
        vi.Dollars AS invoice_dollars,
        vi.Freight,
        (JULIANDAY(vi.InvoiceDate) - JULIANDAY(vi.PODate)) AS days_po_to_invoice,
        (JULIANDAY(vi.PayDate) - JULIANDAY(vi.InvoiceDate)) AS days_to_pay,
        pa.total_brands,
        pa.total_item_quantity,
        pa.total_item_dollars,
        pa.avg_receiving_delay
        
    FROM vendor_invoice vi
    LEFT JOIN purchase_agg pa
        ON vi.PONumber = pa.PONumber
    
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def create_invoice_risk_label(row):
    #Invoice total mismatch with item-level total
    if (abs(row["invoice_dollars"] - row["total_item_dollars"]) > 5):
        return 1

    #Abnormally high receivng delay
    if row["avg_receiving_delay"] > 10:
        return 1

    return 0

def apply_label(df):
    df["flag_invoice"] = df.apply(create_invoice_risk_label, axis=1)
    return df


def split_data(df, features, target):
    X= df[features]
    y = df[target]

    return train_test_split(
        X, y, test_size=0.2, random_state = 42        
    )


def scale_features(X_train, X_test, scaler_path):
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    scaler_file = Path(scaler_path)
    scaler_file.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(scaler, scaler_file)
    return X_train_scaled, X_test_scaled