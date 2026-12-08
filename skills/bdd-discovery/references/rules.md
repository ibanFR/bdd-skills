# Rules

A rule states one aspect of the story's behaviour in general terms;
the examples under it are its concrete cases. Label each card **rule**,
whatever the team calls it (business rule, acceptance criterion,
requirement).

## What a good rule looks like

Check every rule you suggest or review against every check below:

- **Declarative**: one plain sentence in the present tense, such as "An
  address outside the restaurant's delivery range is rejected".
- **Atomic**: one rule per distinct condition or decision the story
  implies. A rule that bundles two independent decisions is two rules.
- **Abstract**: "Address changes are allowed before pickup" is a rule;
  "Peter changes his address at 18:04" is an example.
- **Implementation-free**: describe behaviour as if a person handled it
  manually, so the rule survives a rewrite of the system. A rule naming
  a table, endpoint, or screen widget fails.
- **Scopes the story**: it draws a line the story title leaves open.
  The rules together say what the story includes; a restated story
  draws no line and is not earning its card.
