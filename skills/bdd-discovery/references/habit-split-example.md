# Split an example that illustrates several rules

Walk every example and ask "which rule does its phrasing spotlight?"
An example will *use* other rules: a successful address change needs a
valid address. That is fine while its phrasing keeps one rule under the
spotlight. When it spotlights two, split it into one example per rule.

Splitting shows which details each rule needs. Keep in each part only
the details its own rule turns on, and drop the rest: they belong to
the other part.

Put each part under the rule it spotlights, as step 3 of How to Run It
does for every example.

## Example

Before: one card spotlights both the order state and the delivery range.

```markdown
## Rule 1: A delivery address can be changed until the order is picked up

1.1 **The one where Peter moves the delivery to his office**
  - Peter's Margherita is in preparation.
  - The restaurant delivers within 5 miles, and his office is 4.8 miles away.
  - He changes the delivery address to his office.
  - The change is accepted.
```

After: each part sits under its own rule and keeps only its own details.

```markdown
## Rule 1: A delivery address can be changed until the order is picked up

1.1 **The one where the order is still being prepared**
  - Peter's Margherita is in preparation.
  - He changes the delivery address to his office.
  - The change is accepted.

## Rule 2: An address outside the restaurant's delivery range is rejected

2.1 **The one where the office is just inside the range**
  - The restaurant delivers within 5 miles.
  - Peter changes the delivery address to his office, 4.8 miles away.
  - The change is accepted.
```
