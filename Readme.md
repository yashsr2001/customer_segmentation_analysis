# 🚀  Customer Segmentation — `README.md`

```md
# 👥 Customer Segmentation & RFM Analysis (Streamlit App)

## 📌 Overview
This project segments customers based on purchasing behavior using **RFM Analysis (Recency, Frequency, Monetary)** and **K-Means clustering**.

It includes a Streamlit app for interactive customer insights and churn detection.

---

## 🎯 Problem Statement
Businesses need to identify:
- High-value customers  
- At-risk customers  
- Customer behavior patterns  

This project enables data-driven segmentation for targeted strategies.

---

## 📊 Dataset
- Online Retail Dataset (UCI / Kaggle)

### Key Columns Used:
- CustomerID  
- InvoiceDate  
- Quantity  
- UnitPrice  
- InvoiceNo  

---

## ⚙️ Approach

### 1. Data Preprocessing
- Removed invalid transactions  
- Created TotalPrice feature  
- Converted date fields  

### 2. RFM Analysis
- Recency → Days since last purchase  
- Frequency → Number of purchases  
- Monetary → Total spend  

### 3. Clustering (K-Means)
- Segmented customers into groups  
- Identified behavior patterns  

### 4. Business Segmentation
- Champions  
- Loyal Customers  
- At Risk  
- Others  

### 5. Churn Detection
- Customers inactive for >90 days marked as high risk  

---

## 📈 Key Insights
- Top customer segments contribute significantly to revenue  
- High recency customers are likely to churn  
- Enables targeted marketing strategies  

---

## 🚀 Streamlit App Features
- Upload retail dataset  
- Automatic RFM calculation  
- Customer segmentation  
- Churn risk visualization  
- Cluster analysis  

---

## 🛠️ Tech Stack
- Python  
- Pandas, NumPy  
- Scikit-learn (K-Means)  
- Matplotlib, Seaborn  
- Streamlit  

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
streamlit run app_segmentation.py"# customer_segmentation_analysis" 
