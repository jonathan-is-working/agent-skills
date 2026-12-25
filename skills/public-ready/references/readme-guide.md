# README Guide

How to write a README that people want to read and that a coding agent can follow.

## Contents

- [What the reader needs](#what-the-reader-needs)
- [Section order](#section-order)
- [Opening sentence](#opening-sentence)
- [Features](#features)
- [Install and use](#install-and-use)
- [Readable by agents](#readable-by-agents)
- [Attractive without a template](#attractive-without-a-template)
- [Remove the generic parts](#remove-the-generic-parts)
- [Shape per project type](#shape-per-project-type)
- [Skeleton](#skeleton)

## What the reader needs

Readers scan, and most leave early. Each step must be useful to someone who stops there.

| Time | Question | Answered by |
| :--- | :--- | :--- |
| 5 seconds | What is this? | Name, one sentence, preview |
| 30 seconds | Is it for me? | Features, requirements, limits |
| 2 minutes | Does it work for me? | Install, first command, expected result |
| Later | How do I do X? | Links to docs, `--help`, `CONTRIBUTING.md` |

## Section order

1. **Name**, with one emoji that fits the project: `# 🎨 tempera`.
2. **A short bold line** on why someone would want it, then up to three badges, then **one sentence** saying what it is and what it does.
3. **Preview**: one real image, recording, or code example.
4. **Links** that matter now: live site, download, docs. Skip a menu of the page's own sections; GitHub already builds an outline.
5. **Why**, one or two sentences, only if the owner has a real reason or a difference from a known alternative.
6. **Features**.
7. **Install**: requirements, command, how to check it worked.
8. **Use**: the first real task, then the few commands or options most people need.
9. **Limits and status**: unsupported platforms, experimental parts, what it changes on disk, what it sends over the network.
10. **Contributing** and **License**, one line each.

Only the name, the sentence, install, use, and license are always needed. No section exists because a template has it.

Length follows from content. A small tool often fits in 60-150 lines. When a reference table passes about 15 rows, keep the rows a beginner needs and move the full table to `docs/`. Never drop the rest silently. Do not cut requirements, limits, or a working example to reach a number.

## Opening sentence

Pattern: `<name> is a <category> that <does what> <for whom or where>.`

- Use the category a user would search for.
- Use "is", not "serves as", "acts as", or "empowers".
- Mention the language or framework only if it changes the user's choice.

| Before | After |
| :--- | :--- |
| A powerful, modern solution for seamless theme creation. | tempera makes Neovim colorschemes. Pick colors, see them on real code, and download one Lua file. |
| Blazingly fast file search reimagined. | `ff` finds files by name in Git repositories and skips ignored ones. |

## Features

- Three or four items, never more. Choose what would make someone try the project; the rest goes in the docs.
- Shape: `**Strong phrase.** The concrete fact that proves it.` The phrase is short, active, and about the reader. The next sentence says what happens, with a key, a format, a number, or a name.
- The phrase must fit this project. "Roll until it clicks." works for a theme generator with a roll key; "Fast and simple." works for everything, so it says nothing.
- Never let the phrase promise more than the fact delivers. Bold phrases are welcome here; `**Two words** - description` labels are not.
- List what the user can do, not how it is built. A technical choice belongs here when the user sees its effect: say the effect first, then the technique.
- Put the useful word first: people read the start of each line.
- Give the limit, number, format, or command that makes it checkable. Link a benchmark or drop the speed claim.

| Before | After |
| :--- | :--- |
| **Smart Export** - Effortlessly export your themes | **Export once, use it everywhere.** One Lua file, no plugin to install. |
| **Privacy First** - Your data stays yours | **Your pictures never leave your computer.** They are read in the browser, and there is no server. |
| **AI Powered** - Intelligent task management | **Just write your day.** "Send the report by Monday" becomes a task with a deadline. |

## Install and use

- State requirements before the command, with minimum versions taken from the manifest, CI, or the dependencies. If no source gives one, write "tested with <version>" after testing it. Do not guess a minimum.
- Put the shortest supported route first. Other platforms come after it, each labelled.
- If there is no published package, say so and show the build from source. Never write `npm install x` or `brew install x` before that package exists.
- After installing, give one command that proves it worked and what it prints.
- The first example does the main job of the project with realistic input, and shows the output or the file it creates.
- Say what the project writes outside its folder and how to remove it.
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

- Energy comes from verbs, a real demo, and precise details, not from adjectives or exclamation marks.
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
| Two-word bold label and dash on every bullet | A strong phrase and the fact that proves it |
| Same emoji, badge row, and menu as other repositories | Remove them |
| Roadmap, acknowledgements, or FAQ with invented content | Remove the section |
| Folder tree, architecture essay, test count | Move the design rules to `CONTRIBUTING.md`; drop trees and counts, which go stale |
| Closing slogan ("Built with care") | End on the license |
| Claims without a source: "production-ready", "trusted by" | Link the proof or remove it |

Do not swap one tic for another. A README made only of short, clipped sentences also sounds generated. Read it aloud and vary the rhythm where it sounds mechanical.

## Shape per project type

| Type | Preview | The part that matters most |
| :--- | :--- | :--- |
| CLI or TUI | Terminal recording or screenshot | Install per platform, 3-6 real commands, files it touches |
| Web app or site | Screenshot linked to the live site | Live link first, then self-hosting |
| Library | 5-15 lines of code with the result | Supported versions, smallest full example, API link |
| Editor plugin or theme | Screenshots of real files | Snippet for the common plugin manager, defaults, how to change them |
| Mobile app | Two or three screens | Download, supported OS versions, permissions |
| Dataset, model, or paper | Sample rows or a figure | What is included, license, how to reproduce, citation |
| Template or starter | The rendered result | How to start from it and what to change first |
| Collection or monorepo | None needed | Table of contents with one plain line per item |

## Skeleton

A starting point, not a form to fill. Delete what does not apply.

````markdown
<div align="center">

# <emoji> <name>

**<Why someone would want it, in the owner's words if possible.>**

<CI badge> <required version badge> <license badge>

<name> is a <category> that <does what>.

![<what the image shows>](assets/<preview>.png)

</div>

[Live site](<url>) | [Documentation](<url>)

<Optional: why it exists, or how it differs from the tool people already know.>

## Features

- **<Strong phrase about what the reader gets.>** <The concrete fact that proves it.>
- **<...>** <...>
- **<...>** <...>

## Install

Requires <runtime> <version> or later.

```sh
<install command>
```

Check it:

```sh
<name> --version
```

## Use

```sh
<first real command>
```

<What happens, or the output.>

| Command | What it does |
| :--- | :--- |
| `<command>` | <effect> |

## Limits

<What it does not support yet, and what it writes or sends.>

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
<Only if that file exists. Otherwise link the issue tracker.>

## License

[MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.
````
