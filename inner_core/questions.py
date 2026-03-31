"""
InnerMap Engine - Input Layer (Questions & Schema)

Defines the 25-question assessment system with strict typing and validation.
Serves as the foundation for the scoring → profiles → rules → output flow.

Structure:
  - Enum classes for each question type (strict typing)
  - QUESTIONS list containing all 25 questions
  - UserAnswers TypedDict for schema validation
  - Validation function for answer checking
  - UI helper function for frontend integration
  - Dimension mapping and metadata for scoring engine
"""

from enum import Enum
from typing import TypedDict, Dict, List, Any


# ============================================================================
# SECTION 1: NERVOUS SYSTEM (Q1-Q5)
# ============================================================================


class BodyState(Enum):
    """Q1: How does your body feel right now?"""
    CALM = "Calm and relaxed"
    SLIGHTLY_TENSE = "Slightly tense"
    RESTLESS = "Restless or wired"
    FLUCTUATING = "Fluctuating"


class EaseOfSlowDown(Enum):
    """Q2: How easy is it for you to slow down when you want to?"""
    VERY_EASY = "Very easy"
    SOMEWHAT_EASY = "Somewhat easy"
    DIFFICULT = "Difficult"
    ALMOST_IMPOSSIBLE = "Almost impossible"


class OverwhelmFrequency(Enum):
    """Q3: How often do you feel overwhelmed during the day?"""
    RARELY = "Rarely"
    SOMETIMES = "Sometimes"
    OFTEN = "Often"
    ALMOST_CONSTANTLY = "Almost constantly"


class StressResponse(Enum):
    """Q4: How does your body respond to stress?"""
    STAY_STEADY = "I stay mostly steady"
    TENSION_BUILDUP = "I feel tension build up"
    RESTLESS_ANXIOUS = "I get restless or anxious"
    SHUTDOWN_FREEZE = "I shut down or freeze"


class AfterLongDay(Enum):
    """Q5: How do you usually feel after a long day?"""
    RELAXED_SETTLED = "Relaxed and settled"
    TIRED_OKAY = "Tired but okay"
    DRAINED_WIRED = "Drained and wired"
    COMPLETELY_EXHAUSTED = "Completely exhausted"


# ============================================================================
# SECTION 2: ENERGY & RHYTHM (Q6-Q10)
# ============================================================================


class EnergyPattern(Enum):
    """Q6: How would you describe your energy pattern?"""
    STABLE = "Stable throughout the day"
    SOME_VARIATION = "Some ups and downs"
    SHORT_BURSTS = "Short bursts of energy"
    MOSTLY_LOW = "Mostly low energy"


class WakeupFeeling(Enum):
    """Q7: How do you feel when you wake up?"""
    FRESH_READY = "Fresh and ready"
    OKAY_AFTER_TIME = "Okay after some time"
    SLOW_HEAVY = "Slow and heavy"
    TIRED_AFTER_SLEEP = "Tired even after sleep"


class SleepConsistency(Enum):
    """Q8: How consistent is your sleep?"""
    VERY_CONSISTENT = "Very consistent"
    MOSTLY_CONSISTENT = "Mostly consistent"
    IRREGULAR = "Irregular"
    VERY_UNPREDICTABLE = "Very unpredictable"


class PhysicalFatigue(Enum):
    """Q9: How often do you feel physically fatigued?"""
    RARELY = "Rarely"
    SOMETIMES = "Sometimes"
    OFTEN = "Often"
    ALMOST_ALWAYS = "Almost always"


class EnergyDuration(Enum):
    """Q10: When you have energy, it usually:"""
    SUSTAINS_LONG = "Sustains for long"
    COMES_GOES = "Comes and goes"
    SPIKES_CRASHES = "Spikes and crashes"
    DOESNT_LAST = "Doesn't last at all"


# ============================================================================
# SECTION 3: FOCUS & ATTENTION (Q11-Q15)
# ============================================================================


class FocusDuration(Enum):
    """Q11: How long can you stay focused on one thing?"""
    LONG_STRETCHES = "Long stretches"
    MODERATE_TIME = "Moderate time"
    SHORT_BURSTS = "Short bursts"
    VERY_SCATTERED = "Very scattered"


class WorkConsistency(Enum):
    """Q12: When working on something important, you:"""
    STAY_CONSISTENT = "Stay consistent"
    DISTRACTED_OCCASIONALLY = "Get distracted occasionally"
    JUMP_BETWEEN = "Jump between things"
    STRUGGLE_START = "Struggle to start or continue"


