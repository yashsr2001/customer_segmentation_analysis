import matplotlib.pyplot as plt
import seaborn as sns


def plot_clusters(rfm):
    plt.figure()
    sns.boxplot(x='Cluster', y='Monetary', data=rfm)
    plt.title("Monetary Value by Cluster")
    plt.show()


def plot_churn(rfm):
    plt.figure()
    sns.countplot(x='Churn_Risk', data=rfm)
    plt.title("Churn Risk Distribution")
    plt.show()