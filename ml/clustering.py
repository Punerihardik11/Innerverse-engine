from sklearn.cluster import KMeans
import numpy as np
from typing import List

# Synthetic dataset for training the KMeans model
# Each row represents [stress, energy, clarity]
SYNTHETIC_DATA = np.array([
    [8, 2, 3],  # High stress, low energy, low clarity
    [2, 8, 7],  # Low stress, high energy, high clarity
    [5, 5, 5],  # Balanced
    [9, 3, 2],  # High stress, low clarity
    [3, 7, 8],  # Low stress, high clarity
    [4, 4, 4],  # Neutral
])

# Initialize and train the KMeans model
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(SYNTHETIC_DATA)

# Cluster label to user type mapping
CLUSTER_LABELS = {
    0: "High Stress / Low Clarity",
    1: "Balanced Growth Type",
    2: "Low Energy Type",
}

def predict_cluster(stress: float, energy: float, clarity: float) -> int:
    """
    Predict the cluster for a user based on stress, energy, and clarity.

    Args:
        stress (float): Stress level (1-10).
        energy (float): Energy level (1-10).
        clarity (float): Clarity level (1-10).

    Returns:
        int: Cluster label.

    Raises:
        ValueError: If inputs are out of the 1-10 range.
    """
    # Validate inputs
    if not (1 <= stress <= 10):
        raise ValueError("Stress must be between 1 and 10.")
    if not (1 <= energy <= 10):
        raise ValueError("Energy must be between 1 and 10.")
    if not (1 <= clarity <= 10):
        raise ValueError("Clarity must be between 1 and 10.")

    # Predict cluster
    user_input = np.array([[stress, energy, clarity]])
    cluster = kmeans.predict(user_input)[0]
    return cluster

def get_user_type(cluster: int) -> str:
    """
    Get the user type description for a given cluster label.

    Args:
        cluster (int): Cluster label.

    Returns:
        str: User type description.
    """
    return CLUSTER_LABELS.get(cluster, "Unknown")