# Rules

A rule is an abstract statement that describes a single aspect of
behaviour, summarising a group of examples. Call them **rules**, even
when the team says business rules, acceptance criteria, or
requirements: each of those terms drags its own baggage in.

## Where rules come from

Both directions are legitimate:

- **Story arrives with rules** (acceptance criteria, a spec): walk each
  rule and invent examples that test whether it is stated correctly.
- **Story is vague**: invent examples of typical behaviour first, then
  name the rules that govern them.

## What a good rule looks like

Check every rule you suggest or review against all four:

- **Atomic**: one rule per distinct condition or decision the story
  implies. Two conditions joined by "and" are two rules.
- **Abstract**: "Address changes are allowed before pickup" is a rule;
  "Peter changes his address at 18:04" is an example.
- **Implementation-free**: describe behaviour as if a person handled it
  manually, so the rule survives a rewrite of the system. A rule naming
  a table, endpoint, or screen widget fails.
- **Adds a boundary**: it says something the story title does not
  already imply. A restated story is not earning its card.

## Source

- Matt Wynne, "Introducing Example Mapping", Cucumber blog, 2015.
- Nagy & Rose, *The BDD Books: Discovery*, ch. 2.
