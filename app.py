from flask import Flask, render_template, request
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import os

app = Flask(__name__)

# Cluster labels berdasarkan karakteristik
CLUSTER_LABELS = {
    0: "Pelanggan Biasa",
    1: "Pelanggan Premium",
    2: "Pelanggan Hemat",
    3: "Pelanggan Loyal",
    4: "Pelanggan Pasif"
}

def process_clustering(num_clusters=5):
    # Load dataset
    try:
        df = pd.read_csv("customer_segmentation.csv")
    except FileNotFoundError:
        return None, None, None, "File data tidak ditemukan!"

    # Pilih fitur
    features = ["Annual Income (k$)", "Spending Score (1-100)"]
    X = df[features]

    # Normalisasi data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Elbow Method
    inertia = []
    k_range = range(1, 11)

    for k in k_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X_scaled)
        inertia.append(kmeans.inertia_)

    # Simpan visualisasi Elbow Method
    plt.figure(figsize=(8, 5))
    plt.plot(k_range, inertia, 'bo-', linewidth=2, markersize=8)
    plt.xlabel('Number of Clusters (K)', fontsize=12)
    plt.ylabel('Inertia', fontsize=12)
    plt.title('Elbow Method for Optimal K', fontsize=14, fontweight='bold')
    plt.xticks(k_range)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('static/elbow.png')
    plt.close()

    # Clustering final dengan K yang dipilih user
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=10)
    df["Cluster"] = kmeans.fit_predict(X_scaled)
    
    # Tambahkan label cluster
    df["Kategori"] = df["Cluster"].map(CLUSTER_LABELS)

    # Simpan visualisasi scatter plot
    plt.figure(figsize=(10, 6))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    for i in range(num_clusters):
        cluster_data = df[df["Cluster"] == i]
        plt.scatter(
            cluster_data["Annual Income (k$)"],
            cluster_data["Spending Score (1-100)"],
            c=colors[i % len(colors)],
            label=CLUSTER_LABELS.get(i, f"Cluster {i}"),
            s=100,
            alpha=0.7,
            edgecolors='white',
            linewidth=1
        )
    
    # Plot centroid
    centroids = scaler.inverse_transform(kmeans.cluster_centers_)
    plt.scatter(
        centroids[:, 0], 
        centroids[:, 1], 
        c='black', 
        marker='X', 
        s=200, 
        label='Centroid'
    )
    
    plt.xlabel("Annual Income (k$)", fontsize=12)
    plt.ylabel("Spending Score (1-100)", fontsize=12)
    plt.title("Customer Segmentation with K-Means Clustering", fontsize=14, fontweight='bold')
    plt.legend(loc='upper right', fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("static/cluster.png")
    plt.close()

    # Format tabel
    table_html = df.to_html(classes="table table-bordered table-striped table-hover", index=False)
    
    return table_html, df["Kategori"].value_counts().to_dict(), num_clusters, None


from flask import Flask, render_template, request
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import os

app = Flask(__name__)

# Cluster labels berdasarkan karakteristik
CLUSTER_LABELS = {
    0: "Pelanggan Biasa",
    1: "Pelanggan Premium",
    2: "Pelanggan Hemat",
    3: "Pelanggan Loyal",
    4: "Pelanggan Pasif"
}

def process_clustering(num_clusters=5):
    # Load dataset
    try:
        df = pd.read_csv("customer_segmentation.csv")
    except FileNotFoundError:
        return None, None, None, "File data tidak ditemukan!"

    # Pilih fitur
    features = ["Annual Income (k$)", "Spending Score (1-100)"]
    X = df[features]

    # Normalisasi data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Elbow Method
    inertia = []
    k_range = range(1, 11)

    for k in k_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X_scaled)
        inertia.append(kmeans.inertia_)

    # Simpan visualisasi Elbow Method
    plt.figure(figsize=(8, 5))
    plt.plot(k_range, inertia, 'bo-', linewidth=2, markersize=8)
    plt.xlabel('Number of Clusters (K)', fontsize=12)
    plt.ylabel('Inertia', fontsize=12)
    plt.title('Elbow Method for Optimal K', fontsize=14, fontweight='bold')
    plt.xticks(k_range)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('static/elbow.png')
    plt.close()

    # Clustering final dengan K yang dipilih user
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=10)
    df["Cluster"] = kmeans.fit_predict(X_scaled)
    
    # Tambahkan label cluster
    df["Kategori"] = df["Cluster"].map(CLUSTER_LABELS)

    # Simpan visualisasi scatter plot
    plt.figure(figsize=(10, 6))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    for i in range(num_clusters):
        cluster_data = df[df["Cluster"] == i]
        plt.scatter(
            cluster_data["Annual Income (k$)"],
            cluster_data["Spending Score (1-100)"],
            c=colors[i % len(colors)],
            label=CLUSTER_LABELS.get(i, f"Cluster {i}"),
            s=100,
            alpha=0.7,
            edgecolors='white',
            linewidth=1
        )
    
    # Plot centroid
    centroids = scaler.inverse_transform(kmeans.cluster_centers_)
    plt.scatter(
        centroids[:, 0], 
        centroids[:, 1], 
        c='black', 
        marker='X', 
        s=200, 
        label='Centroid'
    )
    
    plt.xlabel("Annual Income (k$)", fontsize=12)
    plt.ylabel("Spending Score (1-100)", fontsize=12)
    plt.title("Customer Segmentation with K-Means Clustering", fontsize=14, fontweight='bold')
    plt.legend(loc='upper right', fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("static/cluster.png")
    plt.close()

    # Format tabel
    table_html = df.to_html(classes="table table-bordered table-striped table-hover", index=False)
    
    return table_html, df["Kategori"].value_counts().to_dict(), num_clusters, None


@app.route("/", methods=["GET", "POST"])
def index():
    num_clusters = int(request.form.get("clusters", 5)) if request.method == "POST" else 5
    
    table, cluster_counts, k_used, error = process_clustering(num_clusters)
    
    if error:
        return render_template("index.html", error=error)
    
    return render_template(
        "index.html", 
        table=table, 
        cluster_counts=cluster_counts,
        k_used=k_used,
        k_options=list(range(2, 11))
    )


if __name__ == "__main__":
    if not os.path.exists("static"):
        os.makedirs("static")
    app.run(debug=True)


if __name__ == "__main__":
    if not os.path.exists("static"):
        os.makedirs("static")
    app.run(debug=True)