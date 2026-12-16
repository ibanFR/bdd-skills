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
- **Context, action, outcome**: three to six short steps, in that
  order. The context is the state of the system before anything
  happens; never leave it out, even when it seems obvious. The action
  is the event that triggers the behaviour: what a person does, an
  input from another system, or a scheduled job. The outcome is the
  state afterwards, with enough detail to check that the system
  behaved as expected. When drafting, start from the outcome and work
  back to the context it needs.
- **Focused on one rule**: it spotlights the rule it sits under, and
  holds only the details that rule's behaviour needs. Other rules may
  set the scene, such as a valid address or an order state, as long as
  the phrasing keeps the attention on its own rule. Test the outcome:
  it shows what that rule decides, and only that. An outcome that also
  shows what another rule decides, such as the new delivery fee under
  the address-change rule, or that turns on a behaviour no rule states,
  spotlights more than one rule. So the outcome states what the rule
  decides and stops there: "The change is refused", not "The change is
  refused and Peter is told to call the restaurant". A reason, a
  message or a notification is behaviour too; keep it only when a rule
  states it.
- **Concrete**: it leaves no room for doubt about what happens, read
  against the rule it illustrates. Where the rule turns on a detail,
  give the actual value: a named persona, a real address, state,
  amount or date. State it outright, even when another rule would let
  the reader work it out: "Peter orders at 6:15pm", not "Peter orders
  in time for it to arrive at 7pm". Where it does not, an
  intention-revealing phrase such as "a valid address" is concrete
  enough. A placeholder fails when two people could read it
  differently and both nod.
- **About behaviour**: say "option" or "property" rather than a UI noun
  ("button", "dropdown", "modal"), so the card stays about behaviour
  rather than about a screen nobody has designed yet.
- **Counter-examples earn their place**: the happy path is the cheap
  half. Hunt the edge case nobody considered: what if the order is
  picked up while the customer is typing the new address? It shows the
  order state must be checked both when the change starts and when it
  is submitted. Edge cases that change the design are worth a card,
  under the rule that states the behaviour they reveal. When no rule
  states it, as with checking the order state again on submit, draft
  that rule and put the card under it.

For example:

```markdown
1.1 **The one where the order is still being prepared**
  - Peter orders a Margherita to his home address by mistake.
  - The order state is "in preparation".
  - He changes the delivery address to his office.
  - The change is accepted.
```

## How many examples

Two to four examples usually make a rule clear. Stop adding examples to a rule when a new one
teaches nothing new about the behaviour, or turns to cases the product
owner does not care about. Examples are there for shared understanding,
not coverage: working through every combination of states and values
is testing, which the delivery team does after discovery.
