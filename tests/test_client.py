import pytest
from unittest.mock import Mock
from uuid import uuid4

from proofline.client import ProoflineClient

def test_iter_reviews_raises_on_cursor_loop():
    client = ProoflineClient.__new__(ProoflineClient)
    org_id = uuid4()

    page = Mock()
    page.truncated = True
    page.next_cursor = "cursor1"
    page.items = ["review1"]

    # Return the same page twice to simulate an infinite loop
    client.list_reviews = Mock(side_effect=[page, page])

    with pytest.raises(Exception) as exc:
        list(client.iter_reviews(org_id))

    # Check the exact type attribute of the ProoflineError
    assert getattr(exc.value, "type", "") == "urn:proofline:sdk:invalid-pagination"

def test_wait_for_review_timeout_zero():
    client = ProoflineClient.__new__(ProoflineClient)
    org_id = uuid4()
    review_id = uuid4()

    # Create a mock review that is still in progress
    pending_review = Mock()
    pending_review.status = "PENDING"
    pending_review.id = review_id
    pending_review.assessment_count = 1
    pending_review.assessments = []

    client.get_review = Mock(return_value=pending_review)
    client._base_url = "https://proofline.sh"

    # With timeout=0, it should check exactly once and time out
    outcome = client.wait_for_review(org_id, review_id, timeout=0)
    
    assert outcome.status == "TIMED_OUT"
    assert client.get_review.call_count == 1