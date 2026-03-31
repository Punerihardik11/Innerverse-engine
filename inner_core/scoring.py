"""
InnerMap Engine - Scoring System

Converts user answers into dimension scores using predefined rules.

Flow:
  1. calculate_scores() → raw dimension values
  2. normalize_scores() → clamped to [-10, +10]
  3. compute_dimension_scores() → final aggregated scores (wrapper)

Extensible design: Add new scoring rules by extending QUESTION_SCORING_RULES.
"""

from typing import TypedDict, Dict, Any
from inner_core.questions import (
    UserAnswers,
    BodyState,
    EaseOfSlowDown,
    OverwhelmFrequency,
    StressResponse,
    AfterLongDay,
    EnergyPattern,
    WakeupFeeling,
    SleepConsistency,
    PhysicalFatigue,
    EnergyDuration,
    FocusDuration,
    WorkConsistency,
    FinishRate,
    MindState,
    BoringTasks,
    EmotionalIntensity,
    EmotionalUnderstanding,
    ThinkingVsFeelings,
    EmotionalProcessing,
    ReflectionFrequency,
    CreativeUrge,
    ActOnUrge,
    ExpressionBlockers,
    OutputSatisfaction,
    CurrentState,
)


# ============================================================================
# DIMENSION SCORES SCHEMA
# ============================================================================


class DimensionScores(TypedDict):
    """
    Container for aggregated scores across all 6 dimensions.
    
    Range: -10 to +10 per dimension
    - Negative: instability, challenge, low capacity
    - Positive: stability, strength, high capacity
    """
    RL: int  # Regulation Level
    ES: int  # Energy Stability
    AC: int  # Attention Control
    EI: int  # Emotional Intensity
    SI: int  # Self-Insight
    ED: int  # Expression Drive


# ============================================================================
# SCORING RULES (BY QUESTION)
# ============================================================================


# Q1: How does your body feel right now? → RL
Q1_SCORING = {
    BodyState.CALM: {"RL": 2},
    BodyState.SLIGHTLY_TENSE: {"RL": -2},
    BodyState.RESTLESS: {"RL": -3},
    BodyState.FLUCTUATING: {"RL": -1},
}

# Q2: How easy is it for you to slow down? → RL
Q2_SCORING = {
    EaseOfSlowDown.VERY_EASY: {"RL": 3},
    EaseOfSlowDown.SOMEWHAT_EASY: {"RL": 1},
    EaseOfSlowDown.DIFFICULT: {"RL": -2},
    EaseOfSlowDown.ALMOST_IMPOSSIBLE: {"RL": -3},
}

# Q3: How often do you feel overwhelmed? → RL
Q3_SCORING = {
    OverwhelmFrequency.RARELY: {"RL": 3},
    OverwhelmFrequency.SOMETIMES: {"RL": 1},
    OverwhelmFrequency.OFTEN: {"RL": -2},
    OverwhelmFrequency.ALMOST_CONSTANTLY: {"RL": -3},
}

# Q4: How does your body respond to stress? → RL
Q4_SCORING = {
    StressResponse.STAY_STEADY: {"RL": 3},
    StressResponse.TENSION_BUILDUP: {"RL": -1},
    StressResponse.RESTLESS_ANXIOUS: {"RL": -2},
    StressResponse.SHUTDOWN_FREEZE: {"RL": -2},
}

# Q5: How do you feel after a long day? → RL
Q5_SCORING = {
    AfterLongDay.RELAXED_SETTLED: {"RL": 3},
    AfterLongDay.TIRED_OKAY: {"RL": 1},
    AfterLongDay.DRAINED_WIRED: {"RL": -2},
    AfterLongDay.COMPLETELY_EXHAUSTED: {"RL": -3},
}

# Q6: How would you describe your energy pattern? → ES
Q6_SCORING = {
    EnergyPattern.STABLE: {"ES": 2},
    EnergyPattern.SOME_VARIATION: {"ES": -1},
    EnergyPattern.SHORT_BURSTS: {"ES": -2},
    EnergyPattern.MOSTLY_LOW: {"ES": -3},
}

# Q7: How do you feel when you wake up? → ES
Q7_SCORING = {
    WakeupFeeling.FRESH_READY: {"ES": 2},
    WakeupFeeling.OKAY_AFTER_TIME: {"ES": 1},
    WakeupFeeling.SLOW_HEAVY: {"ES": -2},
    WakeupFeeling.TIRED_AFTER_SLEEP: {"ES": -3},
}