class FinishRate(Enum):
    """Q13: How often do you finish what you start?"""
    ALMOST_ALWAYS = "Almost always"
    OFTEN = "Often"
    SOMETIMES = "Sometimes"
    RARELY = "Rarely"


class MindState(Enum):
    """Q14: Your mind usually feels:"""
    CLEAR_STEADY = "Clear and steady"
    SLIGHTLY_BUSY = "Slightly busy"
    VERY_ACTIVE = "Very active"
    CHAOTIC = "Chaotic"


class BoringTasks(Enum):
    """Q15: When something is boring, you:"""
    STILL_COMPLETE = "Still complete it"
    DELAY_IT = "Delay it"
    AVOID_IT = "Avoid it"
    DROP_COMPLETELY = "Drop it completely"


# ============================================================================
# SECTION 4: EMOTIONAL & IDENTITY (Q16-Q20)
# ============================================================================


class EmotionalIntensity(Enum):
    """Q16: How intense are your emotions usually?"""
    CALM_STEADY = "Calm and steady"
    MODERATE = "Moderate"
    INTENSE = "Intense"
    VERY_INTENSE = "Very intense"


class EmotionalUnderstanding(Enum):
    """Q17: How well do you understand your emotions?"""
    VERY_CLEARLY = "Very clearly"
    SOMEWHAT = "Somewhat"
    NOT_REALLY = "Not really"
    CONFUSED_MOST = "I feel confused most of the time"


class ThinkingVsFeelings(Enum):
    """Q18: Which do you relate to more?"""
    MOSTLY_LOGICAL = "Mostly logical"
    BALANCED = "Balanced"
    EMOTIONAL = "Emotional"
    BOTH_INTENSE = "Both intense thinking and emotions"


class EmotionalProcessing(Enum):
    """Q19: When something affects you emotionally:"""
    PROCESS_MOVE_ON = "I process it and move on"
    STAYS_AWHILE = "It stays for a while"
    LINGERS_LONG = "It lingers for long"
    OVERWHELMS = "It overwhelms me"


class ReflectionFrequency(Enum):
    """Q20: How often do you reflect on yourself?"""
    REGULARLY = "Regularly"
    SOMETIMES = "Sometimes"
    RARELY = "Rarely"
    ALMOST_NEVER = "Almost never"


# ============================================================================
# SECTION 5: EXPRESSION & DRIVE (Q21-Q25)
# ============================================================================


class CreativeUrge(Enum):
    """Q21: Do you feel an urge to create or express something?"""
    STRONGLY_YES = "Strongly yes"
    SOMETIMES = "Sometimes"
    RARELY = "Rarely"
    NOT_REALLY = "Not really"


class ActOnUrge(Enum):
    """Q22: Do you act on that urge?"""
    CONSISTENTLY = "Consistently"
    OCCASIONALLY = "Occasionally"
    RARELY = "Rarely"
    ALMOST_NEVER = "Almost never"


class ExpressionBlockers(Enum):
    """Q23: What usually stops you from expressing yourself?"""
    NOTHING = "Nothing, I express freely"
    LACK_TIME = "Lack of time or structure"
    OVERTHINKING = "Overthinking or doubt"
    LOW_ENERGY = "Low energy or motivation"


class OutputSatisfaction(Enum):
    """Q24: How satisfied are you with your current output?"""
    VERY_SATISFIED = "Very satisfied"
    SOMEWHAT_SATISFIED = "Somewhat satisfied"
    NOT_SATISFIED = "Not satisfied"
    VERY_FRUSTRATED = "Very frustrated"


class CurrentState(Enum):
    """Q25: Which feels closest to you right now?"""
    EXPRESSING_BUILDING = "I'm expressing and building"
    WANT_EXPRESS_MORE = "I want to express more"
    FEEL_BLOCKED = "I feel blocked"
    DONT_KNOW = "I don't know what I want to express"


# ============================================================================
# QUESTIONS DEFINITION
# ============================================================================


