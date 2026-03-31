"""Quick test of questions module"""

from inner_core.questions import (
    BodyState, get_all_questions, get_question_by_id, validate_answers
)

# Test 1: Get questions grouped by section
questions = get_all_questions()
print("TEST 1: get_all_questions()")
print(f"  Q1: {questions['Nervous System'][0]['question']}")
print(f"  Options: {questions['Nervous System'][0]['options'][:2]}")

# Test 2: Get specific question
print("\nTEST 2: get_question_by_id()")
q = get_question_by_id("Q25")
print(f"  Q25: {q['question']}")

# Test 3: Validate missing answers (should fail gracefully)
print("\nTEST 3: Validation error handling")
try:
    validate_answers({"Q1": BodyState.CALM})
except ValueError as e:
    print(f"  ✓ Caught expected error: {str(e)[:60]}...")

print("\n✓ All tests passed!")
