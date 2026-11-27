# repo-portfolio-page

Turn a list of your projects into a clean one-page portfolio site. Publish it free on GitHub Pages.

**What it is:** one Python script that writes a single `index.html`. No installs, no build tools.
**When to use it:** you have several repos and want one link to put on your CV or LinkedIn.

## 3 steps

1. Copy `samples/projects.json` and edit your name, role, bio and projects.
2. Run: `python src/portfolio.py my.json` (writes `site/index.html`).
3. Put `site/index.html` in a repo named `YOUR_USERNAME.github.io`, or turn on Pages in any repo's settings.

## Options

- Projects are grouped by the `group` field. Each group gets a section and a nav pill.
- `python src/portfolio.py --fetch YOUR_USERNAME` pulls your public non-fork repos from the GitHub API. It uses repo descriptions as they are, so write good ones first. Needs internet.

## Tip

Write the description as the result a visitor gets, not the tools you used. "CSV in, dashboard out" beats "Python script".

`samples/index.html` is an example output. By Khaled Dawod. MIT license.
