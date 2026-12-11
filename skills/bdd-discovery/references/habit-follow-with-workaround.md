# Follow with a workaround

Walk every question and ask "is there a temporary workaround?" Invent
an example of the answer, then give it a rule:

1. Name the behaviour the workaround's outcome turns on.
2. When an existing rule states that behaviour, put the workaround
   under it.
3. Otherwise draft a rule that states the behaviour the workaround
   assumes, and put the workaround under that new rule.

Done when every question has been walked and every workaround sits
under the rule it spotlights. The workaround keeps the behaviour on the
map while the question waits for its owner, so the question stays on
the list of red cards.

## Example

Q1's workaround turns on when an address can change, which Rule 1
states. Q2's workaround turns on whether a change costs anything, which
no rule states, so it gets Rule 2.

```markdown
## Rule 1: A delivery address can be changed until the order is picked up

1.1 **The one where the order is still being prepared**
  - Peter's Margherita is in preparation.
  - He changes the delivery address to his office.
  - The change is accepted.

1.2 Workaround for Q1: **The one where the courier is on the way to the restaurant**
  - Peter's Margherita is waiting for pickup, and Sam is riding over to collect it.
  - Peter changes the delivery address to his office.
  - The change is accepted, and Sam is sent the new address.

## Rule 2: Changing the delivery address is free

2.1 Workaround for Q2: **The one where the office is further away**
  - Peter's order to his home, 1 mile away, cost £12.
  - He changes the delivery address to his office, 4 miles away.
  - He still pays £12.

## Questions

1. **Courier on the way:** Once a courier is heading to the restaurant, can the address still change, or does
   that count as picked up? *Owner: delivery operations.*
2. **Change fee:** Does a new address further away cost more to deliver to? *Owner: product owner.*
```
