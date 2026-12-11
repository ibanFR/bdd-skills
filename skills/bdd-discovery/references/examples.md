# Examples

An example is one concrete situation that illustrates the behaviour of
the system. Capture whatever details mattered in the discussion.

## What a good example looks like

Check every example you suggest or review against every check below:

- **Plain language**: written in the team's own words; Given/When/Then
  belongs to formulation.
- **Titled**: name it like a *Friends* episode, "The One Where the
  Courier Already Has It". Take the title from the example's context,
  the situation it starts in, in the steps' own terms.
- **Told in steps**: two to four short ones: the situation, what the
  actor does with concrete values, and the outcome.
- **Focused on one rule**: it spotlights the rule it sits under, and
  holds only the details that rule's behaviour needs. Test the
  outcome: it shows what that rule decides, and only that. Other rules
  may set the scene, such as a valid address or an order state, while
  the steps keep them in the background. An outcome that also shows
  what another rule decides, such as the new delivery fee under the
  address-change rule, or that turns on a behaviour no rule states,
  spotlights more than one rule.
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