QUESTIONS: List[Dict[str, Any]] = [
    # --- Section 1: Nervous System (Q1-Q5) ---
    {
        "id": "Q1",
        "section": "Nervous System",
        "question": "How does your body feel right now?",
        "options": BodyState,
    },
    {
        "id": "Q2",
        "section": "Nervous System",
        "question": "How easy is it for you to slow down when you want to?",
        "options": EaseOfSlowDown,
    },
    {
        "id": "Q3",
        "section": "Nervous System",
        "question": "How often do you feel overwhelmed during the day?",
        "options": OverwhelmFrequency,
    },
    {
        "id": "Q4",
        "section": "Nervous System",
        "question": "How does your body respond to stress?",
        "options": StressResponse,
    },
    {
        "id": "Q5",
        "section": "Nervous System",
        "question": "How do you usually feel after a long day?",
        "options": AfterLongDay,
    },
    # --- Section 2: Energy & Rhythm (Q6-Q10) ---
    {
        "id": "Q6",
        "section": "Energy & Rhythm",
        "question": "How would you describe your energy pattern?",
        "options": EnergyPattern,
    },
    {
        "id": "Q7",
        "section": "Energy & Rhythm",
        "question": "How do you feel when you wake up?",
        "options": WakeupFeeling,
    },
    {
        "id": "Q8",
        "section": "Energy & Rhythm",
        "question": "How consistent is your sleep?",
        "options": SleepConsistency,
    },
    {
        "id": "Q9",
        "section": "Energy & Rhythm",
        "question": "How often do you feel physically fatigued?",
        "options": PhysicalFatigue,
    },
    {
        "id": "Q10",
        "section": "Energy & Rhythm",
        "question": "When you have energy, it usually:",
        "options": EnergyDuration,
    },
    # --- Section 3: Focus & Attention (Q11-Q15) ---
    {
        "id": "Q11",
        "section": "Focus & Attention",
        "question": "How long can you stay focused on one thing?",
        "options": FocusDuration,
    },
    {
        "id": "Q12",
        "section": "Focus & Attention",
        "question": "When working on something important, you:",
        "options": WorkConsistency,
    },
    {
        "id": "Q13",
        "section": "Focus & Attention",
        "question": "How often do you finish what you start?",
        "options": FinishRate,
    },
    {
        "id": "Q14",
        "section": "Focus & Attention",
        "question": "Your mind usually feels:",
        "options": MindState,
    },
    {
        "id": "Q15",
        "section": "Focus & Attention",
        "question": "When something is boring, you:",
        "options": BoringTasks,
    },
    # --- Section 4: Emotional & Identity (Q16-Q20) ---
    {
        "id": "Q16",
        "section": "Emotional & Identity",
        "question": "How intense are your emotions usually?",
        "options": EmotionalIntensity,
    },
    {
        "id": "Q17",
        "section": "Emotional & Identity",
        "question": "How well do you understand your emotions?",
        "options": EmotionalUnderstanding,
    },
    {
        "id": "Q18",
        "section": "Emotional & Identity",
        "question": "Which do you relate to more?",
        "options": ThinkingVsFeelings,
    },
    {
        "id": "Q19",
        "section": "Emotional & Identity",
        "question": "When something affects you emotionally:",
        "options": EmotionalProcessing,
    },
    {
        "id": "Q20",
        "section": "Emotional & Identity",
        "question": "How often do you reflect on yourself?",
        "options": ReflectionFrequency,
    },
    # --- Section 5: Expression & Drive (Q21-Q25) ---
    {
        "id": "Q21",
        "section": "Expression & Drive",
        "question": "Do you feel an urge to create or express something?",
        "options": CreativeUrge,
    },
    {
        "id": "Q22",
        "section": "Expression & Drive",
        "question": "Do you act on that urge?",
        "options": ActOnUrge,
    },
    {
        "id": "Q23",
        "section": "Expression & Drive",
        "question": "What usually stops you from expressing yourself?",
        "options": ExpressionBlockers,
    },
    {
        "id": "Q24",
        "section": "Expression & Drive",
        "question": "How satisfied are you with your current output?",
        "options": OutputSatisfaction,
    },
    {
        "id": "Q25",
        "section": "Expression & Drive",
        "question": "Which feels closest to you right now?",
        "options": CurrentState,
    },
]


# ============================================================================
# USER ANSWERS SCHEMA
# ============================================================================


class UserAnswers(TypedDict):
    """
    Strict TypedDict schema for all 25 user answers.
    
    Maps each question ID to its corresponding Enum type.
    Used for type checking and validation of user responses.
    """
    Q1: BodyState
    Q2: EaseOfSlowDown
    Q3: OverwhelmFrequency
    Q4: StressResponse
    Q5: AfterLongDay
    Q6: EnergyPattern
    Q7: WakeupFeeling
    Q8: SleepConsistency
    Q9: PhysicalFatigue
    Q10: EnergyDuration
    Q11: FocusDuration
    Q12: WorkConsistency
    Q13: FinishRate
    Q14: MindState
    Q15: BoringTasks
    Q16: EmotionalIntensity
    Q17: EmotionalUnderstanding
    Q18: ThinkingVsFeelings
    Q19: EmotionalProcessing
    Q20: ReflectionFrequency
    Q21: CreativeUrge
    Q22: ActOnUrge
    Q23: ExpressionBlockers
    Q24: OutputSatisfaction
    Q25: CurrentState


