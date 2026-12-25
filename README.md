# zekuuu.github.io

The documentation site for my projects, at [zekuuu.github.io](https://zekuuu.github.io). GitHub Pages builds it with Jekyll every time `main` changes. There is nothing to deploy by hand.

## Change a guide

Every page is a Markdown file in `_docs`. Edit it on GitHub and commit. The site updates in a minute or two.

## Add a project

Only projects listed on [my portfolio](https://zeankurt.vercel.app/projects) go here. The steps are in [AGENTS.md](AGENTS.md#add-a-project), and this checks the rule:

```bash
python tools/check.py
```

## See it on your computer

You need Ruby.

```bash
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4000.

## Design

The layout, colors and behavior are described in [DESIGN.md](DESIGN.md). Agents and contributors start at [AGENTS.md](AGENTS.md).
