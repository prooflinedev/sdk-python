"""A fake Proofline server for testing code that uses this SDK.

The clients already accept ``http://127.0.0.1`` as ``base_url``, so a test runs its
own code unchanged, with real HTTP and real parsing::

    with FakeProofline() as fake:
        review_id = fake.add_review(states=("RUNNING", "COMPLETED"))
        with ProoflineClient(fake.token, base_url=fake.url) as client:
            outcome = client.wait_for_review(fake.organization_id, review_id)

It covers requesting, reading, listing, stopping and rerunning pull request
reviews. ``fail`` queues problem responses, ``route`` answers other endpoints,
and ``requests`` records what the client sent. Anything else answers 404.
"""

from ._fake import FakeProofline
from ._review import fake_finding
from ._wire import FakeRequest

__all__ = ["FakeProofline", "FakeRequest", "fake_finding"]
