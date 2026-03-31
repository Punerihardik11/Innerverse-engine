"""
InnerMap Engine - Usage Guide

This script demonstrates the three primary ways to use the InnerMap Engine.

For detailed examples, see the three functions below:
1. basic_usage() - Simple, clean way to get formatted output
2. debug_usage() - Get both output and intermediate data
3. error_handling() - Graceful error handling without crashes
"""

from inner_core.engine import (
    run_engine,
    run_engine_verbose,
    run_engine_safe,
    InnerMapEngineError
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


def basic_usage_example():
    """
    USAGE PATTERN 1: Basic Usage
    
    Use this when you just want the formatted InnerMap output for a user.
    run_engine() returns a beautifully formatted string ready to display.
    """
    print("\n" + "=" * 80)
    print("USAGE PATTERN 1: Basic Usage - run_engine(answers)")
    print("=" * 80)
    
    # Get user answers (could come from form, API, etc.)
    user_answers: UserAnswers = {
        'Q1': BodyState.SLIGHTLY_TENSE,
        'Q2': EaseOfSlowDown.SOMEWHAT_EASY,
        'Q3': OverwhelmFrequency.SOMETIMES,
        'Q4': StressResponse.TENSION_BUILDUP,
        'Q5': AfterLongDay.TIRED_OKAY,
        'Q6': EnergyPattern.SOME_VARIATION,
        'Q7': WakeupFeeling.OKAY_AFTER_TIME,
        'Q8': SleepConsistency.MOSTLY_CONSISTENT,
        'Q9': PhysicalFatigue.SOMETIMES,
        'Q10': EnergyDuration.COMES_GOES,
        'Q11': FocusDuration.MODERATE_TIME,
        'Q12': WorkConsistency.DISTRACTED_OCCASIONALLY,
        'Q13': FinishRate.OFTEN,
        'Q14': MindState.SLIGHTLY_BUSY,
        'Q15': BoringTasks.DELAY_IT,
        'Q16': EmotionalIntensity.MODERATE,
        'Q17': EmotionalUnderstanding.SOMEWHAT,
        'Q18': ThinkingVsFeelings.BALANCED,
        'Q19': EmotionalProcessing.STAYS_AWHILE,
        'Q20': ReflectionFrequency.SOMETIMES,
        'Q21': CreativeUrge.SOMETIMES,
        'Q22': ActOnUrge.OCCASIONALLY,
        'Q23': ExpressionBlockers.OVERTHINKING,
        'Q24': OutputSatisfaction.SOMEWHAT_SATISFIED,
        'Q25': CurrentState.WANT_EXPRESS_MORE,
    }
    
    # Run engine
    output = run_engine(user_answers)
    
    # Display the result
    print("\n✅ InnerMap Generated Successfully!\n")
    print(output)
    
    print("\n💡 TIP: This output can be displayed in:")
    print("   • Web app UI")
    print("   • Mobile app")
    print("   • Email report")
    print("   • Desktop app")
    print("   • Any platform that supports text/markdown")


def debug_usage_example():
    """
    USAGE PATTERN 2: Debug Usage
    
    Use this when you want to:
    1. See the calculated dimension scores
    2. Inspect the user profile classification
    3. Examine the recommendation logic
    4. Plus the final output
    
    run_engine_verbose() returns both the output AND a dict with all data.
    """
    print("\n" + "=" * 80)
    print("USAGE PATTERN 2: Debug Usage - run_engine_verbose(answers)")
    print("=" * 80)
    
    user_answers: UserAnswers = {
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
    
    # Run in verbose mode to get both output and intermediate data
    output, debug_data = run_engine_verbose(user_answers)
    
    # Inspect the debug data
    print("\n✅ Analysis Complete - Inspecting Intermediate Data\n")
    
    print("📊 DIMENSION SCORES (range: -10 to +10):")
    scores = debug_data['scores']
    for dim in ['RL', 'ES', 'AC', 'EI', 'SI', 'ED']:
        score = scores[dim]
        status = "🔴 Low" if score < -3 else "🟡 Moderate" if score < 3 else "🟢 Strong"
        print(f"   {dim}: {score:+3d}  {status}")
    
    print("\n👤 USER PROFILE:")
    profile = debug_data['profile']
    print(f"   Regulation: {profile['regulation']}")
    print(f"   Energy:     {profile['energy']}")
    print(f"   Attention:  {profile['attention']}")
    print(f"   Identity:   {profile['identity']}")
    print(f"   Expression: {profile['expression']}")
    
    print("\n🎯 RECOMMENDATION:")
    rec = debug_data['recommendation']
    print(f"   Priority: {rec['priority']}")
    print(f"   Rhythm:   {rec['rhythm']}")
    print(f"   Sessions: {', '.join(rec['sessions'][:3])}{'...' if len(rec['sessions']) > 3 else ''}")
    
    print("\n📝 FINAL OUTPUT:")
    print(output)
    
    print("\n💡 TIP: Use verbose mode for:")
    print("   • Debugging user profiles")
    print("   • Analytics and logging")
    print("   • Advanced integrations")
    print("   • A/B testing recommendations")


def error_handling_example():
    """
    USAGE PATTERN 3: Safe Error Handling
    
    Use this when you want to be extra safe and catch any errors gracefully.
    run_engine_safe() catches exceptions and prints user-friendly messages
    instead of crashing your app.
    """
    print("\n" + "=" * 80)
    print("USAGE PATTERN 3: Error Handling - run_engine_safe(answers)")
    print("=" * 80)
    
    # Simulate incomplete user answers
    incomplete_answers = {
        'Q1': BodyState.CALM,
        'Q2': EaseOfSlowDown.SOMEWHAT_EASY,
        # ... missing the remaining 23 questions!
    }
    
    print("\nAttempting to process incomplete answers...")
    print("(Missing Q3-Q25)\n")
    
    # run_engine_safe() will catch the error and print a message
    output = run_engine_safe(incomplete_answers)
    
    if output is not None:
        print("✅ Successfully generated output")
        print(output)
    else:
        print("\n✅ Error was handled gracefully (returned None)")
        print("   Your app doesn't crash - you can handle the error however you want")
    
    print("\n💡 TIP: Use safe mode when:")
    print("   • Integrating with user-facing forms")
    print("   • Building APIs or web services")
    print("   • You want automatic error logging")
    print("   • You prefer graceful degradation over exceptions")


def advanced_usage_example():
    """
    USAGE PATTERN 4: Using Optional Features
    
    The engine supports optional features like LLM refinement.
    Set use_llm=True to enhance output with AI language refinement.
    """
    print("\n" + "=" * 80)
    print("USAGE PATTERN 4: Optional Features - use_llm=True")
    print("=" * 80)
    
    user_answers: UserAnswers = {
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
    
    print("\nOption 1: Core engine (no LLM)")
    output_core = run_engine(user_answers)
    print(f"✓ Output length: {len(output_core)} characters")
    
    print("\nOption 2: With optional LLM refinement")
    print("(Pass use_llm=True to use OpenAI GPT-4-turbo)")
    print("(Gracefully falls back if API key not configured)")
    output_llm = run_engine(user_answers, use_llm=True)
    print(f"✓ Output length: {len(output_llm)} characters")
    
    print("\n💡 TIP: To enable LLM refinement:")
    print("   1. Install OpenAI: pip install openai")
    print("   2. Set environment variable: export OPENAI_API_KEY=sk-...")
    print("   3. Call: run_engine(answers, use_llm=True)")
    print("   4. If no API key, gracefully returns non-LLM output")


def integration_example():
    """
    USAGE PATTERN 5: Integration Example
    
    Shows how to integrate the engine into a larger application.
    """
    print("\n" + "=" * 80)
    print("USAGE PATTERN 5: Application Integration")
    print("=" * 80)
    
    print("""
Example 1: Flask API Endpoint
─────────────────────────────

from flask import Flask, request, jsonify
from inner_core.engine import run_engine_safe

app = Flask(__name__)

@app.route('/api/innermap', methods=['POST'])
def create_innermap():
    user_answers = request.json.get('answers')
    output = run_engine_safe(user_answers)
    
    if output:
        return {'success': True, 'output': output}
    else:
        return {'success': False, 'error': 'Invalid answers'}, 400


Example 2: Streamlit UI
─────────────────────────

import streamlit as st
from inner_core.engine import run_engine, run_engine_verbose

st.title("InnerMap Assessment")

# Get 25 question answers from user (form, selectboxes, etc.)
answers = get_user_answers_from_form()

if st.button("Generate InnerMap"):
    with st.spinner("Analyzing your patterns..."):
        if show_debug := st.checkbox("Show debug info"):
            output, debug = run_engine_verbose(answers)
            st.markdown(output)
            with st.expander("Debug Information"):
                st.json(debug)
        else:
            output = run_engine(answers)
            st.markdown(output)


Example 3: Background Job
──────────────────────────

from celery import shared_task
from inner_core.engine import run_engine

@shared_task
def generate_innermap_for_user(user_id, answers):
    output = run_engine(answers)
    user.innermap_report = output
    user.save()
    send_email(user.email, output)
    """)


if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("INNERMAP ENGINE - USAGE GUIDE")
    print("=" * 80)
    
    # Run all examples
    basic_usage_example()
    debug_usage_example()
    error_handling_example()
    advanced_usage_example()
    integration_example()
    
    print("\n" + "=" * 80)
    print("✅ USAGE GUIDE COMPLETE")
    print("=" * 80)
    print("\nQuick Reference:")
    print("  • run_engine(answers) → str")
    print("    Returns formatted InnerMap output string")
    print()
    print("  • run_engine_verbose(answers) → tuple[str, dict]")
    print("    Returns (output, debug_data) with scores/profile/recommendation")
    print()
    print("  • run_engine_safe(answers) → str | None")
    print("    Returns output or None, catches and prints errors")
    print()
    print("  • run_engine(answers, use_llm=True) → str")
    print("    Optional LLM refinement (graceful fallback if no API key)")
    print()
    print("  • run_engine(answers, debug=True) → EngineDebugOutput")
    print("    Returns dict with all intermediate data for inspection")
    print()
    print("For full documentation, see:")
    print("  • docs/BRAIN_SPEC.md - System specification")
    print("  • inner_core/engine.py - Main orchestrator")
    print("  • test_engine.py - Test suite with examples")
