from agent.environment import NOT_FOUND, lookup_test_technique


def test_existing_technique():
    assert lookup_test_technique("equivalence-partitioning").startswith("equivalence-partitioning:")

def test_name_is_normalized():
    assert lookup_test_technique("  Syntax Testing ").startswith("syntax-testing:")

def test_unknown_technique():
    assert lookup_test_technique("pairwise").startswith(NOT_FOUND)