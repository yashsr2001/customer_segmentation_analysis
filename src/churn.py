def add_churn_flag(rfm, threshold=90):
    """
    Mark customers as churn risk if recency > threshold days
    """
    rfm['Churn_Risk'] = rfm['Recency'].apply(
        lambda x: 1 if x > threshold else 0
    )

    return rfm