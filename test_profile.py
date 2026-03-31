"""
Quick test of the profile classification system
"""

from inner_core.scoring import compute_dimension_scores
from inner_core.profile import build_user_profile
from inner_core.questions import (
    UserAnswers, BodyState, EaseOfSlowDown, OverwhelmFrequency, 
    StressResponse, AfterLongDay, EnergyPattern, WakeupFeeling, 
    SleepConsistency, PhysicalFatigue, EnergyDuration, FocusDuration, 
    WorkConsistency, FinishRate, MindState, BoringTasks, 
    EmotionalIntensity, EmotionalUnderstanding, ThinkingVsFeelings, 
    EmotionalProcessing, ReflectionFrequency, CreativeUrge, ActOnUrge, 
    ExpressionBlockers, OutputSatisfaction, CurrentState
)


def test_balanced_profile():
    """Test profile with balanced positive answers"""
    answers: UserAnswers = {
        'q1': BodyState.CALM,
        'q2': EaseOfSlowDown.VERY_EASY,
        'q3': OverwhelmFrequency.RARELY,
        'q4': StressResponse.STAY_STEADY,
        'q5': AfterLongDay.RELAXED_SETTLED,
        'q6': EnergyPattern.STABLE,
        'q7': WakeupFeeling.FRESH_READY,
        'q8': SleepConsistency.VERY_CONSISTENT,
        'q9': PhysicalFatigue.RARELY,
        'q10': EnergyDuration.SUSTAINS_LONG,
        'q11': FocusDuration.LONG_STRETCHES,
        'q12': WorkConsistency.STAY_CONSISTENT,
        'q13': FinishRate.ALMOST_ALWAYS,
        'q14': MindState.CLEAR_STEADY,
        'q15': BoringTasks.STILL_COMPLETE,
        'q16': EmotionalIntensity.MODERATE,
        'q17': EmotionalUnderstanding.VERY_CLEARLY,
        'q18': ThinkingVsFeelings.BALANCED,
        'q19': EmotionalProcessing.PROCESS_MOVE_ON,
        'q20': ReflectionFrequency.REGULARLY,
        'q21': CreativeUrge.STRONGLY_YES,
        'q22': ActOnUrge.CONSISTENTLY,
        'q23': ExpressionBlockers.NOTHING,
        'q24': OutputSatisfaction.VERY_SATISFIED,
        'q25': CurrentState.EXPRESSING_BUILDING,
    }

    scores = compute_dimension_scores(answers)
    profile = build_user_profile(scores)

    print("=" * 60)
    print("BALANCED PROFILE TEST")
    print("=" * 60)
    print(f"Raw Scores: {scores}")
    print()
    print("Profile Classifications:")
    print(f"  Regulation: {profile['regulation']}")
    print(f"    → {profile['regulation_desc']}")
    print()
    print(f"  Energy: {profile['energy']}")
    print(f"    → {profile['energy_desc']}")
    print()
    print(f"  Attention: {profile['attention']}")
    print(f"    → {profile['attention_desc']}")
    print()
    print(f"  Identity: {profile['identity']}")
    print(f"    → {profile['identity_desc']}")
    print()
    print(f"  Expression: {profile['expression']}")
    print(f"    → {profile['expression_desc']}")
    print()


def test_dysregulated_profile():
    """Test profile with dysregulated/stressed answers"""
    answers: UserAnswers = {
        'q1': BodyState.RESTLESS,
        'q2': EaseOfSlowDown.ALMOST_IMPOSSIBLE,
        'q3': OverwhelmFrequency.ALMOST_CONSTANTLY,
        'q4': StressResponse.SHUTDOWN_FREEZE,
        'q5': AfterLongDay.COMPLETELY_EXHAUSTED,
        'q6': EnergyPattern.MOSTLY_LOW,
        'q7': WakeupFeeling.TIRED_AFTER_SLEEP,
        'q8': SleepConsistency.VERY_UNPREDICTABLE,
        'q9': PhysicalFatigue.ALMOST_ALWAYS,
        'q10': EnergyDuration.DOESNT_LAST,
        'q11': FocusDuration.VERY_SCATTERED,
        'q12': WorkConsistency.STRUGGLE_START,
        'q13': FinishRate.RARELY,
        'q14': MindState.CHAOTIC,
        'q15': BoringTasks.DROP_COMPLETELY,
        'q16': EmotionalIntensity.VERY_INTENSE,
        'q17': EmotionalUnderstanding.CONFUSED_MOST,
        'q18': ThinkingVsFeelings.BOTH_INTENSE,
        'q19': EmotionalProcessing.OVERWHELMS,
        'q20': ReflectionFrequency.ALMOST_NEVER,
        'q21': CreativeUrge.NOT_REALLY,
        'q22': ActOnUrge.ALMOST_NEVER,
        'q23': ExpressionBlockers.LOW_ENERGY,
        'q24': OutputSatisfaction.VERY_FRUSTRATED,
        'q25': CurrentState.FEEL_BLOCKED,
    }

    scores = compute_dimension_scores(answers)
    profile = build_user_profile(scores)

    print("=" * 60)
    print("DYSREGULATED PROFILE TEST")
    print("=" * 60)
    print(f"Raw Scores: {scores}")
    print()
    print("Profile Classifications:")
    print(f"  Regulation: {profile['regulation']}")
    print(f"    → {profile['regulation_desc']}")
    print()
    print(f"  Energy: {profile['energy']}")
    print(f"    → {profile['energy_desc']}")
    print()
    print(f"  Attention: {profile['attention']}")
    print(f"    → {profile['attention_desc']}")
    print()
    print(f"  Identity: {profile['identity']}")
    print(f"    → {profile['identity_desc']}")
    print()
    print(f"  Expression: {profile['expression']}")
    print(f"    → {profile['expression_desc']}")
    print()


if __name__ == "__main__":
    test_balanced_profile()
    test_dysregulated_profile()
    print("✅ All profile tests completed successfully!")
