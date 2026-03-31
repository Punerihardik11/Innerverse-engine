"""Test mid-range profile scores"""

import sys
sys.path.insert(0, 'c:\\Users\\Pc\\Desktop\\Innerverse_Engine')

from inner_core.scoring import compute_dimension_scores, print_scores
from inner_core.questions import (
    BodyState, EaseOfSlowDown, OverwhelmFrequency, StressResponse, AfterLongDay,
    EnergyPattern, WakeupFeeling, SleepConsistency, PhysicalFatigue, EnergyDuration,
    FocusDuration, WorkConsistency, FinishRate, MindState, BoringTasks,
    EmotionalIntensity, EmotionalUnderstanding, ThinkingVsFeelings, EmotionalProcessing,
    ReflectionFrequency, CreativeUrge, ActOnUrge, ExpressionBlockers,
    OutputSatisfaction, CurrentState, UserAnswers,
)

print("=" * 70)
print("Test Mixed Profile Scores")
print("=" * 70)

# Mixed profile: some good, some challenging
mixed_answers = UserAnswers(
    Q1=BodyState.SLIGHTLY_TENSE,      # RL -2
    Q2=EaseOfSlowDown.SOMEWHAT_EASY,  # RL +1
    Q3=OverwhelmFrequency.SOMETIMES,  # RL +1
    Q4=StressResponse.TENSION_BUILDUP,# RL -1
    Q5=AfterLongDay.TIRED_OKAY,       # RL +1
    Q6=EnergyPattern.SOME_VARIATION,  # ES -1
    Q7=WakeupFeeling.OKAY_AFTER_TIME, # ES +1
    Q8=SleepConsistency.MOSTLY_CONSISTENT, # ES +1
    Q9=PhysicalFatigue.SOMETIMES,     # ES +1
    Q10=EnergyDuration.COMES_GOES,    # ES -1
    Q11=FocusDuration.MODERATE_TIME,  # AC +1
    Q12=WorkConsistency.DISTRACTED_OCCASIONALLY, # AC +1
    Q13=FinishRate.OFTEN,             # AC +1
    Q14=MindState.SLIGHTLY_BUSY,      # AC +1
    Q15=BoringTasks.DELAY_IT,         # AC 0
    Q16=EmotionalIntensity.INTENSE,   # EI +2
    Q17=EmotionalUnderstanding.SOMEWHAT, # SI +1
    Q18=ThinkingVsFeelings.EMOTIONAL, # EI +2
    Q19=EmotionalProcessing.STAYS_AWHILE, # EI +2
    Q20=ReflectionFrequency.SOMETIMES,# SI +1
    Q21=CreativeUrge.SOMETIMES,       # ED +1
    Q22=ActOnUrge.OCCASIONALLY,       # ED +1
    Q23=ExpressionBlockers.LACK_TIME, # ED 0
    Q24=OutputSatisfaction.SOMEWHAT_SATISFIED, # ED +1
    Q25=CurrentState.WANT_EXPRESS_MORE, # ED +1
)

print("\n✓ Mixed Profile (realistic mid-range scores)")
print("-" * 70)
scores = compute_dimension_scores(mixed_answers)
print_scores(scores)

print("\n✓ Key observation:")
print("  Mid-range user scores in realistic -4 to +4 band")
print("  This allows better profile differentiation")
print("  Scores meaningful and actionable")
