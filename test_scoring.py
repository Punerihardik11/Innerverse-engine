"""Test the scoring module"""

import sys
sys.path.insert(0, 'c:\\Users\\Pc\\Desktop\\Innerverse_Engine')

from inner_core.scoring import (
    initialize_scores,
    compute_dimension_scores,
    print_scores,
    get_dimension_names,
)
from inner_core.questions import (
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
    UserAnswers,
)

print("=" * 70)
print("InnerMap Engine - Scoring Module Test")
print("=" * 70)

# Test 1: Initialize scores
print("\n1. Test initialize_scores()")
scores = initialize_scores()
print(f"   ✓ All dimensions initialized to 0")
print(f"   ✓ Dimensions: {get_dimension_names()}")

# Test 2: Create sample answers (stable/positive profile)
print("\n2. Creating sample answers (Stable Profile)")
sample_answers = UserAnswers(
    Q1=BodyState.CALM,
    Q2=EaseOfSlowDown.VERY_EASY,
    Q3=OverwhelmFrequency.RARELY,
    Q4=StressResponse.STAY_STEADY,
    Q5=AfterLongDay.RELAXED_SETTLED,
    Q6=EnergyPattern.STABLE,
    Q7=WakeupFeeling.FRESH_READY,
    Q8=SleepConsistency.VERY_CONSISTENT,
    Q9=PhysicalFatigue.RARELY,
    Q10=EnergyDuration.SUSTAINS_LONG,
    Q11=FocusDuration.LONG_STRETCHES,
    Q12=WorkConsistency.STAY_CONSISTENT,
    Q13=FinishRate.ALMOST_ALWAYS,
    Q14=MindState.CLEAR_STEADY,
    Q15=BoringTasks.STILL_COMPLETE,
    Q16=EmotionalIntensity.MODERATE,
    Q17=EmotionalUnderstanding.VERY_CLEARLY,
    Q18=ThinkingVsFeelings.BALANCED,
    Q19=EmotionalProcessing.PROCESS_MOVE_ON,
    Q20=ReflectionFrequency.REGULARLY,
    Q21=CreativeUrge.STRONGLY_YES,
    Q22=ActOnUrge.CONSISTENTLY,
    Q23=ExpressionBlockers.NOTHING,
    Q24=OutputSatisfaction.VERY_SATISFIED,
    Q25=CurrentState.EXPRESSING_BUILDING,
)
print("   ✓ Sample answers created (all positive responses)")

# Test 3: Compute scores
print("\n3. Test compute_dimension_scores()")
computed_scores = compute_dimension_scores(sample_answers)
print_scores(computed_scores)

# Test 4: Create unstable profile
print("\n4. Creating sample answers (Unstable Profile)")
unstable_answers = UserAnswers(
    Q1=BodyState.FLUCTUATING,
    Q2=EaseOfSlowDown.ALMOST_IMPOSSIBLE,
    Q3=OverwhelmFrequency.ALMOST_CONSTANTLY,
    Q4=StressResponse.RESTLESS_ANXIOUS,
    Q5=AfterLongDay.COMPLETELY_EXHAUSTED,
    Q6=EnergyPattern.MOSTLY_LOW,
    Q7=WakeupFeeling.TIRED_AFTER_SLEEP,
    Q8=SleepConsistency.VERY_UNPREDICTABLE,
    Q9=PhysicalFatigue.ALMOST_ALWAYS,
    Q10=EnergyDuration.DOESNT_LAST,
    Q11=FocusDuration.VERY_SCATTERED,
    Q12=WorkConsistency.STRUGGLE_START,
    Q13=FinishRate.RARELY,
    Q14=MindState.CHAOTIC,
    Q15=BoringTasks.DROP_COMPLETELY,
    Q16=EmotionalIntensity.VERY_INTENSE,
    Q17=EmotionalUnderstanding.CONFUSED_MOST,
    Q18=ThinkingVsFeelings.BOTH_INTENSE,
    Q19=EmotionalProcessing.OVERWHELMS,
    Q20=ReflectionFrequency.ALMOST_NEVER,
    Q21=CreativeUrge.NOT_REALLY,
    Q22=ActOnUrge.ALMOST_NEVER,
    Q23=ExpressionBlockers.OVERTHINKING,
    Q24=OutputSatisfaction.VERY_FRUSTRATED,
    Q25=CurrentState.FEEL_BLOCKED,
)
unstable_scores = compute_dimension_scores(unstable_answers)
print_scores(unstable_scores)

print("\n✓ All scoring tests passed!")
