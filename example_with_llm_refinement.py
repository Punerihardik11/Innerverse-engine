"""
Example: Using the LLM refinement feature

This demonstrates how to optionally refine InnerMap output with an LLM
for improved naturalness while preserving structure and meaning.
"""

from inner_core.scoring import compute_dimension_scores
from inner_core.profile import build_user_profile
from inner_core.rules_engine import generate_recommendation
from inner_core.output_engine import generate_inner_map, refine_with_llm
from inner_core.questions import UserAnswers, BodyState, EaseOfSlowDown, OverwhelmFrequency, StressResponse, AfterLongDay, EnergyPattern, WakeupFeeling, SleepConsistency, PhysicalFatigue, EnergyDuration, FocusDuration, WorkConsistency, FinishRate, MindState, BoringTasks, EmotionalIntensity, EmotionalUnderstanding, ThinkingVsFeelings, EmotionalProcessing, ReflectionFrequency, CreativeUrge, ActOnUrge, ExpressionBlockers, OutputSatisfaction, CurrentState


def generate_balanced_output_with_optional_refinement():
    """
    Complete example showing:
    1. Input: User answers
    2. Processing: Questions → Scores → Profile → Recommendation
    3. Generation: Structured InnerMap output
    4. Polish: Optional LLM refinement for natural language
    """
    
    # Step 1: User answers the 25-question assessment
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
    
    # Step 2: Process through the system
    print("=" * 80)
    print("INNERMAP GENERATION WITH OPTIONAL LLM REFINEMENT")
    print("=" * 80)
    print("\nProcessing user assessment...")
    
    scores = compute_dimension_scores(answers)
    print(f"✓ Scores computed: {scores}")
    
    profile = build_user_profile(scores)
    print(f"✓ Profile classified: {profile['regulation']}, {profile['energy']}, {profile['attention']}")
    
    recommendation = generate_recommendation(scores, profile)
    print(f"✓ Recommendation generated: {recommendation['priority']}")
    
    # Step 3: Generate structured output
    raw_output = generate_inner_map(scores, profile, recommendation)
    
    print("\n" + "=" * 80)
    print("RAW STRUCTURE OUTPUT (Generated)")
    print("=" * 80)
    print(raw_output)
    
    # Step 4 (OPTIONAL): Refine with LLM
    print("\n" + "=" * 80)
    print("REFINED OUTPUT (With LLM Polish)")
    print("=" * 80)
    print("\nAttempting LLM refinement...")
    
    # This gracefully falls back to raw_output if:
    # - openai package not installed
    # - OPENAI_API_KEY not configured
    # - API call fails/times out
    refined_output = refine_with_llm(raw_output)
    
    system_message = "Using LLM API" if refined_output != raw_output else "Using raw output (no API key)"
    print(f"✓ {system_message}")
    
    print("\n" + "-" * 80)
    print(refined_output)
    
    # Step 5: Display usage
    print("\n" + "=" * 80)
    print("USAGE GUIDE")
    print("=" * 80)
    print("""
To enable LLM refinement:

1. Install openai package:
   pip install openai

2. Set API key environment variable:
   export OPENAI_API_KEY="sk-..."
   
   Or in Python:
   import os
   os.environ["OPENAI_API_KEY"] = "sk-..."

3. When LLM is available:
   - Output automatically improves language flow
   - Structure is preserved (no changes to sections/bullets)
   - Meaning remains identical
   - Tone becomes more natural and warm

4. Without LLM:
   - System returns high-quality structured output
   - No API key required
   - Fully functional baseline experience
   
Usage in code:
   output = generate_inner_map(scores, profile, recommendation)
   # Optional refinement:
   refined = refine_with_llm(output)  # returns output unchanged if no API key
""")


if __name__ == "__main__":
    generate_balanced_output_with_optional_refinement()
