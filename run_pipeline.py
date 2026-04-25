from src.rfm import load_data, preprocess, create_rfm
from src.clustering import apply_kmeans
from src.churn import add_churn_flag

df = load_data("data/online_retail.csv")
df = preprocess(df)

rfm = create_rfm(df)
rfm, model = apply_kmeans(rfm)

rfm = add_churn_flag(rfm)

print(rfm.head())