# Q8: How consistent is your sleep? → ES
Q8_SCORING = {
    SleepConsistency.VERY_CONSISTENT: {"ES": 3},
    SleepConsistency.MOSTLY_CONSISTENT: {"ES": 1},
    SleepConsistency.IRREGULAR: {"ES": -2},
    SleepConsistency.VERY_UNPREDICTABLE: {"ES": -3},
}

# Q9: How often do you feel physically fatigued? → ES
Q9_SCORING = {
    PhysicalFatigue.RARELY: {"ES": 3},
    PhysicalFatigue.SOMETIMES: {"ES": 1},
    PhysicalFatigue.OFTEN: {"ES": -2},
    PhysicalFatigue.ALMOST_ALWAYS: {"ES": -3},
}

# Q10: When you have energy, it usually: → ES
Q10_SCORING = {
    EnergyDuration.SUSTAINS_LONG: {"ES": 2},
    EnergyDuration.COMES_GOES: {"ES": -1},
    EnergyDuration.SPIKES_CRASHES: {"ES": -2},
    EnergyDuration.DOESNT_LAST: {"ES": -3},
}

# Q11: How long can you stay focused? → AC
Q11_SCORING = {
    FocusDuration.LONG_STRETCHES: {"AC": 2},
    FocusDuration.MODERATE_TIME: {"AC": 1},
    FocusDuration.SHORT_BURSTS: {"AC": -1},
    FocusDuration.VERY_SCATTERED: {"AC": -3},
}

# Q12: When working on something important, you: → AC
Q12_SCORING = {
    WorkConsistency.STAY_CONSISTENT: {"AC": 2},
    WorkConsistency.DISTRACTED_OCCASIONALLY: {"AC": 1},
    WorkConsistency.JUMP_BETWEEN: {"AC": -2},
    WorkConsistency.STRUGGLE_START: {"AC": -3},
}

# Q13: How often do you finish what you start? → AC
Q13_SCORING = {
    FinishRate.ALMOST_ALWAYS: {"AC": 3},
    FinishRate.OFTEN: {"AC": 1},
    FinishRate.SOMETIMES: {"AC": -1},
    FinishRate.RARELY: {"AC": -3},
}

# Q14: Your mind usually feels: → AC
Q14_SCORING = {
    MindState.CLEAR_STEADY: {"AC": 2},
    MindState.SLIGHTLY_BUSY: {"AC": 1},
    MindState.VERY_ACTIVE: {"AC": -1},
    MindState.CHAOTIC: {"AC": -3},
}

# Q15: When something is boring, you: → AC
Q15_SCORING = {
    BoringTasks.STILL_COMPLETE: {"AC": 3},
    BoringTasks.DELAY_IT: {"AC": 0},
    BoringTasks.AVOID_IT: {"AC": -2},
    BoringTasks.DROP_COMPLETELY: {"AC": -3},
}

# Q16: How intense are your emotions usually? → EI
Q16_SCORING = {
    EmotionalIntensity.CALM_STEADY: {"EI": -1},
    EmotionalIntensity.MODERATE: {"EI": 1},
    EmotionalIntensity.INTENSE: {"EI": 2},
    EmotionalIntensity.VERY_INTENSE: {"EI": 3},
}

# Q17: How well do you understand your emotions? → SI
Q17_SCORING = {
    EmotionalUnderstanding.VERY_CLEARLY: {"SI": 3},
    EmotionalUnderstanding.SOMEWHAT: {"SI": 1},
    EmotionalUnderstanding.NOT_REALLY: {"SI": -1},
    EmotionalUnderstanding.CONFUSED_MOST: {"SI": -3},
}

# Q18: Which do you relate to more? → EI
Q18_SCORING = {
    ThinkingVsFeelings.MOSTLY_LOGICAL: {"EI": 0},
    ThinkingVsFeelings.BALANCED: {"EI": 1},
    ThinkingVsFeelings.EMOTIONAL: {"EI": 2},
    ThinkingVsFeelings.BOTH_INTENSE: {"EI": 3},
}

# Q19: When something affects you emotionally: → EI
Q19_SCORING = {
    EmotionalProcessing.PROCESS_MOVE_ON: {"EI": 1},
    EmotionalProcessing.STAYS_AWHILE: {"EI": 2},
    EmotionalProcessing.LINGERS_LONG: {"EI": 3},
    EmotionalProcessing.OVERWHELMS: {"EI": 3},
}

