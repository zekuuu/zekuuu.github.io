# Design of the docs site

Read this before you change a layout, a style or a script. It describes how the site looks and behaves now, and the rules that keep it that way. How to run, check and add pages is in [AGENTS.md](AGENTS.md).

The site is a standard documentation layout: a sidebar tree on the left, one page in the middle, the headings of that page on the right. What makes it this site is that it says which projects you can really use and which parts of the others do not work. Status and warnings are therefore content, not decoration.

The page frame, header buttons, footer, back to top button, scroll progress bar, hover colors, tags, 404 page, Unbounded headings, sharp edges, warm paper and flat colors come from the [portfolio](https://www.zeankurt.dev).

## The frame

Every page uses the same frame, the home page and the 404 page included. Never make a page without it. If a shared part changes on the portfolio, change it here too.

```text
+--------------------------------------------------------------+
| Logo   [ Search the docs   / ]   GitHub  [Theme] [Portfolio] |  header, sticky, 4rem
+--------------+--------------------------------+--------------+
| All projects | Docs / Group / Project / Page  | On this page |
| Group      v | Title                          |  Heading     |
| +> Project > | Lead                           |  +> Subhead  |
| +> Project v | [status, role, year, stack]    |  Heading     |
| |  +> Page   | Text                           |              |
| |  +> Page   |                                |              |
| Group      > | Previous              Next     |              |
+--------------+--------------------------------+--------------+
| ZK. contact, socials         | Docs links, portfolio links   |
+--------------------------------------------------------------+
| Copyright                      Source  [Theme]  [Back to top]|
+--------------------------------------------------------------+
     18rem            text up to 48rem               15rem
```

The frame stops growing at 90rem, stays centered, and has a line on both sides from 640px. The header and footer are inside it.

| Width | Sidebar | On this page | Header |
|---|---|---|---|
| Under 1024px | In a menu that slides in from the left | A folded box under the title | Logo, search, theme from 640px, menu button. Slides away while scrolling down. |
| 1024 to 1279px | Fixed column | A folded box under the title | Full, always visible |
| 1280px and up | Fixed column | Fixed column on the right | Full, always visible |

## Sidebar

The tree has three levels. It is built from `_data/groups.yml`, `_data/projects.yml` and the front matter in `_docs`. Never write a link into it by hand. The last group, Help, comes from `_help` and has no projects, so its pages are at level 2.

| Level | What it is | Behavior |
|---|---|---|
| 1. Group | A name from `groups.yml`, then Help | Opens and closes. Open by default. The browser remembers closed groups. A group with no projects is not shown. |
| 2. Project | A link to its first page, with a separate arrow button | The arrow opens its children without leaving the page. Only the current project starts open. |
| 3. Page or section | The other pages of the project. If the project has one page, the `##` headings of that page. | Links |

- **This page** has a solid ink fill and `aria-current="page"`. There is only one.
- **The project you are in** is bold.
- **The section being read** is bold with an ink arrow, and has `aria-current="location"`.
- **Every nested item hangs from its parent on a connected arrow**, like a file tree: `├─>` for each item and `└─>` for the last. It is drawn in CSS, so it never breaks between rows and screen readers do not read it. Do not type the characters. `###` under "On this page" uses the same arrow.
- The sidebar scrolls by itself. It keeps its position between pages and brings the current link into view.
- Its HTML is in the page once. On small screens `site.js` moves it into the menu and puts it back. Do not add a second copy.
- Do not go deeper than three levels. Split the page or the project instead.
- **A row is one surface.** The link and its arrow button get the same fill, on hover and on this page. Never give two halves of one row, field or box different hover colors. A vertical line separates the project link from its arrow button. Hovering underlines the link or outlines the button.
- Do not add icons, badges or counts to the tree.

## A page, from top to bottom

1. **Breadcrumb**: Docs / Group / Project / Page, or Docs / Help / Page. The last item is not a link.
2. **Title**: the only `h1`, from the front matter.
3. **Lead**: the `description`, one or two sentences.
4. **Facts and buttons**: status, version, year, what a reader may do with the code, stack, download and code. Below them, one sentence if the code is not open source. All of it comes from `code:` in `projects.yml`, so do not write it in a guide. The version comes from the newest GitHub release, links to it, and appears only if there is one. The role appears only on team projects. Only on the first page of a project.
5. **On this page**: folded, under 1280px only.
6. **Text**: starts at `##`. Never use `#` in a page.
7. **Previous and next**: follows the order of the sidebar and crosses from one project to the next.

There is no "Edit this page" link: only the owner can edit, so it is no use to a reader.

"On this page" lists `##` and `###`. It appears when a page has two or more.

## The home page

An index, in this order: title, one sentence, **What you can use today**, then every project by group, then Help. The yellow box lists only projects with the status `ready` or `prerelease`, each with a first step and its status. Do not feature a project in a second place on the page.

## Tokens

They are at the top of `assets/css/site.css`. Use the variable, never the value. If a color changes in the portfolio, change it here too.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` | `#f4f1ea` | `#0a0a0a` | Page |
| `--surface` | `#ffffff` | `#161616` | Search, code, row hover |
| `--surface-2` | `#ebe7dd` | `#1f1f1f` | Hover in the sidebar, inline code |
| `--ink` | `#0a0a0a` | `#f4f1ea` | Text, fill of the current page |
| `--ink-muted` | `#55524b` | `#a8a39a` | Secondary text |
| `--line` | `#0a0a0a` | `#f4f1ea` | Main borders |
| `--line-soft` | `#d6d1c4` | `#2e2e2e` | Lines inside a component. Never the only border of a control. |
| `--primary`, `--on-primary` | `#1f3cff`, `#ffffff` | `#6c86ff`, `#0a0a0a` | Links in text, main button, focus ring |
| `--block-yellow` | `#ffd84d` | `#f5cf4a` | Notes, work in progress, "What you can use today" |
| `--block-green` | `#2fd27f` | `#45d38b` | Ready to use |
| `--block-orange` | `#ff5a3d` | `#ff7657` | Warnings, page not found |
| `--on-block` | `#0a0a0a` | `#0a0a0a` | Text on yellow, green or orange, in both themes |
| `--frame`, `--side-width`, `--toc-width`, `--text-width` | | | 90rem, 18rem, 15rem, 48rem |

**Type.** Unbounded 700 (`.display`) is for the logo, `h1`, `h2` and tile titles. Geist is for everything you read. Geist Mono 12px (`.label`) is for data: dates, status, breadcrumbs, table heads and code labels. Sentence case everywhere.

**Shape.** Everything is square. Only `.tile` and callouts are rounded (6px, 8px from 640px).

**Color has a meaning.** Green is ready, yellow is a note or in progress, orange is a warning or an error, blue is a link or the main button. There are two exceptions, both from the portfolio and both asked for by the owner: hovering a `.hover-fill` control fills it with a random accent, never the same twice in a row, and the scroll progress bar goes from blue to green, yellow and orange. Use an accent for decoration nowhere else. Every other hover, such as a sidebar row, a search result or previous and next, uses `--surface-2`.

**Lines.** A black line separates parts of the frame, or opens and closes a table. A heading has space above it, not a line.

**Space.** Steps of .25rem. 3.25rem above an `h2`, 2rem above an `h3`, 1.1rem between blocks of text.

## Components

| Component | Where | Rule |
|---|---|---|
| Sidebar | `_includes/nav.html`, `nav-sections.html` | See above |
| On this page | `_includes/toc.html`, `headings.html` | Built with the site, so it works without JavaScript |
| Breadcrumb | `_includes/crumbs.html` | Also writes the breadcrumb data for search engines |
| Previous and next | `_includes/pager.html` | Order comes from the data files |
| Status | `_includes/badge.html` | Text from `statuses.yml`. Color never stands alone. |
| Icons | `_includes/icon.html` | One set, 1.75 stroke. Add a case there. No emoji. |
| Project rows | `.rows` in `index.html` | Every group on the home page uses them |
| Search button on the home page | `.home-search` | Under 1024px only. From there the header search is wide enough. |
| Tiles | `.tile` with `yellow` or `orange` | Yellow on the home page, orange and plain on the 404 page. Nowhere else. |
| Tags | `.tag` | The stack of a project |
| Footer | `_includes/footer.html`, `social.html` | Same layout as the portfolio. Links to the portfolio have the arrow and open a new tab. The email link fills in the subject with the page. |
| Back to top | `.to-top` | A fixed square, bottom right, after 520px of scrolling. It never covers a footer control, and moves the focus to the page. |
| Picture viewer | `.viewer`, made by `site.js` | Every `<figure>` picture opens larger, always dark. Esc, Close or a click outside closes it. |
| Code block | Fenced code with a language | Shows the language and a Copy button. Always name the language. |
| Table | Markdown table | Scrolls sideways by itself on small screens |
| Figure | `<figure>` with `<img>` and `<figcaption>` | Needs `width`, `height`, `alt` and, below the first screen, `loading="lazy"` |

### Callouts

A quote is a callout. There are two kinds, and at most two on a page.

```markdown
> Something to know before you start, such as "this is a pre-release".

> Something that can cost data, money, access or privacy.
{: .warning}
```

They print the word Note or Warning, so the color is not the only signal. If ignoring it does harm, it is a warning.

## Behavior every page has

Keep all of these when you change something, even if the task does not mention them.

**Finding things**
- `/` and `Ctrl+K` or `Cmd+K` open the search. Arrow keys move through the results, Enter opens one, Esc closes.
- Search covers the full text of every page and opens the section that holds the words. Before you type, it lists every project. No result and failed loading each have their own message.
- Every `##` and `###` has an address and a `#` link to copy.
- A page opened with a `#section` address is not hidden behind the header.
- An open dialog stops the page behind it from scrolling. The rule is on `html`: on `body` it would unstick the header and the sidebar.

**Reading**
- Light first. The theme is remembered and set before the page is drawn, so it does not flash.
- Buttons and menu links to other sites open a new tab and have the arrow icon. Links in the text of a guide open in the same tab.
- Printing leaves only the page itself.

**Keyboard and assistive technology**
- "Skip to content" is the first stop.
- The focus ring is visible on everything. Never remove it without a replacement.
- Anything that opens says so with `aria-expanded` or `<details>`. A dialog returns the focus when it closes.
- One `h1`, and no skipped heading levels.
- Contrast is at least 4.5:1 for text and 3:1 for controls, in both themes.
- Targets are at least 44px on touch screens. Sidebar rows may be 32px or more with a mouse.
- `prefers-reduced-motion` turns motion off.

**Without JavaScript**
- Text, breadcrumb, headings list, previous and next, and the desktop sidebar all work. Only search, copy, theme, back to top, the picture viewer and the small-screen menu need it.

**Search engines and sharing**
- Each page has its own title, description, canonical address and preview image. The sitemap is automatic.

**Safety**
- Nothing loads from another site, and text from outside is never written as HTML. The security rules are in [AGENTS.md](AGENTS.md#security).

**Speed**
- No frameworks, trackers, or fonts from other sites. One stylesheet and one script. The search text loads only when search opens.
- Pictures are WebP, at most about twice the width they are shown at.

## Motion

Everything that reacts moves a little, and nothing moves by itself. The rules are together under "Motion" in `site.css`. Add new parts there, not next to the component.

| What | How | Time |
|---|---|---|
| Hover and focus | Fill, text, border and underline fade | 150ms |
| Icons on hover | Move 1 to 3px the way they point: out, back, next, up, and the arrow of a sidebar row | 150ms |
| Press | Buttons go down 1px | 150ms |
| Sidebar lists, groups and "On this page" | Fold open and closed. Never when a page loads. | 200ms |
| Search, pictures, back to top | Fade in and out | 200ms |
| Small-screen menu, header | Slide in and out | 200ms |
| New page | The text fades in, the frame stays | 180ms |
| Copied | The button turns green until the word changes back | 150ms |
| Theme | Grows from its button | 450ms |

`prefers-reduced-motion` turns all of it off. Do not add loops, parallax, or parts that appear while you scroll.

## Do not

- No shadows, glows, gradients, blur or transparent overlays, except the dimmed page behind a dialog.
- No all-caps labels, wide letter spacing or decorative numbers.
- No small label above a title. The breadcrumb already does that job.
- No hero, card grid or marketing section.
- No "Was this helpful?", version picker, "last updated" date, language picker or cookie banner. Nothing on this site can make them true.
- No link to a page that does not exist yet.
- No project that is not on the portfolio. The rule is in [AGENTS.md](AGENTS.md).

## Before you finish

Check a long page (`/docs/nextjs-laravel-template/`), a page with several levels (`/docs/clario/install/`), the home page and the 404 page. Use 375, 768, 1024, 1280 and 1920px, in both themes.

- [ ] Nothing scrolls sideways except tables and code
- [ ] One link is marked as this page, and it is in view
- [ ] Every sidebar arrow, the menu and the search work with only the keyboard
- [ ] The section being read is marked while you scroll
- [ ] Previous and next follow the sidebar
- [ ] The browser console is empty
- [ ] `python tools/check.py` prints OK
- [ ] This file still describes the site. Update it in the same commit as the change.
