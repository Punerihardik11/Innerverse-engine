"""
Decision Rules Engine

Converts DimensionScores and UserProfile into actionable recommendations.
Implements the regulation-first principle and session matching logic from docs/BRAIN_SPEC.md.

This module bridges the profile classification layer and the user-facing output,
translating psychological insights into concrete action recommendations.
"""

from typing import TypedDict
from inner_core.scoring import DimensionScores
from inner_core.profile import UserProfile


class Recommendation(TypedDict):
    """
    Structured recommendation output with rhythm, sessions, priority, and next action.
    
    Fields:
        rhythm: Recommended session frequency (e.g., "2 sessions per week")
        sessions: List of recommended session types/names to pursue
        priority: Overall priority or mode (e.g., "Regulation First", "Balanced Growth")
        next_step: Actionable first step to take, derived from first session recommendation
    """
    rhythm: str
    sessions: list[str]
    priority: str
    next_step: str


# ============================================================================
# SESSION CATEGORIES
# ============================================================================
# Organized session types by therapeutic goal and readiness level

REGULATION_SESSIONS = [
    "Slow Yoga",
    "Breathwork",
    "Somatic Work",
]

ENERGY_SESSIONS = [
    "Gentle Movement",
    "Grounding Breathwork",
    "Nature-Based Practices",
]

ATTENTION_SESSIONS = [
    "Structured Sessions (45–60 min)",
    "Focus Practices",
    "Body Awareness Training",
]

IDENTITY_SESSIONS = [
    "Emotional Processing Circle",
    "Journaling & Reflection",
    "Self-Understanding Workshops",
]

EXPRESSION_SESSIONS = [
    "Creative Expression Sessions",
    "Artistic Exploration",
    "Voice & Movement Work",
]


# ============================================================================
# DECISION RULES & THRESHOLDS
# ============================================================================

DYSREGULATED_THRESHOLD = -5      # RL < -5 = severe dysregulation
UNSTABLE_LOW_THRESHOLD = -5       # ES < -5, AC < -5 = severe limitation
REGULATION_POINT = 0              # RL boundary between negative and positive


# ============================================================================
# RHYTHM CLASSIFICATION
# ============================================================================

def get_rhythm(RL: int) -> str:
    """
    Determine recommended session rhythm based on regulation level.
    
    Rhythm reflects how often sessions should occur, scaled to the user's
    capacity to engage with support work.
    
    Thresholds:
    - RL < -5: Severe dysregulation; intensive support needed
    - -5 <= RL <= 0: Mild dysregulation; moderate support recommended
    - RL > 0: Regulated baseline; flexible, sustainable approach
    
    Args:
        RL: Regulation Level score (-10 to +10)
        
    Returns:
        String describing recommended session frequency
    """
    if RL < DYSREGULATED_THRESHOLD:
        return "2 sessions per week"
    elif RL <= REGULATION_POINT:
        return "2–3 sessions per week"
    else:
        return "Flexible schedule + optional identity sessions"


# ============================================================================
# SESSION MATCHING
# ============================================================================

def get_regulation_sessions() -> list[str]:
    """
    Get regulation-focused sessions.
    
    Returns:
        List of session types for nervous system regulation
    """
    return REGULATION_SESSIONS.copy()


def get_sessions_for_dysregulation(scores: DimensionScores) -> list[str]:
    """
    Get sessions specifically for addressing dysregulation and low capacity.
    
    Used when regulation-first principle is active (RL < 0).
    Filters regulation sessions based on additional dimension scores to
    tailor the recommendation within the regulation category.
    
    Args:
        scores: DimensionScores with all dimension values
        
    Returns:
        List of regulation-focused sessions, possibly filtered/prioritized
    """
    sessions = []
    
    # Always include core regulation sessions
    sessions.extend(REGULATION_SESSIONS)
    
    # Add energy-specific sessions if energy is also very low
    if scores["ES"] < UNSTABLE_LOW_THRESHOLD:
        sessions.append("Grounding Breathwork")
    
    # Remove duplicates while preserving order
    seen = set()
    unique_sessions = []
    for session in sessions:
        if session not in seen:
            unique_sessions.append(session)
            seen.add(session)
    
    return unique_sessions


