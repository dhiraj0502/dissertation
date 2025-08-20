import pandas as pd

def cluster_incidents():
    print("\nClustering incidents by RootCause + PID...")
    df = pd.read_csv("incident_reports.csv")

    clusters = df.groupby(["RootCause", "PID"]).agg({
        "Timestamp": list
    }).reset_index()

    print("\nIncident Clusters:")
    for _, row in clusters.iterrows():
        print(f"\nRootCause: {row['RootCause']} | PID={row['PID']}")
        print(f"   Timestamps: {', '.join(map(str, row['Timestamp'][:3]))}...")

    clusters.to_csv("incident_clusters.csv", index=False)
    print("\nIncident clusters saved to incident_clusters.csv")

if __name__ == "__main__":
    cluster_incidents()
