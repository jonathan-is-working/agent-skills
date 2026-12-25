# README Guide

A README is a storefront. It makes a stranger want the project, then gets them to try it in one step. It is not the manual: they will explore the rest once they are inside.

## Contents

- [The bar](#the-bar)
- [What goes in, what moves out](#what-goes-in-what-moves-out)
- [The headline](#the-headline)
- [Features](#features)
- [Install and use](#install-and-use)
- [Readable by agents](#readable-by-agents)
- [Attractive without a template](#attractive-without-a-template)
- [Remove the generic parts](#remove-the-generic-parts)
- [Shape per project type](#shape-per-project-type)
- [Special situations](#special-situations)
- [Skeleton](#skeleton)

## The bar

| Time | The reader thinks | Because of |
| :--- | :--- | :--- |
| 3 seconds | "Oh, I want that" | Headline and preview |
| 15 seconds | "It does what I need" | Three or four one-line features |
| 1 minute | "It works on my machine" | One block to copy |

Aim for 40 to 80 lines. Every line either makes the reader want it or gets them running. A line that does neither moves to `docs/` or goes away.

## What goes in, what moves out

In this order:

1. **Name** with one emoji that fits: `# 🎨 tempera`.
2. **Headline** in bold, then one plain sentence saying what it is and what makes it different.
3. **Up to three badges**, then the **preview**.
4. **Features**: three or four, one line each.
5. **Quick Start**: what you need in one line, one block, and what happens next in one line.
6. **Commands**, only if people come back for them: five rows at most.
7. **Links** to the docs, four at most; with more pages, link one index such as `docs/README.md`. Then **Contributing** and **License**, one line each.

| Moves out | To |
| :--- | :--- |
| Full options, configuration, keys, API, troubleshooting | `docs/`, one link from the README |
| Architecture, algorithms, protocols, design choices, test setup | `CONTRIBUTING.md` |
| Other ways to install, uninstalling, build variants | `docs/install.md`, or under the first way if it is one line |
| Minor limits | The docs page of that feature |

Move, do not delete: create the page, link it, and check that nothing was lost. If the project is so small that there is nothing to move, do not create empty pages. If another file requires the part you move (a rule in `CONTRIBUTING.md`, a test, a link), update it in the same change.

Four things always stay, in one short line each: what the reader needs before installing, a cost or an account, a real danger (deletes, spends, runs code unattended, not affiliated with a brand), and a platform that does not work. Hiding those costs more trust than they cost space.

## The headline

It is the most important line of the page. Never keep the first one that comes.

1. Say what people do today without this tool: a manual chore, a worse tool, nothing. That is what you are selling against.
2. Finish this sentence five ways: "Now you can ...".
3. Turn them into five headlines, using different angles:

| Angle | Example |
| :--- | :--- |
| Input to outcome | Write your day in plain words. Get tasks, a searchable memory and a planned week. |
| Stop the pain | Stop paying your strongest model to read files. |
| The feeling | Markdown notes that read like a page. |
| At a glance | Your AI subscription quotas, one glance away in the GNOME top bar. |
| The promise | Make a Neovim colorscheme you'll actually want to keep. |

4. Keep the one that passes all three: **can I picture it, is it true, could no other project say it?**

If the owner already has a line with that energy, keep it. It is usually better than yours.

The sentence under it is calm and clear: what it is, where it runs, and the one thing that sets it apart. Name an audience only when it is a real one; "for people who like X" says little. Use the category people search for. Name the language or framework only if it changes the reader's choice.

## Features

Three or four, one line each:

```markdown
- **<Hook of two to five words>** - <what you get, in 6 to 14 plain words>
```

Write what the reader **gets or stops doing**, never how it works. This is the part that technical authors get wrong most often.

- **Friend test:** read it to someone who uses tools like this but never saw the code. If they ask "what is that?", rewrite it.
- **So what test:** after each line, ask "so what?". If there is an answer, that answer is the feature.
- **Keep out:** libraries, protocols, algorithms, file formats, flags, paths, thresholds, intervals, versions, model names, hashes, and test numbers. A single key or an integration that people look for (`Space`, Google Calendar, Claude Code) may stay when it is the pleasure or the reason to choose.
- **Show, when you can.** A tiny real example sells better than a description: `"send the report by Monday" becomes a dated task`. An example in everyday words is not technique, so keep at least one if the product allows it. The line may then reach 18 words.
- Keep what makes the project different, in the reader's words: "answers quote the note they come from" is a benefit; "retrieval with source line offsets" is not.
- One idea per line. No second sentence that explains, no list of everything supported.
- Start each hook differently, and order them by desire: the one that makes people try it comes first.
- Say it as a native speaker would. If a hook sounds clever but takes a second reading, use the plainer one.
- Check hooks against the rest of the page: "stays on your computer" next to "sent to a provider" loses the reader. Say precisely what stays and what leaves.
- Energy, but true: the project must really do it today. No superlatives, no invented numbers.

| Too technical | Sells |
| :--- | :--- |
| **Each skill gets its own schedule.** FSRS-7 tracks reading, listening and writing separately for every word | **Study only what is slipping** - each word comes back just before you would forget it |
| **Stop on upstream changes.** Each repository is pinned to a 40-character commit SHA, and the script blocks if upstream moved | **No surprise updates** - you get exactly the version that was reviewed |
| **Spot a low quota.** The icon turns amber at 40 % of the 5 h window and red at 15 % | **See trouble coming** - the icon changes color before you run out |
| **Smart Export** - Effortlessly export your themes | **Export once, use it anywhere** - one file to drop into Neovim, nothing to install |

Avoid "never" and "always" in a hook: they are guarantees, and one bad day makes them false.

## Install and use

The README shows one route: the shortest one that works. Everything else in this list applies to the docs page too.

- State requirements in one line before the command, with minimum versions taken from the manifest, CI, or the dependencies. If no source gives one, write "tested with <version>" after testing it. Do not guess a minimum.
- Other platforms and variants go to the docs, or on one labelled line each.
- If there is no published package, say so and show the build from source. Never write `npm install x` or `brew install x` before that package exists.
- End the block with the first real command, the one that gives the reader their first win, and say in one line what they will see. Never make the reader put fake content into their own data or run something that deletes: use their real first task, or a demo that stays apart. An editor that opens is fine when writing is the product.
- Say in the docs what the project writes outside its folder and how to remove it. Keep it in the README only if it would surprise someone.
- Warn before a command that deletes, overwrites, uploads, or costs money.

## Readable by agents

What helps an agent helps a hurried person too. Do not write a second README for agents.

- Commands are plain text in fenced blocks with a language (`sh`, `python`), without `$` prompts or output mixed in. Put output in a separate `text` block.
- Commands run as written, in order, from a stated directory. Include `cd`. Mark every value to replace as `<LIKE_THIS>` and say where to get it.
- Prefer non-interactive commands. If a step asks a question, opens a browser, or needs a login, say so.
- Name exact files, flags, environment variables, ports, and defaults. "Configure it as needed" helps nobody.
- Headings say what they contain. `Install` and `Use` are easy to find; a specific one such as `Make your first theme` is just as good.
- Important facts are visible text. They are not only in an image, a badge, a video, or a collapsed block.
- Keep one source of truth. Link to a reference instead of copying it, so the two cannot disagree.
- Links to files in the repository are relative.

Create or change `AGENTS.md` only for rules that an agent cannot find in the README, `CONTRIBUTING.md`, or the code: an unusual test command, a generated file that must not be edited, a forbidden action. Keep it to those rules. No project overview, no folder tree. Do not add `llms.txt` to a repository by default; it is meant for documentation sites.

Never write text addressed to agents that a human reader cannot see, such as instructions in HTML comments.

## Attractive without a template

- Energy comes from verbs, short lines, and a real demo, not from adjectives or exclamation marks.
- Punch belongs in the headline and the feature hooks. Everything after them is plain, so that they stand out.
- Give key sections a heading with some life when it stays clear: `Your first theme, in one command`, `Now make it yours`. Keep `Features`, `Install`, and `License` as they are.
- Let one strong, real image do the work. If the product moves, show it moving. It goes above the fold and shows the result, not the settings.
- Add a light and a dark version only when the image looks wrong on one of them.
- Center the header, from the title to the preview, with `<div align="center">` and blank lines inside it. Everything after it stays left-aligned.
- Use up to three small badges on one line, each answering a question before installing: do the tests pass, which version do I need, may I use it (license)? "PRs welcome" and a list of the stack are decoration.
- Use headings, short paragraphs, and white space. Skip horizontal rules between every section.
- Put one emoji in the title, chosen for this project. Keep emoji out of section headings and bullets: the same rocket and scroll on every repository identify nothing.
- If the project has a point of view, a sense of humor, or an odd origin, let the owner's own words show it.

## Remove the generic parts

These are signs of text that nobody checked. They do not prove that a model wrote it, so fix the content, not only the word.

| Sign | Repair |
| :--- | :--- |
| Could describe any project | Add the specific input, output, number, or limit, or delete it |
| `powerful`, `seamless`, `robust`, `blazing fast`, `comprehensive`, `effortless`, `cutting-edge` | State the behavior that made you want the word |
| "It's not just X, it's Y" | Say Y |
| Three adjectives or three clauses every time | Keep the one that is true and useful |
| Hook that fits any project (**Fast & Simple**, **Privacy First**) | A hook that only this project could use |
| "Say goodbye to", "unlock the power of", "X, reimagined", "The result? ..." | Say the result directly |
| Same emoji, badge row, and menu as other repositories | Remove them |
| Roadmap, acknowledgements, or FAQ with invented content | Remove the section |
| Folder tree, architecture essay, test count | Move the design rules to `CONTRIBUTING.md`; drop trees and counts, which go stale |
| Closing slogan ("Built with care") | End on the license |
| Claims without a source: "production-ready", "trusted by" | Link the proof or remove it |

Do not swap one tic for another. A README made only of short, clipped sentences also sounds generated. Read it aloud and vary the rhythm where it sounds mechanical.

## Shape per project type

| Type | Preview | The part that matters most |
| :--- | :--- | :--- |
| CLI or TUI | Terminal recording, or real output as text | Install per platform, 3-6 real commands, files it touches |
| Web app or site | Screenshot linked to the live site | Live link first, then self-hosting |
| Library | 5-15 lines of code with the result | Supported versions, smallest full example, API link |
| Editor plugin or theme | Screenshots of real files | Snippet for the common plugin manager, defaults, how to change them |
| Mobile app | Two or three screens | Download, supported OS versions, permissions |
| Dataset, model, or paper | Sample rows or a figure | What is included, license, how to reproduce, citation |
| Template or starter | The rendered result | How to start from it and what to change first |
| Collection or monorepo | None needed | Table of contents with one plain line per item |
| Desktop app or game | The main action, moving if it moves | Download or build per system, controls |
| Browser extension | The panel at work on a test page | Store link or manual loading, permissions, sites it reads |
| API, backend, or bot | One request and its real response | Run it locally, configuration table, authentication, limits |
| GitHub Action or CI tool | The result on a pull request | A workflow to copy, inputs, outputs, permissions it needs |
| Container image or deployment | None, or the running service | One command to start, ports, volumes, how to update and remove it |
| MCP server, agent skill, or plugin | A request and what the agent did | Configuration for each client, what it can read and change |
| Dotfiles or configuration | The result on screen | What it replaces, how to go back, how to take only a part |
| Hardware or firmware | A photo or a schematic | Parts, wiring, flashing, supported boards |

## Special situations

| Situation | What changes |
| :--- | :--- |
| Fork | Say in the first lines what it is a fork of and what differs. Keep upstream credits and license. Do not restyle the upstream README without the owner's request |
| Coursework or thesis | Name the course, the authors, and what was learned. Keep results and their conditions exactly. Shorter is fine; no invented users or contribution call |
| Learning project | Say so with pride, not as an excuse. Two or three features are enough |
| Unfinished or experimental | One plain status line near the top: what works today, what does not. No roadmap that nobody promised |
| Archived or replaced | First line: no longer maintained, since when, and what to use instead |
| Private repository | Use GitHub's own badge address (`actions/workflows/<file>/badge.svg`): external badge services cannot read it. Mention that cloning needs access |
| README in another language | Keep the language, including the headings. Translate only on request, as a second file linked from the first |
| No license | Do not add one or claim one. Tell the owner that others may not reuse the code |
| Needs a paid service, an account, or a key | Say it before the install command, with what it costs or where to get it |
| Can delete, send, spend, scan, or run code unattended | Say what it can do and how it is limited, before the first command. Name defaults that are not safe |
| Unofficial client of a brand or service | Keep the disclaimer near the top, and its exact wording |
| Works on fewer systems than it claims | Claim only what CI or a real run proves. List the others as untested |
| CI badge would show a failure | Find out why and report it. Do not hide the badge to look healthy, and do not blame the README change without checking |

### Several repositories at once

- List them first with visibility, fork status, contributors, and local uncommitted work. Leave out forks and other people's repositories unless they were named.
- Work in fresh clones, so that nobody's local changes move.
- Share the rules, never the sentences. Read the finished taglines and features side by side: if two could be swapped, rewrite one.
- Check for workflows that deploy on push, use one commit message, then compare local and remote commits, open each rendered page, and read each CI result.

## Skeleton

A starting point, not a form to fill. Delete what does not apply.

````markdown
<div align="center">

# <emoji> <name>

**<Headline>**

<CI badge> <required version badge> <license badge>

<One plain sentence: what it is, and what sets it apart.>

![<what the image shows>](assets/<preview>.png)

</div>

## Features

- **<Hook>** - <what you get>
- **<Hook>** - <what you get>
- **<Hook>** - <what you get>

## Quick Start

You need <the short list>.

```sh
<install command>
<first real command>
```

<What they see now, and the one thing to try next.>

[Guide](docs/guide.md) | [Commands](docs/commands.md) | [Everything else](docs/README.md)

## Contributing

Issues and pull requests are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.
````