def get_balanced_sessions(scores: DimensionScores) -> list[str]:
    """
    Get session recommendations for users with adequate regulation.
    
    Used when RL >= 0, allowing expansion beyond immediate regulation
    to include capacity building, identity work, and expression support.
    
    Matches sessions to all dimension challenges and strengths.
    
    Args:
        scores: DimensionScores with all dimension values
        
    Returns:
        List of recommended sessions across all available categories
    """
    sessions = set()
    
    # Energy sessions if low
    if scores["ES"] < UNSTABLE_LOW_THRESHOLD:
        sessions.update(ENERGY_SESSIONS)
    
    # Attention sessions if scattered
    if scores["AC"] < UNSTABLE_LOW_THRESHOLD:
        sessions.add("Structured Sessions (45–60 min)")
    
    # Identity and expression sessions for balanced users
    if scores["EI"] > 2 or scores["SI"] > 0:
        sessions.update(IDENTITY_SESSIONS)
    
    if scores["ED"] > 0:
        sessions.update(EXPRESSION_SESSIONS)
    
    # If no specific sessions matched, offer balanced foundation
    if not sessions:
        sessions.update([
            "Gentle Movement",
            "Journaling & Reflection",
            "Creative Expression Sessions",
        ])
    
    return sorted(list(sessions))


# ============================================================================
# PRIORITY CLASSIFICATION
# ============================================================================

def get_priority(RL: int) -> str:
    """
    Determine overall priority or focus mode based on regulation.
    
    Priority reflects the system's recommendation about what the user should
    focus on: immediate regulation, growth, or balanced exploration.
    
    Args:
        RL: Regulation Level score (-10 to +10)
        
    Returns:
        String describing the overall priority focus
    """
    if RL < REGULATION_POINT:
        return "Regulation First"
    else:
        return "Balanced Growth"


# ============================================================================
# NEXT STEP GENERATION
# ============================================================================

def generate_next_step(first_session: str, RL: int) -> str:
    """
    Generate an actionable next step from the first recommended session.
    
    Translates session recommendations into a concrete, motivating action
    statement. Wording adapts based on regulation level:
    - If dysregulated (RL < 0): Focus on calming and stabilization
    - If regulated (RL > 0): Focus on growth and exploration
    
    Args:
        first_session: The first session from the recommendations list
        RL: Regulation Level score (-10 to +10)
        
    Returns:
        Motivating action statement (1-2 sentences)
    """
    # Action objects map (session → action context for dysregulated vs regulated)
    action_map = {
        "Slow Yoga": {
            "dysregulated": "a Slow Yoga session to calm your nervous system",
            "regulated": "Slow Yoga to deepen your body awareness",
        },
        "Breathwork": {
            "dysregulated": "Breathwork to settle and regulate",
            "regulated": "Breathwork to enhance your capacity for calm",
        },
        "Somatic Work": {
            "dysregulated": "Somatic Work to reconnect with your body",
            "regulated": "Somatic Work to explore deeper body awareness",
        },
        "Grounding Breathwork": {
            "dysregulated": "Grounding Breathwork to anchor yourself",
            "regulated": "Grounding Breathwork to deepen your practice",
        },
        "Gentle Movement": {
            "dysregulated": "gentle movement to release accumulated tension",
            "regulated": "Gentle Movement for mindful physical practice",
        },
        "Nature-Based Practices": {
            "dysregulated": "nature-based practices to find calm",
            "regulated": "Nature-Based Practices for restoration",
        },
        "Structured Sessions (45–60 min)": {
            "dysregulated": "a Structured Session to build focus capacity",
            "regulated": "Structured Sessions to strengthen attention",
        },
        "Focus Practices": {
            "dysregulated": "Focus Practices to rebuild concentration",
            "regulated": "Focus Practices to deepen focus",
        },
        "Body Awareness Training": {
            "dysregulated": "Body Awareness Training to reconnect with yourself",
            "regulated": "Body Awareness Training to advance your understanding",
        },
        "Emotional Processing Circle": {
            "dysregulated": "an Emotional Processing session to understand your feelings",
            "regulated": "an Emotional Processing Circle for deeper insights",
        },
        "Journaling & Reflection": {
            "dysregulated": "Journaling to process what you're experiencing",
            "regulated": "Journaling & Reflection to deepen self-understanding",
        },
        "Self-Understanding Workshops": {
            "dysregulated": "a Self-Understanding session to clarify your patterns",
            "regulated": "Self-Understanding Workshops to know yourself better",
        },
        "Creative Expression Sessions": {
            "dysregulated": "gentle Creative Expression when you're ready",
            "regulated": "Creative Expression Sessions to channel your drive",
        },
        "Artistic Exploration": {
            "dysregulated": "accessible Artistic forms to reconnect with creativity",
            "regulated": "Artistic Exploration to express your unique voice",
        },
        "Voice & Movement Work": {
            "dysregulated": "Voice & Movement Work as a form of release",
            "regulated": "Voice & Movement Work to embody your expression",
        },
    }
    
    # Determine context (dysregulated vs regulated)
    context = "dysregulated" if RL < REGULATION_POINT else "regulated"
    
    # Get action text, with fallback to generic
    if first_session in action_map:
        action = action_map[first_session][context]
    else:
        # Fallback for unexpected sessions
        action = f"{first_session.lower()} as your starting point"
    
    # Format as actionable statement with appropriate prefix
    if context == "dysregulated":
        return f"Begin with {action}."
    else:
        return f"Explore {action}."


