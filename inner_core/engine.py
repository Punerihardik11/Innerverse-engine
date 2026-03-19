"""
engine.py

This is the core of the Innerverse Engine. It connects all components of the system, including ML clustering, rule-based recommendations, and pathway stage assignment.

Author: Hardik Waghmare
Date: March 19, 2026
"""

from ml.clustering import predict_cluster, get_user_type
from inner_core.rules import recommend_session
from inner_core.pathway import get_stage
from typing import Dict, Any, TypedDict

# Define a TypedDict for structured output
class EngineOutput(TypedDict):
    user_type: str
    stage: str
    recommendation: str

def validate_range(value: float, name: str, min_value: float = 1, max_value: float = 10) -> None:
    """
    Validates that a given value is within a specified range.

    Args:
        value (float): The value to validate.
        name (str): The name of the parameter (used in error messages).
        min_value (float): Minimum allowed value (inclusive).
        max_value (float): Maximum allowed value (inclusive).

    Raises:
        ValueError: If the value is not within the specified range.
    """
    if not (min_value <= value <= max_value):
        raise ValueError(f"{name} must be between {min_value} and {max_value}. Got: {value}")

def run_engine(stress: float, energy: float, clarity: float) -> EngineOutput:
    """
    Main pipeline of the transformation system.

    Args:
        stress (float): Stress level of the user (1-10).
        energy (float): Energy level of the user (1-10).
        clarity (float): Clarity level of the user (1-10).

    Returns:
        EngineOutput: A dictionary containing the user type, stage, and recommendation.

    Raises:
        ValueError: If any input is out of the valid range.
        RuntimeError: If an error occurs during the pipeline execution.
    """
    # Input validation
    try:
        validate_range(stress, "stress")
        validate_range(energy, "energy")
        validate_range(clarity, "clarity")
    except ValueError as e:
        raise ValueError(f"Input validation error: {e}") from e

    try:
        # Step 1: ML Classification
        cluster = predict_cluster(stress, energy, clarity)
        user_type = get_user_type(cluster)
        
        # Step 2: Rule-based recommendation
        recommendation = recommend_session(stress, energy, clarity, cluster)

        # Step 3: Pathway stage assignment
        stage = get_stage(stress, clarity)

        return {
            "user_type": user_type,
            "stage": stage,
            "recommendation": recommendation
        }

    except Exception as e:
        raise RuntimeError(f"An error occurred in the engine pipeline: {e}") from e