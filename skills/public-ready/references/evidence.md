# Evidence Behind the README Rules

Collected in December 2026. Studies of popularity are correlations: a good README may follow a good project instead of causing its success. Rules marked "judgment" have no direct study.

## Contents

- [Strong enough to rely on](#strong-enough-to-rely-on)
- [Suggestive](#suggestive)
- [Community opinion](#community-opinion)
- [Judgment](#judgment)
- [Sample of known READMEs](#sample-of-known-readmes)
- [Rules changed from version 1](#rules-changed-from-version-1)

## Strong enough to rely on

| Finding | Source | Rule |
| :--- | :--- | :--- |
| In 393 READMEs, 97% say what the project is and 88.5% how to use it, but only 25.7% say why. | [Prana et al., 2019](https://arxiv.org/abs/1802.06997) | Ask the owner for the "why"; do not invent it |
| In a test with 51 users, the same site rated 58% more usable when concise, 47% when scannable, 27% when objective instead of promotional, 124% with all three. Old (1997), and about websites. | [Morkes and Nielsen, 1997](https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/) | Short, scannable, no marketing tone |
| 1,163 README commits in 400 repositories: installation text changes because it was wrong, the code moved, or it was incomplete. The authors propose requirements, install, verification, use, help. Readers and maintainers rated the template well. | [Gao, Treude and Zahedi, 2025](https://arxiv.org/abs/2312.03250) | Requirements first, then a check that it worked |
| An agent installed 55% of 40 Python projects at least once in ten attempts. One cause of failure: an option needed for the tests was missing from the documentation. | [Milliken, Kang and Yoo, 2024](https://arxiv.org/abs/2412.06294) | Write every required flag; run the commands |
| Context files such as `AGENTS.md` do not generally improve task success and add over 20% cost. Their instructions are followed, but project overviews do not help. | [Gloaguen et al., 2026](https://arxiv.org/abs/2602.11988) | `AGENTS.md` only for rules found nowhere else |

## Suggestive

| Finding | Source | Rule |
| :--- | :--- | :--- |
| In 14,901 Java repositories, a name, usage, install steps, license, code snippets, and image links go with more stars. The most common structures belong to less popular projects. | [Liu, Noei and Lyons, 2022](https://enoei.github.io/papers/liu2022readme.pdf) | Core sections, no copied template |
| In 5,000 repositories, the number of lists and how often the README is updated separate popular projects from others best. | [Wang, Wang and Chen, 2023](https://petertsehsun.github.io/papers/jss_2023_readme.pdf) | Keep it current; lists are fine |
| In 294,941 npm packages, badges with live test or dependency status are mostly reliable signals. In popular packages the benefit seems to turn around 5 badges, and surveyed developers call many badges clutter. | [Trockman et al., 2018](https://www.cs.cmu.edu/~ckaestne/pdf/icse18badges.pdf) | Up to three, each useful before installing (three is judgment) |
| Experts describe "slop" with qualities such as low information density, poor relevance, repetition, and verbosity. Yes/no verdicts are partly subjective. | [Shaib et al., 2026](https://arxiv.org/abs/2509.19163) | Fix content before vocabulary |

## Community opinion

- [GitHub's documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) asks for what, why, how to start, where to get help, and who maintains it. It also generates an outline from headings, so a hand-made menu repeats it.
- [Standard Readme](https://github.com/RichardLitt/standard-readme/blob/main/spec.md) is a stricter layout for libraries.
- [Recruiters can tell](https://slategit.com/blog/recruiters-can-tell-your-github-readme-is-ai-generated) lists an emoji on every heading, generic feature bullets, unexplained badge rows, and empty template sections. It is a company blog without data, but it names the problem well: the text is interchangeable.
- Hacker News threads on [tiring generated READMEs](https://news.ycombinator.com/item?id=48003871) and on [Show HN](https://news.ycombinator.com/item?id=47045804) ask authors to describe the project in their own words.
- [Wikipedia's signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) covers vocabulary, "not just X but Y", and groups of three. It warns that style alone is weak proof, and now lists em dashes as a historical sign. This skill avoids them as house style, not as proof of anything. The page is openly editable and held hidden joke advice when read, so never copy its lists blindly.

- [Splunk's style guide](https://help.splunk.com/en/splunk-style-guide/images/gifs) notes that readers cannot pause a GIF and that motion is hard to describe in alt text, and prefers video over 20 seconds. Hence the short loop, a first frame that works alone, and the facts repeated in text.

## Judgment

The preview guide (three candidate moments, six questions, about 12 seconds, 2 MB, 1 second per state) comes from making and comparing previews, not from a study. GitHub's [10 MB limit](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files) is for attached images; a README should stay far below it.

The swap test, the fresh reader test, the time table, the shapes per project type, and the 60-150 line range come from comparing good READMEs and from use. Change them when they give a worse README.

`llms.txt` was studied for visibility in AI answers on websites, [with no clear effect](https://www.searchenginejournal.com/llms-txt-shows-no-clear-effect-on-ai-citations-based-on-300k-domains/561542/). No study was found for code repositories.

## Sample of known READMEs

Fifteen well-known projects, read on 2026-12-25: ripgrep, uv, ruff, fzf, bat, lazygit, glow, zoxide, just, llm, excalidraw, tldraw, tokyonight.nvim, which-key.nvim, render-markdown.nvim.

- 13 of 15 have no emoji in any heading. The other two share one author.
- 14 of 15 show at least one image that is not a badge.
- Length runs from 140 to over 6,000 lines, so length alone says little.

This is a hand-picked sample, not a study.

## Rules changed from version 1

Version 1 required an emoji on each heading, a row of large badges with the stack, a centered menu, bullets shaped as `**2-3 word hook** - description`, and 100-160 lines. It produced the same page for every project, which is what readers now associate with unchecked generated text. Those requirements are gone. Since 2.1.0 the owner asks for one emoji in the title, one line of small badges and a centered header, as identity and quick facts. Since 2.2.0 the owner also asks for a README that sells: three or four features opening with a strong phrase, and a moving demo when there is one. Since 3.0.0 the owner asks for the sharper, more commercial tone of version 1: a short storefront, one-line features without any technique, and the details in `docs/`. The page template of version 1 did not come back. These are preferences, not findings. The studies favor an objective tone, so the energy goes into the headline and hooks, and every line must stay true.

The headline method (several drafts, "Now you can ...", and the three questions) is adapted from the `copywriting` skill of [marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT, Corey Haines).
