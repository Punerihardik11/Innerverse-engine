"""
Test suite for the decision rules engine
"""

from inner_core.scoring import compute_dimension_scores
from inner_core.profile import build_user_profile
from inner_core.rules_engine import generate_recommendation
from inner_core.questions import (
    UserAnswers, BodyState, EaseOfSlowDown, OverwhelmFrequency, 
    StressResponse, AfterLongDay, EnergyPattern, WakeupFeeling, 
    SleepConsistency, PhysicalFatigue, EnergyDuration, FocusDuration, 
    WorkConsistency, FinishRate, MindState, BoringTasks, 
    EmotionalIntensity, EmotionalUnderstanding, ThinkingVsFeelings, 
    EmotionalProcessing, ReflectionFrequency, CreativeUrge, ActOnUrge, 
    ExpressionBlockers, OutputSatisfaction, CurrentState
)


def test_dysregulated_user():
    """
    Test recommendations for a dysregulated user (RL < 0).
    Should trigger Regulation First priority with only regulation sessions.
    """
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
    recommendation = generate_recommendation(scores, profile)

    print("=" * 70)
    print("TEST 1: DYSREGULATED USER (RL < 0)")
    print("=" * 70)
    print(f"\nScores: {scores}")
    print(f"\nProfile:")
    print(f"  Regulation: {profile['regulation']}")
    print(f"  Energy: {profile['energy']}")
    print(f"  Attention: {profile['attention']}")
    print(f"  Identity: {profile['identity']}")
    print(f"  Expression: {profile['expression']}")
    print(f"\n✓ Recommendation (Regulation-First Active):")
    print(f"  Priority: {recommendation['priority']}")
    print(f"  Rhythm: {recommendation['rhythm']}")
    print(f"  Sessions:")
    for session in recommendation['sessions']:
        print(f"    - {session}")
    print(f"  Next Step: {recommendation['next_step']}")
    
    # Verify regulation-first is active
    assert recommendation['priority'] == "Regulation First", \
        f"Expected 'Regulation First', got '{recommendation['priority']}'"
    
    # Verify only regulation sessions are recommended
    expected_sessions = {"Slow Yoga", "Breathwork", "Somatic Work", "Grounding Breathwork"}
    actual_sessions = set(recommendation['sessions'])
    assert actual_sessions.issubset(expected_sessions), \
        f"Unexpected sessions: {actual_sessions - expected_sessions}"
    
    # Verify no expression/identity sessions
    expression_identity = {"Creative Expression Sessions", "Artistic Exploration", 
                           "Voice & Movement Work", "Emotional Processing Circle",
                           "Journaling & Reflection", "Self-Understanding Workshops"}
    assert not actual_sessions.intersection(expression_identity), \
        "Expression/Identity sessions should not be recommended for dysregulated users"
    
    # Verify next_step is actionable
    assert recommendation['next_step'], "next_step should not be empty"
    assert "Start with" in recommendation['next_step'] or \
           "Begin with" in recommendation['next_step'], \
        f"next_step should be actionable instruction, got: {recommendation['next_step']}"
    
    print("\n✅ Regulation-First principle verified: Only regulation sessions recommended")
    print()


