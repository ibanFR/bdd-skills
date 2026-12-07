# Examples

An example is one concrete situation that illustrates the behaviour of
the system. Capture whatever details mattered in the discussion.

## What a good example looks like

Check every example you suggest or review against every check below:

- **Plain language**: written in the team's own words; Given/When/Then
  belongs to formulation.
- **Titled**: name it like a *Friends* episode, "The One Where the
  Courier Already Has It". The title names the situation only; values
  and outcome go in the steps.
- **Told in steps**: two to four short ones: the situation, what the
  actor does with concrete values, and the outcome.
- **Focused on one rule**: it will inevitably *use* other rules, but
  its phrasing puts one rule under the spotlight. A successful address
  change uses a valid address, yet is written to direct attention to
  the order state. An example that illustrates several rules gets split.
- **Concrete**: named personas, actual addresses, real states, amounts,
  dates. Concreteness makes disagreement visible; a placeholder lets two
  people nod at different meanings.
- **About behaviour**: say "option" or "property" rather than a UI noun
  ("button", "dropdown", "modal"), so the card stays about behaviour
  rather than about a screen nobody has designed yet.
- **Counter-examples earn their place**: the happy path is the cheap
  half. Hunt the edge case nobody considered: what if the order is
  picked up while the customer is typing the new address? It shows the
  order state must be checked both when the change starts and when it
  is submitted. Edge cases that change the design are worth a card.

For example:

```text
The one where the order is still being prepared
Peter orders a Margherita to his home address by mistake
The order state is "in preparation"
He changes the address to his office address
The change is accepted
```
