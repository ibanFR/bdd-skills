# Documentation site

`site/` is the documentation site for people using the skills: Jekyll with the just-the-docs theme, deployed to
GitHub Pages by `.github/workflows/pages.yml`.

- **Glossary**: the site's Glossary page renders `GLOSSARY.md`, so edit terms there, not in the site.
- **Skill reference pages** follow `site/_templates/skill-reference.md`.
- **Blog posts** go in `site/_posts/`; copy an existing post's front matter. `categories` (broad topic) and `tags`
  (specific concept) each generate an archive page per name, so reuse existing names where one fits.
- **Preview** with `./site/start_local_server.sh`.

