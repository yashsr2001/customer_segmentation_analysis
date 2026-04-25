import pandas as pd
import datetime as dt


def load_data(path: str) -> pd.DataFrame:
    """
    Load dataset with proper encoding
    """
    return pd.read_csv(path, encoding='ISO-8859-1')


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and prepare raw retail data
    """
    df = df.copy()

    # Drop missing values
    df.dropna(inplace=True)

    # Remove invalid transactions
    df = df[df['Quantity'] > 0]
    df = df[df['UnitPrice'] > 0]

    # Convert date column
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # Create total price column
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

    return df


def create_rfm(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create RFM (Recency, Frequency, Monetary) table
    """
    # Snapshot date (1 day after last transaction)
    snapshot_date = df['InvoiceDate'].max() + dt.timedelta(days=1)

    # Aggregate RFM metrics
    rfm = df.groupby('CustomerID').agg({
        'InvoiceDate': lambda x: (snapshot_date - x.max()).days,
        'InvoiceNo': 'nunique',   # better than count
        'TotalPrice': 'sum'
    })

    # Rename columns
    rfm.columns = ['Recency', 'Frequency', 'Monetary']

    # Remove outliers (optional but recommended)
    rfm = rfm[(rfm['Monetary'] > 0)]

    return rfm


def add_rfm_scores(rfm: pd.DataFrame) -> pd.DataFrame:
    """
    Create RFM scores (1–5 scale)
    """
    rfm = rfm.copy()

    # Recency (lower is better)
    rfm['R_score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])

    # Frequency (higher is better)
    rfm['F_score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])

    # Monetary (higher is better)
    rfm['M_score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])

    # Combine scores
    rfm['RFM_Score'] = (
        rfm['R_score'].astype(str) +
        rfm['F_score'].astype(str) +
        rfm['M_score'].astype(str)
    )

    return rfm


def segment_customers(rfm: pd.DataFrame) -> pd.DataFrame:
    """
    Assign business-friendly customer segments
    """
    rfm = rfm.copy()

    def segment(row):
        if row['RFM_Score'] in ['555', '554', '545', '544']:
            return 'Champions'
        elif row['F_score'] >= 4 and row['M_score'] >= 4:
            return 'Loyal Customers'
        elif row['R_score'] <= 2:
            return 'At Risk'
        else:
            return 'Others'

    rfm['Segment'] = rfm.apply(segment, axis=1)

    return rfm