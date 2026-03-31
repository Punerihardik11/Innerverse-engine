"""
Profile Classification Engine

Converts raw dimension scores (DimensionScores) into human-readable user profiles.
Implements the classification rules defined in docs/BRAIN_SPEC.md.

This module bridges the scoring engine and the decision engine, transforming
numerical scores into actionable profile classifications.
"""

from typing import TypedDict
from inner_core.scoring import DimensionScores


class UserProfile(TypedDict):
    """
    Structured user profile with classification labels and explanations.
    
    Each dimension includes both a concise label and a brief explanation in
    clear, human-readable language reflecting the user's current state.
    """
    regulation: str
    regulation_desc: str
    energy: str
    energy_desc: str
    attention: str
    attention_desc: str
    identity: str
    identity_desc: str
    expression: str
    expression_desc: str


# ============================================================================
# CLASSIFICATION THRESHOLDS
# ============================================================================
# Centralized threshold constants to avoid magic numbers scattered through logic

REGULATION_DYSREGULATED_THRESHOLD = -5  # RL < -5
REGULATION_ZERO_POINT = 0               # RL boundary between negative and positive

ENERGY_FATIGUE_THRESHOLD = -5           # ES < -5
ENERGY_ZERO_POINT = 0                   # ES boundary between negative and positive

ATTENTION_SCATTERED_THRESHOLD = -5      # AC < -5
ATTENTION_ZERO_POINT = 0                # AC boundary between negative and positive

EMOTIONAL_INTENSITY_THRESHOLD = 2       # EI > 2
SELF_INSIGHT_ZERO_POINT = 0             # SI boundary between negative and positive

EXPRESSION_DRIVE_THRESHOLD = 3          # ED > 3
EXPRESSION_REGULATION_POINT = 0         # RL boundary for expression classification


# ============================================================================
# CLASSIFICATION FUNCTIONS
# ============================================================================

def classify_regulation(RL: int) -> tuple[str, str]:
    """
    Classify regulation level based on nervous system state.
    
    Maps RL (Regulation Level) score to a state reflecting the user's capacity
    to manage stimulation and maintain nervous system equilibrium.
    
    Thresholds:
    - RL < -5: Severe dysregulation; external support likely needed
    - -5 <= RL <= 0: Fluctuating regulation; adaptive load management needed
    - RL > 0: Stable regulation with good coping capacity
    
    Args:
        RL: Regulation Level score (-10 to +10)
        
    Returns:
        Tuple of (label: str, description: str)
    """
    if RL < REGULATION_DYSREGULATED_THRESHOLD:
        return (
            "Overstimulated / Dysregulated",
            "Your nervous system is highly activated and may struggle to settle."
        )
    elif RL <= REGULATION_ZERO_POINT:
        return (
            "Fluctuating Nervous System",
            "Your regulation varies depending on circumstances and demands."
        )
    else:
        return (
            "Relatively Regulated",
            "You have good capacity to manage stimulation and stay grounded."
        )


def classify_energy(ES: int) -> tuple[str, str]:
    """
    Classify energy stability based on physical and temporal energy patterns.
    
    Maps ES (Energy Stability) score to describe the user's typical energy
    availability and consistency across waking hours and days.
    
    Thresholds:
    - ES < -5: Chronic low energy; fatigue is primary limiting factor
    - -5 <= ES <= 0: Unpredictable energy; boom/bust patterns
    - ES > 0: Reliable energy with good distribution
    
    Args:
        ES: Energy Stability score (-10 to +10)
        
    Returns:
        Tuple of (label: str, description: str)
    """
    if ES < ENERGY_FATIGUE_THRESHOLD:
        return (
            "Low Energy / Fatigue Dominant",
            "Fatigue is a primary factor limiting your availability and capacity."
        )
    elif ES <= ENERGY_ZERO_POINT:
        return (
            "Unstable Energy",
            "Your energy fluctuates; some days are stronger than others."
        )
    else:
        return (
            "Stable Energy",
            "You have consistent energy available across your day and week."
        )


def classify_attention(AC: int) -> tuple[str, str]:
    """
    Classify attention control based on focus and task completion capacity.
    
    Maps AC (Attention Control) score to describe the user's ability to
    maintain focus, initiate tasks, and see them through to completion.
    
    Thresholds:
    - AC < -5: Severe focus fragmentation; sustained attention very difficult
    - -5 <= AC <= 0: Episodic focus; requires environmental optimization
    - AC > 0: Reliable focus capacity and task completion
    
    Args:
        AC: Attention Control score (-10 to +10)
        
    Returns:
        Tuple of (label: str, description: str)
    """
    if AC < ATTENTION_SCATTERED_THRESHOLD:
        return (
            "Highly Scattered",
            "Sustained focus is very challenging; significant environmental support may help."
        )
    elif AC <= ATTENTION_ZERO_POINT:
        return (
            "Start-Stop Pattern",
            "You can focus when conditions are right, but consistency is difficult."
        )
    else:
        return (
            "Focused / Structured",
            "You can maintain attention and see tasks through to completion."
        )