def test_moderate_dysregulation_user():
    """
    Test recommendations for a moderately dysregulated user (-5 <= RL <= 0).
    Should recommend 2-3 sessions per week, still regulation-focused.
    """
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
        'q21': CreativeUrge.RARELY,
        'q22': ActOnUrge.RARELY,
        'q23': ExpressionBlockers.OVERTHINKING,
        'q24': OutputSatisfaction.NOT_SATISFIED,
        'q25': CurrentState.WANT_EXPRESS_MORE,
    }

    scores = compute_dimension_scores(answers)
    profile = build_user_profile(scores)
    recommendation = generate_recommendation(scores, profile)

    print("=" * 70)
    print("TEST 2: MODERATE DYSREGULATION USER (-5 <= RL <= 0)")
    print("=" * 70)
    print(f"\nScores: {scores}")
    print(f"\nProfile:")
    print(f"  Regulation: {profile['regulation']}")
    print(f"  Energy: {profile['energy']}")
    print(f"  Attention: {profile['attention']}")
    print(f"  Identity: {profile['identity']}")
    print(f"  Expression: {profile['expression']}")
    print(f"\n✓ Recommendation:")
    print(f"  Priority: {recommendation['priority']}")
    print(f"  Rhythm: {recommendation['rhythm']}")
    print(f"  Sessions:")
    for session in recommendation['sessions']:
        print(f"    - {session}")
    print(f"  Next Step: {recommendation['next_step']}")
    
    # Verify regulation-first is active
    assert recommendation['priority'] == "Regulation First", \
        f"Expected 'Regulation First', got '{recommendation['priority']}'"
    
    # Verify rhythm is appropriate
    assert "2–3 sessions per week" in recommendation['rhythm'] or \
           "2 sessions per week" in recommendation['rhythm'], \
        f"Unexpected rhythm for moderate dysregulation: {recommendation['rhythm']}"
    
    # Verify next_step uses regulation-focused language
    assert recommendation['next_step'], "next_step should not be empty"
    assert "Start with" in recommendation['next_step'] or \
           "Begin with" in recommendation['next_step'], \
        f"next_step should be actionable, got: {recommendation['next_step']}"
    
    print("\n✅ Moderate dysregulation verified: Focused regulation with moderate frequency")
    print()


def test_regulated_user():
    """
    Test recommendations for a regulated user (RL > 0).
    Should enable balanced growth with expression and identity sessions.
    """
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
    recommendation = generate_recommendation(scores, profile)

    print("=" * 70)
    print("TEST 3: REGULATED USER (RL > 0)")
    print("=" * 70)
    print(f"\nScores: {scores}")
    print(f"\nProfile:")
    print(f"  Regulation: {profile['regulation']}")
    print(f"  Energy: {profile['energy']}")
    print(f"  Attention: {profile['attention']}")
    print(f"  Identity: {profile['identity']}")
    print(f"  Expression: {profile['expression']}")
    print(f"\n✓ Recommendation (Balanced Growth):")
    print(f"  Priority: {recommendation['priority']}")
    print(f"  Rhythm: {recommendation['rhythm']}")
    print(f"  Sessions:")
    for session in recommendation['sessions']:
        print(f"    - {session}")
    print(f"  Next Step: {recommendation['next_step']}")
    
    # Verify balanced growth is active
    assert recommendation['priority'] == "Balanced Growth", \
        f"Expected 'Balanced Growth', got '{recommendation['priority']}'"
    
    # Verify flexible rhythm
    assert "Flexible" in recommendation['rhythm'], \
        f"Expected flexible rhythm for regulated user, got: {recommendation['rhythm']}"
    
    # Verify expression sessions are included (user has ED > 0)
    sessions_str = ' '.join(recommendation['sessions'])
    has_expression = any(s in sessions_str for s in 
                        ["Creative Expression", "Artistic Exploration", 
                         "Voice & Movement"])
    assert has_expression, \
        "Regulated users with strong ED should have expression sessions"
    
    # Verify next_step uses growth-focused language
    assert recommendation['next_step'], "next_step should not be empty"
    assert "Start with" in recommendation['next_step'] or \
           "Begin with" in recommendation['next_step'] or \
           "Explore" in recommendation['next_step'], \
        f"next_step should be actionable, got: {recommendation['next_step']}"
    # For regulated users, should use growth-oriented language
    assert any(word in recommendation['next_step'].lower() 
               for word in ["explore", "deepen", "pursue", "channel", "express"]), \
        "Growth language should be used for regulated users"
    
    print("\n✅ Balanced growth verified: Flexible rhythm with expression sessions available")
    print()


if __name__ == "__main__":
    test_dysregulated_user()
    test_moderate_dysregulation_user()
    test_regulated_user()
    print("=" * 70)
    print("✅ ALL DECISION ENGINE TESTS PASSED")
    print("=" * 70)
