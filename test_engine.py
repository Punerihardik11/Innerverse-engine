"""
Test suite for the InnerMap Engine integration layer

Demonstrates all three ways to use the engine:
1. run_engine() - standard usage
2. run_engine_verbose() - get output + debug data
3. run_engine_safe() - error handling
"""

from inner_core.engine import (
    run_engine,
    run_engine_verbose,
    run_engine_safe,
    InnerMapEngineError,
    EngineDebugOutput
)
from inner_core.questions import (
    UserAnswers, BodyState, EaseOfSlowDown, OverwhelmFrequency, 
    StressResponse, AfterLongDay, EnergyPattern, WakeupFeeling, 
    SleepConsistency, PhysicalFatigue, EnergyDuration, FocusDuration, 
    WorkConsistency, FinishRate, MindState, BoringTasks, 
    EmotionalIntensity, EmotionalUnderstanding, ThinkingVsFeelings, 
    EmotionalProcessing, ReflectionFrequency, CreativeUrge, ActOnUrge, 
    ExpressionBlockers, OutputSatisfaction, CurrentState
)


def create_balanced_answers() -> UserAnswers:
    """Create balanced user answers for testing"""
    return {
        'Q1': BodyState.CALM,
        'Q2': EaseOfSlowDown.VERY_EASY,
        'Q3': OverwhelmFrequency.RARELY,
        'Q4': StressResponse.STAY_STEADY,
        'Q5': AfterLongDay.RELAXED_SETTLED,
        'Q6': EnergyPattern.STABLE,
        'Q7': WakeupFeeling.FRESH_READY,
        'Q8': SleepConsistency.VERY_CONSISTENT,
        'Q9': PhysicalFatigue.RARELY,
        'Q10': EnergyDuration.SUSTAINS_LONG,
        'Q11': FocusDuration.LONG_STRETCHES,
        'Q12': WorkConsistency.STAY_CONSISTENT,
        'Q13': FinishRate.ALMOST_ALWAYS,
        'Q14': MindState.CLEAR_STEADY,
        'Q15': BoringTasks.STILL_COMPLETE,
        'Q16': EmotionalIntensity.MODERATE,
        'Q17': EmotionalUnderstanding.VERY_CLEARLY,
        'Q18': ThinkingVsFeelings.BALANCED,
        'Q19': EmotionalProcessing.PROCESS_MOVE_ON,
        'Q20': ReflectionFrequency.REGULARLY,
        'Q21': CreativeUrge.STRONGLY_YES,
        'Q22': ActOnUrge.CONSISTENTLY,
        'Q23': ExpressionBlockers.NOTHING,
        'Q24': OutputSatisfaction.VERY_SATISFIED,
        'Q25': CurrentState.EXPRESSING_BUILDING,
    }


def create_dysregulated_answers() -> UserAnswers:
    """Create dysregulated user answers for testing"""
    return {
        'Q1': BodyState.RESTLESS,
        'Q2': EaseOfSlowDown.ALMOST_IMPOSSIBLE,
        'Q3': OverwhelmFrequency.ALMOST_CONSTANTLY,
        'Q4': StressResponse.SHUTDOWN_FREEZE,
        'Q5': AfterLongDay.COMPLETELY_EXHAUSTED,
        'Q6': EnergyPattern.MOSTLY_LOW,
        'Q7': WakeupFeeling.TIRED_AFTER_SLEEP,
        'Q8': SleepConsistency.VERY_UNPREDICTABLE,
        'Q9': PhysicalFatigue.ALMOST_ALWAYS,
        'Q10': EnergyDuration.DOESNT_LAST,
        'Q11': FocusDuration.VERY_SCATTERED,
        'Q12': WorkConsistency.STRUGGLE_START,
        'Q13': FinishRate.RARELY,
        'Q14': MindState.CHAOTIC,
        'Q15': BoringTasks.DROP_COMPLETELY,
        'Q16': EmotionalIntensity.VERY_INTENSE,
        'Q17': EmotionalUnderstanding.CONFUSED_MOST,
        'Q18': ThinkingVsFeelings.BOTH_INTENSE,
        'Q19': EmotionalProcessing.OVERWHELMS,
        'Q20': ReflectionFrequency.ALMOST_NEVER,
        'Q21': CreativeUrge.NOT_REALLY,
        'Q22': ActOnUrge.ALMOST_NEVER,
        'Q23': ExpressionBlockers.LOW_ENERGY,
        'Q24': OutputSatisfaction.VERY_FRUSTRATED,
        'Q25': CurrentState.FEEL_BLOCKED,
    }


def test_standard_usage():
    """Test run_engine() - standard usage"""
    print("=" * 80)
    print("TEST 1: Standard Usage - run_engine()")
    print("=" * 80)
    
    answers = create_balanced_answers()
    
    # Run engine and get output
    output = run_engine(answers)
    
    # Verify it's a string
    assert isinstance(output, str), "Output should be string"
    assert len(output) > 0, "Output should not be empty"
    
    # Verify structure
    assert "🌿" in output, "Should contain snapshot emoji"
    assert "🎯" in output, "Should contain next step emoji"
    
    print("✓ Output generated successfully")
    print("\nSample output (first 500 chars):")
    print("-" * 80)
    print(output[:500] + "...")
    print()


