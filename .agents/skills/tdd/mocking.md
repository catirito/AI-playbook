# Supply the outside condition

A borrower can collect a reserved game until its hold expires. Suppose the agreed rule is that the hold ends **at** its deadline. Testing this by waiting until noon is slow and leaves the outcome at the mercy of the machine clock. Supply the current instant as an input to the decision.

```python
from datetime import datetime, timezone

def can_collect(deadline, *, now):
    return now() < deadline

def test_hold_ends_at_noon():
    noon = datetime(2030, 6, 4, 12, tzinfo=timezone.utc)
    assert can_collect(noon, now=lambda: noon) is False
```

In the running application, the caller supplies a clock such as `lambda: datetime.now(timezone.utc)`. In the test, the lambda is a stub for that clock. It supplies an instant; the application still decides whether the hold is open. An implementation using `<=` fails at noon. A check made an hour earlier would miss that boundary defect.

## Decide what a double can establish

Substituting the loan policy itself would let the fixture choose whether the borrower can collect. Such a test might establish that a screen renders “expired”, but it could say nothing about the deadline rule. Name the promise being tested before deciding what to replace.

A different boundary may call for a different observation. When a borrowed game comes back, the library must request a notice for the first player waiting for it. A recording stand-in can capture the request handed to the notification service:

```python
def test_return_requests_a_notice_for_the_waiting_player(library_with_notifier):
    notices = []
    library = library_with_notifier(notify=notices.append)
    library.lend("Orbit", "Nico")
    library.reserve("Orbit", "Zoe")

    library.return_copy("Orbit", "Nico")

    assert notices == [("Zoe", "Orbit")]
```

Here the fixture builds a fresh library with one copy of Orbit. Lending, reservations and returns all run normally. The list gives evidence of one notice addressed to Zoe for the right game. Actual delivery requires a separate check of the notification adapter. If the question is whether a hold survives reopening the library, use isolated real storage and reopen it; a recording stand-in cannot answer that question.