# Q20: How often do you reflect on yourself? → SI
Q20_SCORING = {
    ReflectionFrequency.REGULARLY: {"SI": 3},
    ReflectionFrequency.SOMETIMES: {"SI": 1},
    ReflectionFrequency.RARELY: {"SI": -1},
    ReflectionFrequency.ALMOST_NEVER: {"SI": -3},
}

# Q21: Do you feel an urge to create or express? → ED
Q21_SCORING = {
    CreativeUrge.STRONGLY_YES: {"ED": 3},
    CreativeUrge.SOMETIMES: {"ED": 1},
    CreativeUrge.RARELY: {"ED": 0},
    CreativeUrge.NOT_REALLY: {"ED": 0},
}

# Q22: Do you act on that urge? → ED
Q22_SCORING = {
    ActOnUrge.CONSISTENTLY: {"ED": 3},
    ActOnUrge.OCCASIONALLY: {"ED": 1},
    ActOnUrge.RARELY: {"ED": -1},
    ActOnUrge.ALMOST_NEVER: {"ED": -2},
}

# Q23: What usually stops you from expressing yourself? → ED
Q23_SCORING = {
    ExpressionBlockers.NOTHING: {"ED": 3},
    ExpressionBlockers.LACK_TIME: {"ED": 0},
    ExpressionBlockers.OVERTHINKING: {"ED": -2},
    ExpressionBlockers.LOW_ENERGY: {"ED": -1},
}

# Q24: How satisfied are you with your current output? → ED
Q24_SCORING = {
    OutputSatisfaction.VERY_SATISFIED: {"ED": 3},
    OutputSatisfaction.SOMEWHAT_SATISFIED: {"ED": 1},
    OutputSatisfaction.NOT_SATISFIED: {"ED": -1},
    OutputSatisfaction.VERY_FRUSTRATED: {"ED": -3},
}

# Q25: Which feels closest to you right now? → ED
Q25_SCORING = {
    CurrentState.EXPRESSING_BUILDING: {"ED": 3},
    CurrentState.WANT_EXPRESS_MORE: {"ED": 1},
    CurrentState.FEEL_BLOCKED: {"ED": -2},
    CurrentState.DONT_KNOW: {"ED": 0},
}


# ============================================================================
# MASTER SCORING RULES MAP
# ============================================================================

QUESTION_SCORING_RULES: Dict[str, Dict[Any, Dict[str, int]]] = {
    "Q1": Q1_SCORING,
    "Q2": Q2_SCORING,
    "Q3": Q3_SCORING,
    "Q4": Q4_SCORING,
    "Q5": Q5_SCORING,
    "Q6": Q6_SCORING,
    "Q7": Q7_SCORING,
    "Q8": Q8_SCORING,
    "Q9": Q9_SCORING,
    "Q10": Q10_SCORING,
    "Q11": Q11_SCORING,
    "Q12": Q12_SCORING,
    "Q13": Q13_SCORING,
    "Q14": Q14_SCORING,
    "Q15": Q15_SCORING,
    "Q16": Q16_SCORING,
    "Q17": Q17_SCORING,
    "Q18": Q18_SCORING,
    "Q19": Q19_SCORING,
    "Q20": Q20_SCORING,
    "Q21": Q21_SCORING,
    "Q22": Q22_SCORING,
    "Q23": Q23_SCORING,
    "Q24": Q24_SCORING,
    "Q25": Q25_SCORING,
}


# ============================================================================
# SCORE CALIBRATION
# ============================================================================

# Scaling factor applied to raw scores before normalization.
# Reduces score inflation and increases profile nuance.
# Raw scores often exceed ±10; scaling brings typical users to -6 to +6 range.
SCALE_FACTOR: float = 0.6


# ============================================================================
# CORE SCORING FUNCTIONS
# ============================================================================


def initialize_scores() -> DimensionScores:
    """
    Create a DimensionScores object with all dimensions initialized to 0.
    
    Returns:
        DimensionScores with all dimensions set to 0
    """
    return DimensionScores(RL=0, ES=0, AC=0, EI=0, SI=0, ED=0)


