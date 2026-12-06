# Rules

A rule states one aspect of the story's behaviour in general terms;
the examples under it are its concrete cases. Label each card **rule**,
whatever the team calls it.

## What a good rule looks like

Check every rule you suggest or review against every check below:

- **Declarative**: one plain declarative sentence. Use "can" for a user
  ability ("A delivery address can be changed while the order has not
  been picked up") and plain present tense for a system behaviour ("An
  address outside the restaurant's delivery range is rejected").
- **Atomic**: one rule per distinct condition or decision the story
  implies. A rule joining two independent decisions with "and" is two
  rules.
- **Abstract**: it states the general case. "Peter changes his address
  at 18:04" is an example, not a rule.
- **Implementation-free**: describe behaviour as if a person handled it
  manually, so the rule survives a rewrite of the system. A rule naming
  a table, endpoint, or screen widget fails.
- **Adds a boundary**: it says something the story title does not
  already imply. A restated story is not earning its card.
