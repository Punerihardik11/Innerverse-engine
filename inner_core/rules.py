import random

def recommend_session(stress: float, energy: float, clarity: float, cluster: int) -> str:
    """
    Recommend a transformation session based on user inputs, cluster, and weighted decision logic.

    Args:
        stress (float): Stress level (1-10).
        energy (float): Energy level (1-10).
        clarity (float): Clarity level (1-10).
        cluster (int): Cluster label.

    Returns:
        str: Recommended session type.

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

    # Define session options and scoring weights
    sessions = {
        "Breathwork": 0,
        "Somatic Release": 0,
        "Inner Child Work": 0,
        "Mindfulness Reset": 0,
        "Energy Activation": 0,
    }

    # Threshold-based scoring
    if stress > 7:
        sessions["Breathwork"] += 2
        sessions["Somatic Release"] += 2
    if energy < 4:
        sessions["Energy Activation"] += 2
    if clarity < 4:
        sessions["Inner Child Work"] += 2
        sessions["Mindfulness Reset"] += 1

    # Cluster-based scoring
    if cluster == 0:  # High stress cluster
        sessions["Breathwork"] += 2
        sessions["Somatic Release"] += 1
    elif cluster == 1:  # Balanced growth cluster
        sessions["Mindfulness Reset"] += 2
    elif cluster == 2:  # Low energy cluster
        sessions["Energy Activation"] += 2

    # Select session with highest score
    max_score = max(sessions.values())
    top_sessions = [session for session, score in sessions.items() if score == max_score]

    # Tie-break randomness if scores are equal
    return random.choice(top_sessions)