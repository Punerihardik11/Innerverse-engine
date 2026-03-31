"""Test the new dimension mapping and metadata"""

from inner_core.questions import (
    DIMENSIONS,
    QUESTION_DIMENSION_MAP,
    QUESTION_METADATA,
    get_question_dimension,
)

print("=" * 70)
print("Testing Dimension Mapping & Metadata")
print("=" * 70)

# Test 1: DIMENSIONS constant
print("\n1. Available Dimensions:")
print(f"   DIMENSIONS = {DIMENSIONS}")

# Test 2: QUESTION_DIMENSION_MAP
print("\n2. Question Dimension Map (sample):")
print(f"   Q1 → {QUESTION_DIMENSION_MAP['Q1']}")
print(f"   Q6 → {QUESTION_DIMENSION_MAP['Q6']}")
print(f"   Q17 → {QUESTION_DIMENSION_MAP['Q17']}")
print(f"   Q25 → {QUESTION_DIMENSION_MAP['Q25']}")

# Test 3: get_question_dimension() helper
print("\n3. Helper Function: get_question_dimension()")
for q_id in ["Q1", "Q5", "Q6", "Q17", "Q25"]:
    dims = get_question_dimension(q_id)
    print(f"   {q_id} → {dims}")

# Test 4: QUESTION_METADATA
print("\n4. Question Metadata (sample):")
print(f"   Q1:  {QUESTION_METADATA['Q1']}")
print(f"   Q17: {QUESTION_METADATA['Q17']}")
print(f"   Q25: {QUESTION_METADATA['Q25']}")

# Test 5: Verify all questions have dimensions
print("\n5. Validation: All 25 questions have dimensions")
for i in range(1, 26):
    q_id = f"Q{i}"
    dims = get_question_dimension(q_id)
    assert dims, f"Missing dimension for {q_id}"
print("   ✓ All 25 questions mapped to dimensions")

# Test 6: Verify dimension consistency
print("\n6. Dimension Distribution:")
from collections import Counter
all_dims = []
for q_id in [f"Q{i}" for i in range(1, 26)]:
    all_dims.extend(QUESTION_DIMENSION_MAP[q_id])

dim_counts = Counter(all_dims)
for dim in DIMENSIONS:
    count = dim_counts.get(dim, 0)
    print(f"   {dim}: {count} questions")

print("\n✓ All tests passed!")