# ============================================================================
# VALIDATION
# ============================================================================


# Mapping of question IDs to their expected Enum types
ANSWER_TYPES: Dict[str, type] = {
    "Q1": BodyState,
    "Q2": EaseOfSlowDown,
    "Q3": OverwhelmFrequency,
    "Q4": StressResponse,
    "Q5": AfterLongDay,
    "Q6": EnergyPattern,
    "Q7": WakeupFeeling,
    "Q8": SleepConsistency,
    "Q9": PhysicalFatigue,
    "Q10": EnergyDuration,
    "Q11": FocusDuration,
    "Q12": WorkConsistency,
    "Q13": FinishRate,
    "Q14": MindState,
    "Q15": BoringTasks,
    "Q16": EmotionalIntensity,
    "Q17": EmotionalUnderstanding,
    "Q18": ThinkingVsFeelings,
    "Q19": EmotionalProcessing,
    "Q20": ReflectionFrequency,
    "Q21": CreativeUrge,
    "Q22": ActOnUrge,
    "Q23": ExpressionBlockers,
    "Q24": OutputSatisfaction,
    "Q25": CurrentState,
}


def validate_answers(answers: Dict[str, Any]) -> None:
    """
    Validate user answers against the schema.
    
    Ensures:
    - All 25 questions are answered (Q1-Q25)
    - All values are correct Enum types
    - Raises clear, descriptive errors on failure
    
    Args:
        answers: Dictionary of question ID → answer value
        
    Raises:
        ValueError: If validation fails with descriptive error message
        KeyError: If required question ID is missing
        TypeError: If answer value is not the correct Enum type
    """
    # Check all required questions are present
    missing = set(ANSWER_TYPES.keys()) - set(answers.keys())
    if missing:
        raise ValueError(
            f"Missing required answers: {', '.join(sorted(missing))}"
        )
    
    # Check no extra questions
    extra = set(answers.keys()) - set(ANSWER_TYPES.keys())
    if extra:
        raise ValueError(
            f"Unexpected questions: {', '.join(sorted(extra))}"
        )
    
    # Validate each answer type
    for question_id, expected_type in ANSWER_TYPES.items():
        answer_value = answers[question_id]
        
        if not isinstance(answer_value, expected_type):
            raise TypeError(
                f"{question_id}: Expected {expected_type.__name__}, "
                f"got {type(answer_value).__name__}"
            )


# ============================================================================
# UI HELPER FUNCTION
# ============================================================================


def get_all_questions() -> Dict[str, List[Dict[str, Any]]]:
    """
    Group all questions by section for UI rendering.
    
    Returns structured question data organized by section.
    Each question includes its ID, text, and readable options.
    
    Returns:
        Dict mapping section names to lists of question objects.
        Each question object contains:
        - id: Question identifier (Q1-Q25)
        - question: Question text
        - options: List of readable option strings
        
    Example:
        >>> questions = get_all_questions()
        >>> print(questions["Nervous System"][0])
        {
            'id': 'Q1',
            'question': 'How does your body feel right now?',
            'options': ['Calm and relaxed', 'Slightly tense', ...]
        }
    """
    grouped: Dict[str, List[Dict[str, Any]]] = {}
    
    for question in QUESTIONS:
        section = question["section"]
        option_enum = question["options"]
        
        # Initialize section if not present
        if section not in grouped:
            grouped[section] = []
        
        # Extract readable option strings from Enum
        options_list = [option.value for option in option_enum]
        
        # Build question object for UI
        ui_question = {
            "id": question["id"],
            "question": question["question"],
            "options": options_list,
        }
        
        grouped[section].append(ui_question)
    
    return grouped


# ============================================================================
# HELPER: Get question by ID
# ============================================================================


def get_question_by_id(question_id: str) -> Dict[str, Any]:
    """
    Retrieve a single question definition by ID.
    
    Args:
        question_id: Question identifier (e.g., 'Q1')
        
    Returns:
        Question definition dict with id, section, question, options
        
    Raises:
        ValueError: If question_id not found
    """
    for question in QUESTIONS:
        if question["id"] == question_id:
            return question
    
    raise ValueError(f"Question '{question_id}' not found")


def get_enum_for_question(question_id: str) -> type:
    """
    Get the Enum class for a specific question.
    
    Useful for UI rendering and validation.
    
    Args:
        question_id: Question identifier (e.g., 'Q1')
        
    Returns:
        Enum class for that question
        
    Raises:
        ValueError: If question_id not found
    """
    if question_id not in ANSWER_TYPES:
        raise ValueError(f"Question '{question_id}' not found")
    
    return ANSWER_TYPES[question_id]


