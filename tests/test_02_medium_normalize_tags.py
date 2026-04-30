from hypothesis import given
from hypothesis import strategies as st

from hypothesis_assignment.targets import normalize_tags


# TODO: Replace this placeholder with a property-based test.
# Required idea: normalize_tags should strip, lowercase, deduplicate,
# remove empty tags, and return sorted output.
# Hint: use @given(st.lists(st.text())).
def test_normalize_tags_properties():
    raise NotImplementedError("Write Hypothesis property tests for normalize_tags")