def classify_identity(EI: int, SI: int) -> tuple[str, str]:
    """
    Classify identity pattern based on emotional intensity and self-insight.
    
    Maps the combination of EI (Emotional Intensity) and SI (Self-Insight)
    to describe the user's relationship with their own emotional experience
    and internal awareness.
    
    Thresholds & Logic:
    - High EI + Low SI: Reactive emotional responses without understanding
    - High EI + High SI: Strong feelings paired with deep self-knowledge
    - Low EI + Low SI: Emotional detachment or avoidant coping
    - Otherwise: Balanced emotional awareness and healthy development
    
    Args:
        EI: Emotional Intensity score (-10 to +10)
        SI: Self-Insight score (-10 to +10)
        
    Returns:
        Tuple of (label: str, description: str)
    """
    if EI > EMOTIONAL_INTENSITY_THRESHOLD and SI < SELF_INSIGHT_ZERO_POINT:
        return (
            "Overwhelmed / Reactive Pattern",
            "You feel intensely but may react before reflecting on what's happening."
        )
    elif EI > EMOTIONAL_INTENSITY_THRESHOLD and SI >= SELF_INSIGHT_ZERO_POINT:
        return (
            "Deep Reflective Pattern",
            "You feel deeply and take time to understand your emotional landscape."
        )
    elif EI <= EMOTIONAL_INTENSITY_THRESHOLD and SI < SELF_INSIGHT_ZERO_POINT:
        return (
            "Detached / Avoidant Pattern",
            "You may protect yourself by stepping back from your emotions."
        )
    else:
        return (
            "Balanced / Emerging Awareness",
            "You're developing a healthy relationship with your emotional experience."
        )


def classify_expression(ED: int, RL: int) -> tuple[str, str]:
    """
    Classify expression readiness based on creativity drive and regulation.
    
    Maps the combination of ED (Expression Drive) and RL (Regulation Level)
    to describe the user's capacity to channel creative impulses into
    productive output.
    
    Thresholds & Logic:
    - High ED + Low RL: Creative energy present but dysregulation blocks output
    - High ED + High RL: Creative energy channeled effectively into expression
    - Low ED: Early exploration phase; creative interests developing
    
    Args:
        ED: Expression Drive score (-10 to +10)
        RL: Regulation Level score (-10 to +10)
        
    Returns:
        Tuple of (label: str, description: str)
    """
    if ED > EXPRESSION_DRIVE_THRESHOLD and RL < EXPRESSION_REGULATION_POINT:
        return (
            "Blocked Creator",
            "You have creative energy but regulation challenges limit your output."
        )
    elif ED > EXPRESSION_DRIVE_THRESHOLD and RL >= EXPRESSION_REGULATION_POINT:
        return (
            "Ready to Express",
            "You have both the drive and capacity to channel creativity into creation."
        )
    else:
        return (
            "Exploration Phase",
            "You're exploring what forms of expression matter to you."
        )


# ============================================================================
# MAIN PROFILE BUILDER
# ============================================================================

def build_user_profile(scores: DimensionScores) -> UserProfile:
    """
    Build a complete user profile from dimension scores.
    
    This is the main entry point that converts raw dimension scores
    (output from the scoring engine) into a human-readable profile
    that can be presented to users or fed into the decision engine.
    
    The profile captures five major pattern categories with both concise
    labels and brief explanatory text:
    
    1. regulation: Nervous system state and stimulation management capacity
    2. energy: Physical and temporal energy availability patterns
    3. attention: Focus, initiation, and task completion capacity
    4. identity: Emotional reactivity and self-awareness patterns
    5. expression: Creative output readiness and channeling ability
    
    Args:
        scores: DimensionScores TypedDict containing:
            - RL (Regulation Level): Nervous system state
            - ES (Energy Stability): Energy patterns
            - AC (Attention Control): Focus capacity
            - EI (Emotional Intensity): Emotional reactivity
            - SI (Self-Insight): Self-awareness
            - ED (Expression Drive): Creative impulse
        
    Returns:
        UserProfile TypedDict with labels and descriptions for each dimension
        pattern, ready for presentation or downstream decision logic
    """
    reg_label, reg_desc = classify_regulation(scores["RL"])
    en_label, en_desc = classify_energy(scores["ES"])
    att_label, att_desc = classify_attention(scores["AC"])
    id_label, id_desc = classify_identity(scores["EI"], scores["SI"])
    expr_label, expr_desc = classify_expression(scores["ED"], scores["RL"])
    
    return {
        "regulation": reg_label,
        "regulation_desc": reg_desc,
        "energy": en_label,
        "energy_desc": en_desc,
        "attention": att_label,
        "attention_desc": att_desc,
        "identity": id_label,
        "identity_desc": id_desc,
        "expression": expr_label,
        "expression_desc": expr_desc,
    }
