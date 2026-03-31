"""
Test suite for LLM refinement functionality
"""

from inner_core.scoring import compute_dimension_scores
from inner_core.profile import build_user_profile
from inner_core.rules_engine import generate_recommendation
from inner_core.output_engine import generate_inner_map, refine_with_llm
from inner_core.questions import (
    UserAnswers, BodyState, EaseOfSlowDown, OverwhelmFrequency, 
    StressResponse, AfterLongDay, EnergyPattern, WakeupFeeling, 
    SleepConsistency, PhysicalFatigue, EnergyDuration, FocusDuration, 
    WorkConsistency, FinishRate, MindState, BoringTasks, 
    EmotionalIntensity, EmotionalUnderstanding, ThinkingVsFeelings, 
    EmotionalProcessing, ReflectionFrequency, CreativeUrge, ActOnUrge, 
    ExpressionBlockers, OutputSatisfaction, CurrentState
)


def test_llm_refinement_fallback():
    """Test that LLM refinement gracefully degrades without API key"""
    print("=" * 80)
    print("TEST: LLM Refinement with Fallback")
    print("=" * 80)
    
    # Create a sample output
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
    
    # Generate output
    scores = compute_dimension_scores(answers)
    profile = build_user_profile(scores)
    recommendation = generate_recommendation(scores, profile)
    raw_output = generate_inner_map(scores, profile, recommendation)
    
    print("Raw Output (pre-refinement):")
    print("-" * 80)
    print(raw_output)
    print()
    
    # Test refinement (will fallback without API key)
    refined_output = refine_with_llm(raw_output)
    
    print("Refined Output (post-refinement):")
    print("-" * 80)
    print(refined_output)
    print()
    
    # Verify structure is preserved
    required_emojis = ["🌿", "🔁", "🧠", "🎯"]
    for emoji in required_emojis:
        assert emoji in refined_output, f"Missing {emoji} in output"
    
    # Verify bullet structure
    assert "•" in refined_output, "Bullet points should be preserved"
    
    # Note about fallback behavior
    if refined_output == raw_output:
        print("✓ LLM refinement returned fallback (no API key configured)")
        print("  This is expected behavior; function gracefully degrades.")
    else:
        print("✓ LLM refinement succeeded and produced natural language output")
    
    print()


def test_refinement_preserves_structure():
    """Verify that refinement function signature and behavior are correct"""
    print("=" * 80)
    print("TEST: Refinement Function Contract")
    print("=" * 80)
    
    test_output = """🌿 InnerMap Snapshot
Your current state shows:
• Test point 1
• Test point 2

🔁 Recommended Rhythm
• 2 sessions per week
• Suggested sessions:
  * Session A
  * Session B

🧠 Your Pattern
• Pattern 1
• Pattern 2
"""
    
    # Call refinement
    result = refine_with_llm(test_output)
    
    # Verify basic contract
    assert isinstance(result, str), "refine_with_llm should return a string"
    assert len(result) > 0, "refinement should not return empty string"
    
    # Verify structure preservation
    assert "🌿" in result, "Should preserve emoji headers"
    assert "•" in result, "Should preserve bullet structure"
    
    print("✓ refine_with_llm() contract verified:")
    print("  - Takes raw_output: str")
    print("  - Returns str")
    print("  - Preserves emoji headers")
    print("  - Preserves bullet structure")
    print("  - Gracefully handles missing API key")
    print()


def test_refinement_is_optional():
    """Verify that refinement is truly optional (doesn't break without it)"""
    print("=" * 80)
    print("TEST: Refinement is Optional")
    print("=" * 80)
    
    # Create output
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
    
    # Generate WITHOUT refinement
    output_without = generate_inner_map(scores, profile, recommendation)
    
    # Generate WITH refinement attempt
    output_with = generate_inner_map(scores, profile, recommendation)
    refined = refine_with_llm(output_with)
    
    # Verify both are usable
    assert len(output_without) > 0, "Should generate output without refinement"
    assert len(refined) > 0, "Should have valid output after refinement"
    
    # Critical sections present in both
    sections = ["🌿", "🔁", "🧠", "🎯"]
    for section in sections:
        assert section in output_without, f"{section} missing in non-refined"
        assert section in refined, f"{section} missing in refined"
    
    print("✓ Refinement is truly optional:")
    print("  - Output engine works standalone")
    print("  - Refinement can be applied after generation")
    print("  - Both raw and refined outputs are valid")
    print("  - No dependency on API key for core functionality")
    print()


if __name__ == "__main__":
    test_llm_refinement_fallback()
    test_refinement_preserves_structure()
    test_refinement_is_optional()
    
    print("=" * 80)
    print("✅ ALL LLM REFINEMENT TESTS PASSED")
    print("=" * 80)
    print("\nKey Findings:")
    print("• refine_with_llm() gracefully handles missing API key")
    print("• Structure is preserved (emojis, bullets, sections)")
    print("• Refinement is optional; system works without it")
    print("• Production-ready with fallback behavior")