def test_debug_mode():
    """Test run_engine() with debug=True"""
    print("=" * 80)
    print("TEST 2: Debug Mode - run_engine(debug=True)")
    print("=" * 80)
    
    answers = create_balanced_answers()
    
    # Run engine in debug mode
    debug_output = run_engine(answers, debug=True)
    
    # Verify it's a dict with expected keys
    assert isinstance(debug_output, dict), "Debug output should be dict"
    assert 'scores' in debug_output, "Should have scores"
    assert 'profile' in debug_output, "Should have profile"
    assert 'recommendation' in debug_output, "Should have recommendation"
    assert 'output' in debug_output, "Should have output"
    
    # Verify each component
    scores = debug_output['scores']
    assert isinstance(scores, dict), "Scores should be dict"
    assert all(k in scores for k in ['RL', 'ES', 'AC', 'EI', 'SI', 'ED']), "Should have all dimensions"
    
    profile = debug_output['profile']
    assert 'regulation' in profile, "Profile should have regulation"
    assert 'energy' in profile, "Profile should have energy"
    
    rec = debug_output['recommendation']
    assert 'rhythm' in rec, "Recommendation should have rhythm"
    assert 'sessions' in rec, "Recommendation should have sessions"
    
    output = debug_output['output']
    assert isinstance(output, str), "Output should be string"
    
    print(f"✓ Debug output verified")
    print(f"\nScores: {scores}")
    print(f"Profile Regulation: {profile['regulation']}")
    print(f"Recommendation Priority: {rec['priority']}")
    print(f"Output length: {len(output)} characters")
    print()


def test_verbose_mode():
    """Test run_engine_verbose() - get both output and debug data"""
    print("=" * 80)
    print("TEST 3: Verbose Mode - run_engine_verbose()")
    print("=" * 80)
    
    answers = create_dysregulated_answers()
    
    # Run engine in verbose mode
    output, debug = run_engine_verbose(answers)
    
    # Verify both returned
    assert isinstance(output, str), "Output should be string"
    assert isinstance(debug, dict), "Debug dict should be dict"
    
    # Verify we can use both
    assert "🌿" in output, "Output should be formatted"
    assert 'scores' in debug, "Debug should have scores"
    assert debug['scores']['RL'] < 0, "Dysregulated user should have negative RL"
    
    print("✓ Verbose mode verified")
    print(f"\nScores: {debug['scores']}")
    print(f"Output preview: {output[:300]}...")
    print()


def test_safe_mode():
    """Test run_engine_safe() - error handling"""
    print("=" * 80)
    print("TEST 4: Safe Mode - run_engine_safe()")
    print("=" * 80)
    
    answers = create_balanced_answers()
    
    # Run with safe error handling
    output = run_engine_safe(answers)
    
    assert output is not None, "Should return output"
    assert isinstance(output, str), "Output should be string"
    
    print("✓ Safe mode succeeded")
    print()


def test_safe_mode_with_invalid_input():
    """Test run_engine_safe() with invalid input"""
    print("=" * 80)
    print("TEST 5: Safe Mode with Invalid Input")
    print("=" * 80)
    
    # Invalid answers (missing questions)
    invalid_answers = {'Q1': BodyState.CALM}
    
    # Should return None instead of crashing
    output = run_engine_safe(invalid_answers)
    
    assert output is None, "Should return None on error"
    
    print("✓ Safe mode handled error gracefully (returned None)")
    print()


def test_with_llm_flag():
    """Test that use_llm flag doesn't break anything"""
    print("=" * 80)
    print("TEST 6: LLM Refinement Flag")
    print("=" * 80)
    
    answers = create_balanced_answers()
    
    # Run with use_llm=True (will gracefully fall back without API key)
    output = run_engine(answers, use_llm=True)
    
    # Should still produce valid output
    assert isinstance(output, str), "Output should be string"
    assert len(output) > 0, "Output should not be empty"
    assert "🌿" in output, "Should have snapshot section"
    
    print("✓ LLM flag handled gracefully")
    print("  (No API key configured, fallback to raw output)")
    print()


def test_error_handling():
    """Test that proper errors are raised and caught"""
    print("=" * 80)
    print("TEST 7: Error Handling")
    print("=" * 80)
    
    # Test with invalid answers
    invalid_answers = {}
    
    try:
        run_engine(invalid_answers)
        assert False, "Should have raised InnerMapEngineError"
    except InnerMapEngineError as e:
        assert "Invalid answers" in str(e), "Error message should be helpful"
        print("✓ InnerMapEngineError raised correctly")
        print(f"  Error message: {str(e)[:100]}...")
    
    print()


if __name__ == "__main__":
    test_standard_usage()
    test_debug_mode()
    test_verbose_mode()
    test_safe_mode()
    test_safe_mode_with_invalid_input()
    test_with_llm_flag()
    test_error_handling()
    
    print("=" * 80)
    print("✅ ALL ENGINE INTEGRATION TESTS PASSED")
    print("=" * 80)
    print("\nSystem Integration Verified:")
    print("  ✓ Standard pipeline execution")
    print("  ✓ Debug mode with intermediate data")
    print("  ✓ Verbose mode returning both output and debug")
    print("  ✓ Safe error handling without crashing")
    print("  ✓ LLM refinement flag support")
    print("  ✓ Proper error messages and exceptions")
    print("\nThe InnerMap Engine is production-ready!")