# ============================================================================
# MAIN RECOMMENDATION BUILDER
# ============================================================================

def generate_recommendation(
    scores: DimensionScores,
    profile: UserProfile
) -> Recommendation:
    """
    Generate actionable recommendation from dimension scores and profile.
    
    This is the core decision function that implements BRAIN_SPEC.md rules:
    1. Regulation-First Principle: If RL < 0, prioritize regulation only
    2. Session Matching: Select sessions based on dimension thresholds
    3. Rhythm Assignment: Recommend frequency based on capacity
    
    The regulation-first principle ensures dysregulated users receive focused,
    manageable recommendations rather than overwhelming option overload.
    
    Process:
    1. Determine priority level based on RL
    2. If RL < 0 (dysregulated):
       - Set priority to "Regulation First"
       - Recommend only regulation sessions
       - Scale rhythm to support frequency
    3. If RL >= 0 (regulated):
       - Offer balanced sessions across all available categories
       - Allow identity and expression work
       - Provide flexible rhythm suggestions
    
    Args:
        scores: DimensionScores from scoring engine
            - RL (Regulation Level): Core decision variable
            - ES (Energy Stability): Secondary factor for session matching
            - AC (Attention Control): Secondary factor for session matching
            - EI, SI (Emotional dimensions): Influence identity recommendations
            - ED (Expression Drive): Influences expression recommendations
        
        profile: UserProfile from profile classification (informational)
            Used for context and validation; core logic driven by scores
        
    Returns:
        Recommendation TypedDict with:
            - rhythm: Recommended session frequency
            - sessions: List of session types to pursue
            - priority: Overall focus (Regulation First or Balanced Growth)
    """
    RL = scores["RL"]
    
    # Determine priority
    priority = get_priority(RL)
    
    # Get rhythm based on regulation level
    rhythm = get_rhythm(RL)
    
    # Determine sessions based on regulation status
    if RL < REGULATION_POINT:
        # REGULATION-FIRST PRINCIPLE: dysregulated users get focused recommendations
        sessions = get_sessions_for_dysregulation(scores)
    else:
        # Balanced users can engage with fuller range of offerings
        sessions = get_balanced_sessions(scores)
    
    # Generate actionable next step from first session
    next_step = generate_next_step(sessions[0], RL) if sessions else "Reach out for guidance."
    
    return {
        "rhythm": rhythm,
        "sessions": sessions,
        "priority": priority,
        "next_step": next_step,
    }