# ============================================================================
# DIMENSION MAPPING & METADATA (FOR SCORING ENGINE)
# ============================================================================


# Maps each question to one or more dimensions for scoring
QUESTION_DIMENSION_MAP: Dict[str, List[str]] = {
    # Nervous System (RL = Regulation Level)
    "Q1": ["RL"],
    "Q2": ["RL"],
    "Q3": ["RL"],
    "Q4": ["RL"],
    "Q5": ["RL"],
    # Energy & Rhythm (ES = Energy Stability)
    "Q6": ["ES"],
    "Q7": ["ES"],
    "Q8": ["ES"],
    "Q9": ["ES"],
    "Q10": ["ES"],
    # Focus & Attention (AC = Attention Control)
    "Q11": ["AC"],
    "Q12": ["AC"],
    "Q13": ["AC"],
    "Q14": ["AC"],
    "Q15": ["AC"],
    # Emotional & Identity (EI = Emotional Intensity, SI = Self-Insight)
    "Q16": ["EI"],
    "Q17": ["SI"],
    "Q18": ["EI"],
    "Q19": ["EI"],
    "Q20": ["SI"],
    # Expression & Drive (ED = Expression Drive)
    "Q21": ["ED"],
    "Q22": ["ED"],
    "Q23": ["ED"],
    "Q24": ["ED"],
    "Q25": ["ED"],
}


# All available dimensions in the scoring system
DIMENSIONS: List[str] = ["RL", "ES", "AC", "EI", "SI", "ED"]


# Lightweight metadata for each question (extensible for future use)
QUESTION_METADATA: Dict[str, Dict[str, Any]] = {
    "Q1": {"dimension": "RL", "section": "Nervous System"},
    "Q2": {"dimension": "RL", "section": "Nervous System"},
    "Q3": {"dimension": "RL", "section": "Nervous System"},
    "Q4": {"dimension": "RL", "section": "Nervous System"},
    "Q5": {"dimension": "RL", "section": "Nervous System"},
    "Q6": {"dimension": "ES", "section": "Energy & Rhythm"},
    "Q7": {"dimension": "ES", "section": "Energy & Rhythm"},
    "Q8": {"dimension": "ES", "section": "Energy & Rhythm"},
    "Q9": {"dimension": "ES", "section": "Energy & Rhythm"},
    "Q10": {"dimension": "ES", "section": "Energy & Rhythm"},
    "Q11": {"dimension": "AC", "section": "Focus & Attention"},
    "Q12": {"dimension": "AC", "section": "Focus & Attention"},
    "Q13": {"dimension": "AC", "section": "Focus & Attention"},
    "Q14": {"dimension": "AC", "section": "Focus & Attention"},
    "Q15": {"dimension": "AC", "section": "Focus & Attention"},
    "Q16": {"dimension": "EI", "section": "Emotional & Identity"},
    "Q17": {"dimension": "SI", "section": "Emotional & Identity"},
    "Q18": {"dimension": "EI", "section": "Emotional & Identity"},
    "Q19": {"dimension": "EI", "section": "Emotional & Identity"},
    "Q20": {"dimension": "SI", "section": "Emotional & Identity"},
    "Q21": {"dimension": "ED", "section": "Expression & Drive"},
    "Q22": {"dimension": "ED", "section": "Expression & Drive"},
    "Q23": {"dimension": "ED", "section": "Expression & Drive"},
    "Q24": {"dimension": "ED", "section": "Expression & Drive"},
    "Q25": {"dimension": "ED", "section": "Expression & Drive"},
}


def get_question_dimension(question_id: str) -> List[str]:
    """
    Get the dimension(s) associated with a question.
    
    Used by the scoring engine to aggregate answers by dimension.
    
    Args:
        question_id: Question identifier (e.g., 'Q1')
        
    Returns:
        List of dimension codes (e.g., ['RL'])
        Returns empty list if question_id not found
        
    Example:
        >>> get_question_dimension('Q1')
        ['RL']
    """
    return QUESTION_DIMENSION_MAP.get(question_id, [])


if __name__ == "__main__":
    # Quick validation test
    print("=" * 70)
    print("InnerMap Engine - Questions Module")
    print("=" * 70)
    print(f"\n✓ Total questions: {len(QUESTIONS)}")
    print(f"✓ Enum types defined: {len(ANSWER_TYPES)}")
    
    print("\n📋 Questions by section:")
    for section, questions in get_all_questions().items():
        print(f"  {section}: {len(questions)} questions")
    
    print("\n✓ Module loaded successfully")
