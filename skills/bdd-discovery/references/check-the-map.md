# Check the map

You are checking the examples in an example map someone else wrote.
Judge the cards as written: the map is all you get.

Read [`examples.md`](examples.md), next to this file. Check every
example against every check in it.

Report each example that fails: its rule heading and the example,
copied exactly as written, then one `Check:` and `Why:` pair for each
check it fails:

```markdown
## Rule 1: A delivery address can be changed until the order is picked up

1.1 **The one where Peter moves the delivery to his office**
  - Peter's Margherita is in preparation.
  - The restaurant delivers within 5 miles, and his office is 4.8 miles away.
  - He changes the delivery address to his office.
  - The change is accepted.

Check: Focused on one rule
Why: the example spotlights both the order state and the delivery range
```

`Why` says what in the example fails the check. It never says what to
change: the author decides the fix.

Done when every example has been checked against every check. When
nothing fails, reply "All examples pass."