def calculate_scores(answers: UserAnswers) -> DimensionScores:
    """
    Calculate raw dimension scores from user answers.
    
    Applies scoring rules from QUESTION_SCORING_RULES to each answer.
    Values are accumulated per dimension without normalization.
    
    Args:
        answers: UserAnswers TypedDict containing all 25 answers
        
    Returns:
        DimensionScores with raw (not yet normalized) values
    """
    scores = initialize_scores()
    
    # Map from TypedDict keys to question IDs
    question_ids = [f"Q{i}" for i in range(1, 26)]
    answer_keys = list(answers.keys())
    
    for q_id, answer_key in zip(question_ids, answer_keys):
        answer_value = answers[answer_key]
        
        # Look up scoring rule for this question
        if q_id not in QUESTION_SCORING_RULES:
            continue  # Skip if no rule defined
        
        question_rules = QUESTION_SCORING_RULES[q_id]
        
        # Look up the specific answer value in the rules
        if answer_value not in question_rules:
            continue  # Skip if answer not in rules
        
        dimension_contributions = question_rules[answer_value]
        
        # Apply contributions to respective dimensions
        for dimension, value in dimension_contributions.items():
            if dimension in scores:
                scores[dimension] += value  # type: ignore
    
    return scores


def normalize_scores(scores: DimensionScores) -> DimensionScores:
    """
    Scale and normalize scores to the range of -10 to +10.
    
    Process:
    1. Apply SCALE_FACTOR to reduce score inflation
    2. Clamp each dimension value to stay within bounds
    
    This ensures typical users score in -6 to +6 range while allowing
    extreme cases to approach ±10. Increases profile differentiation.
    
    Args:
        scores: Raw DimensionScores from calculate_scores (possibly > ±10)
        
    Returns:
        DimensionScores with scaled and clamped values in [-10, +10]
    """
    def scale_and_clamp(value: int) -> int:
        """Apply scaling factor then clamp to range."""
        scaled = int(value * SCALE_FACTOR)
        return max(-10, min(10, scaled))
    
    return DimensionScores(
        RL=scale_and_clamp(scores["RL"]),
        ES=scale_and_clamp(scores["ES"]),
        AC=scale_and_clamp(scores["AC"]),
        EI=scale_and_clamp(scores["EI"]),
        SI=scale_and_clamp(scores["SI"]),
        ED=scale_and_clamp(scores["ED"]),
    )


def compute_dimension_scores(answers: UserAnswers) -> DimensionScores:
    """
    Complete scoring pipeline: calculate → scale → normalize → return.
    
    Process:
    1. Calculate raw scores by applying question rules
    2. Scale by SCALE_FACTOR to improve calibration
    3. Clamp to [-10, +10] range
    
    This is the main entry point for the scoring system.
    
    Args:
        answers: UserAnswers TypedDict containing all 25 answers
        
    Returns:
        Scaled and normalized DimensionScores ready for profile classification
        
    Example:
        >>> from inner_core.questions import UserAnswers, BodyState, ...
        >>> answers = UserAnswers(
        ...     Q1=BodyState.CALM,
        ...     Q2=EaseOfSlowDown.VERY_EASY,
        ...     ...
        ... )
        >>> scores = compute_dimension_scores(answers)
        >>> print(scores["RL"])  # Regulation Level score
    """
    raw_scores = calculate_scores(answers)
    normalized_scores = normalize_scores(raw_scores)
    return normalized_scores


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================


def get_dimension_names() -> list[str]:
    """
    Get list of all dimension codes.
    
    Returns:
        List of dimension codes: ["RL", "ES", "AC", "EI", "SI", "ED"]
    """
    return ["RL", "ES", "AC", "EI", "SI", "ED"]


def get_dimension_full_names() -> Dict[str, str]:
    """
    Get mapping from dimension code to full name.
    
    Returns:
        Dict mapping codes to full names
    """
    return {
        "RL": "Regulation Level",
        "ES": "Energy Stability",
        "AC": "Attention Control",
        "EI": "Emotional Intensity",
        "SI": "Self-Insight",
        "ED": "Expression Drive",
    }


def print_scores(scores: DimensionScores) -> None:
    """
    Pretty-print dimension scores to console.
    
    Args:
        scores: DimensionScores to display
    """
    names = get_dimension_full_names()
    print("\n📊 Dimension Scores:")
    print("=" * 50)
    for dim_code in get_dimension_names():
        value = scores[dim_code]  # type: ignore
        indicator = "+" if value >= 0 else ""
        print(f"  {dim_code} ({names[dim_code]:.<30}) {indicator}{value:3d}")
    print("=" * 50)


if __name__ == "__main__":
    # Quick test
    print("InnerMap Engine - Scoring Module")
    print(f"✓ {len(QUESTION_SCORING_RULES)} questions defined with scoring rules")
    print(f"✓ Dimensions: {get_dimension_names()}")
    print("✓ Module loaded successfully")
