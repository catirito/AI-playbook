# Choosing a revealing example

A test can exercise the right public method and still miss the bug. Try this question before you run it: *what would a believable but broken implementation return for these inputs?*

## Make two possible rules disagree

At a board-game library, the first person to reserve a game gets the next turn. Imagine a defect that picks the alphabetically first name instead. Both tests below use a fresh reservations desk.

```python
def test_next_player(desk):
    desk.reserve("Orbit", "Ada")
    desk.reserve("Orbit", "Zoe")
    assert desk.next_player("Orbit") == "Ada"
```

This passes under both rules. A green run says nothing about which rule the library follows. Reverse the arrival order while keeping the names. Now the expected answer comes from the reservation policy and the incorrect alphabetical rule produces a different player.

```python
def test_earlier_reservation_has_priority(desk):
    desk.reserve("Orbit", "Zoe")
    desk.reserve("Orbit", "Ada")
    assert desk.next_player("Orbit") == "Zoe"
```

If the failure reads `expected Zoe, got Ada`, it describes a problem the librarian could recognise. Keep the test about priority. Whether a cancelled player loses their turn deserves a case of its own.

## Check what the librarian can learn

It is tempting to verify the order by inspecting the collection used by the desk:

```python
def test_names_are_appended_to_the_waiting_list(desk):
    desk.reserve("Orbit", "Zoe")
    desk.reserve("Orbit", "Ada")
    assert desk._waiting["Orbit"] == ["Zoe", "Ada"]
```

The collection can look right while the desk announces the wrong player. A move from lists to time-stamped reservation records would also break this assertion even if the announcement stayed correct. Calling `next_player` keeps the observation at the place the policy matters.

For your own case, use a named example from the brief or work out the answer independently. Avoid building the expectation with the application's selection function. A useful final check is to imagine removing or reversing the rule: would this particular assertion go red?
