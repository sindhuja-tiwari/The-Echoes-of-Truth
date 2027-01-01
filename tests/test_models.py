import pytest
from pydantic import ValidationError

from reality.ground_truth import Assertion, DatasetTruth, DocumentTruth, Stance
from reality.models import OriginEstimate, Relationship, RelationshipType


def test_inferred_relationship_requires_evidence() -> None:
    with pytest.raises(ValidationError):
        Relationship(source_id="a", target_id="b", type=RelationshipType.DIRECT_COPY,
                     confidence=0.9, method="m")


def test_unknown_needs_no_evidence_but_self_loops_are_rejected() -> None:
    Relationship(source_id="a", target_id="b", type=RelationshipType.UNKNOWN,
                 confidence=0.0, method="m")
    with pytest.raises(ValidationError):
        Relationship(source_id="a", target_id="a", type=RelationshipType.UNKNOWN,
                     confidence=0.0, method="m")


def test_origin_bounds_are_ordered() -> None:
    with pytest.raises(ValidationError):
        OriginEstimate(confirmed=3, upper=2)


def test_ground_truth_rejects_duplicate_locations() -> None:
    claim = Assertion(proposition_id="p1", stance=Stance.SUPPORTS, origin_ids=("o1",))
    doc = DocumentTruth(location="a.txt", assertions=(claim,))
    with pytest.raises(ValidationError):
        DatasetTruth(seed=1, documents=(doc, doc))
