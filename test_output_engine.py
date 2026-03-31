"""
Test suite for the output engine
Demonstrates end-to-end system flow: Questions → Scores → Profile → Recommendation → Output
"""

from inner_core.scoring import compute_dimension_scores
from inner_core.profile import build_user_profile
from inner_core.rules_engine import generate_recommendation
from inner_core.output_engine import generate_inner_map
from inner_core.questions import (
    UserAnswers, BodyState, EaseOfSlowDown, OverwhelmFrequency, 
    StressResponse, AfterLongDay, EnergyPattern, WakeupFeeling, 
    SleepConsistency, PhysicalFatigue, EnergyDuration, FocusDuration, 
    WorkConsistency, FinishRate, MindState, BoringTasks, 
    EmotionalIntensity, EmotionalUnderstanding, ThinkingVsFeelings, 
    EmotionalProcessing, ReflectionFrequency, CreativeUrge, ActOnUrge, 
    ExpressionBlockers, OutputSatisfaction, CurrentState
)


def test_dysregulated_user_flow():
    """Test complete flow for a dysregulated user"""
    print("=" * 80)
    print("TEST 1: DYSREGULATED USER COMPLETE FLOW")
    print("=" * 80)
    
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
    
    # Complete flow
    scores = compute_dimension_scores(answers)
    profile = build_user_profile(scores)
    recommendation = generate_recommendation(scores, profile)
    output = generate_inner_map(scores, profile, recommendation)
    
    print(output)
    print()
    
    # Verify output structure
    assert "🌿 InnerMap Snapshot" in output
    assert "🔁 Recommended Rhythm" in output
    assert "🧠 Your Pattern" in output
    assert "🎯 Next Step" in output
    # No expression pathway for dysregulated (RL < 0)
    assert "🎨 Expression Pathway" not in output


def test_balanced_user_flow():
    """Test complete flow for a regulated user"""
    print("=" * 80)
    print("TEST 2: BALANCED USER COMPLETE FLOW")
    print("=" * 80)
    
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
    
    # Complete flow
    scores = compute_dimension_scores(answers)
    profile = build_user_profile(scores)
    recommendation = generate_recommendation(scores, profile)
    output = generate_inner_map(scores, profile, recommendation)
    
    print(output)
    print()
    
    # Verify structure and conditional sections
    assert "🌿 InnerMap Snapshot" in output
    assert "🔁 Recommended Rhythm" in output
    assert "🧠 Your Pattern" in output
    assert "🎯 Next Step" in output
    # Should have expression pathway for regulated users
    assert "🎨 Expression Pathway" in output


def test_moderate_user_flow():
    """Test complete flow for a moderately dysregulated user"""
    print("=" * 80)
    print("TEST 3: MODERATE USER COMPLETE FLOW")
    print("=" * 80)
    
    answers: UserAnswers = {
        'q1': BodyState.SLIGHTLY_TENSE,
        'q2': EaseOfSlowDown.DIFFICULT,
        'q3': OverwhelmFrequency.OFTEN,
        'q4': StressResponse.RESTLESS_ANXIOUS,
        'q5': AfterLongDay.DRAINED_WIRED,
        'q6': EnergyPattern.SOME_VARIATION,
        'q7': WakeupFeeling.SLOW_HEAVY,
        'q8': SleepConsistency.IRREGULAR,
        'q9': PhysicalFatigue.OFTEN,
        'q10': EnergyDuration.COMES_GOES,
        'q11': FocusDuration.SHORT_BURSTS,
        'q12': WorkConsistency.DISTRACTED_OCCASIONALLY,
        'q13': FinishRate.SOMETIMES,
        'q14': MindState.VERY_ACTIVE,
        'q15': BoringTasks.AVOID_IT,
        'q16': EmotionalIntensity.INTENSE,
        'q17': EmotionalUnderstanding.NOT_REALLY,
        'q18': ThinkingVsFeelings.BOTH_INTENSE,
        'q19': EmotionalProcessing.LINGERS_LONG,
        'q20': ReflectionFrequency.RARELY,
        'q21': CreativeUrge.SOMETIMES,
        'q22': ActOnUrge.OCCASIONALLY,
        'q23': ExpressionBlockers.OVERTHINKING,
        'q24': OutputSatisfaction.NOT_SATISFIED,
        'q25': CurrentState.WANT_EXPRESS_MORE,
    }
    
    # Complete flow
    scores = compute_dimension_scores(answers)
    profile = build_user_profile(scores)
    recommendation = generate_recommendation(scores, profile)
    output = generate_inner_map(scores, profile, recommendation)
    
    print(output)
    print()
    
    # Verify structure
    assert "🌿 InnerMap Snapshot" in output
    assert "🔁 Recommended Rhythm" in output
    assert "🧠 Your Pattern" in output
    assert "🎯 Next Step" in output
    # Moderate user (RL -6) should NOT have expression pathway
    if scores["RL"] < 0:
        assert "🎨 Expression Pathway" not in output


if __name__ == "__main__":
    test_dysregulated_user_flow()
    test_balanced_user_flow()
    test_moderate_user_flow()
    
    print("=" * 80)
    print("✅ ALL OUTPUT ENGINE TESTS PASSED")
    print("=" * 80)
    print("\nSystem flow verified:")
    print("  Questions → Scores → Profile → Recommendation → InnerMap Output")
