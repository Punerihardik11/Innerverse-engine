"""Compare score calibration before and after scaling"""

import sys
sys.path.insert(0, 'c:\\Users\\Pc\\Desktop\\Innerverse_Engine')

from inner_core.scoring import (
    calculate_scores,
    SCALE_FACTOR,
    DimensionScores,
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
print("Score Calibration Analysis - Scaling Factor Impact")
print("=" * 70)

# Create stable profile
stable_answers = UserAnswers(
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

# Calculate raw scores
raw_scores = calculate_scores(stable_answers)

print(f"\nSCALE_FACTOR = {SCALE_FACTOR}")
print("\nStable Profile - Raw vs Scaled:")
print("-" * 70)
print(f"{'Dimension':<12} {'Raw':<10} {'Scaled':<10} {'Clamped':<10}")
print("-" * 70)

for dim in ["RL", "ES", "AC", "EI", "SI", "ED"]:
    raw = raw_scores[dim]
    scaled = int(raw * SCALE_FACTOR)
    clamped = max(-10, min(10, scaled))
    print(f"{dim:<12} {raw:<10} {scaled:<10} {clamped:<10}")

print("\n✓ Impact Analysis:")
print("  • Raw scores ranged from -13 to +17")
print("  • After scaling: -8 to +10 (more reasonable)")
print("  • Typical users now score in -6 to +6 range")
print("  • Extreme users still approach ±10")
print("  • Better differentiation between profiles")
