# Profile project cards

A visitor to the GitHub profile sees project cards with images and bilingual descriptions.

## Sub-features

- `cards-images` every card/divider image loads from `assets/`.
- `cards-links` each card links to its project.

## How to get to it (user POV)

- Open https://github.com/noowxela.

## Driving it with verify-doc

- `$V check`; expect `check-profile: OK`.
- `$V render README.md profile`; view `profile.png` and confirm the cards and dividers are drawn.

## Gotchas

- GitHub proxies images through camo; local rendering is a stand-in for GitHub rendering.
