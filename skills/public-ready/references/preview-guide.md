# Preview guide

How to make the picture at the top of a README when you do not know the project. The usual failure is a correct but dull image: a home page, an empty state, a settings panel, a `--help` screen. The preview has to show the moment the tool becomes useful.

## Contents

- [1. Find the moment](#1-find-the-moment)
- [2. Choose the form](#2-choose-the-form)
- [3. Set the scene](#3-set-the-scene)
- [4. Capture](#4-capture)
- [5. Build the animation](#5-build-the-animation)
- [6. Pick the best, then judge it](#6-pick-the-best-then-judge-it)
- [7. Leave it reproducible](#7-leave-it-reproducible)
- [When it does not work](#when-it-does-not-work)

## 1. Find the moment

Do not capture yet. Learn the product first, from these places, in this order:

1. The tagline and first feature of the README, and the repository description: what is promised?
2. Routes, commands, key bindings, menus, and end-to-end tests: what can really be done? Tests often hold the best scenario and its data.
3. Example, demo, seed, and fixture files: what does realistic content look like?
4. Existing images and the scripts that made them: reuse the script when there is one.

Then run the product and use it for its main job, once, as a new user would.

Write three candidate moments, one line each: `<state before> -> <action> -> <visible result>`. Keep the one that best answers yes to these questions:

- Does it prove the tagline, without a caption?
- Would it look different for another project of the same kind?
- Is the result visible, not only the form that leads to it?
- Can a stranger read it in three seconds?

The three may be stages of one story in a small program. In that case an animation can hold them all, and the still to compare is the strongest stage. Then check the features list: if it names something visible (a color, a state, a mode), the scenario should make it appear.

| Project | Dull | Better |
| :--- | :--- | :--- |
| Theme generator | One theme in the editor | The same code changing through several themes |
| Note app that finds tasks | An empty editor | The written note beside the tasks it produced |
| Bulk delete extension | The toolbar button | A list with several items selected and the count to confirm |
| Session picker | The full list | A few letters typed, and the right session highlighted |
| Simulation | The first frame | The pattern evolving |
| API monitor | The settings page | A new item arriving |

## 2. Choose the form

| What the moment is | Form |
| :--- | :--- |
| One state says it all: a layout, a report, a chart, a rendered document | Screenshot |
| The change is the point: typing, filtering, generating, playing, live updates | Short looping GIF |
| Before and after | Two images side by side, or a two-step GIF |
| Text in, text out | A code block with the real output. Text can be copied, searched, and read by agents |
| Several screens of equal value, such as a mobile app | Two or three screens on one line |
| Longer than about 15 seconds, or sound matters | A strong screenshot that links to the video |

Do not animate because you can. If the first and last frames tell the same story as the animation, use a screenshot. One preview at the top is enough; at most a small table of others further down.

## 3. Set the scene

- **Isolate it.** Use a temporary `HOME`, profile, database, and a free port. The owner's sessions, history, tokens, notes, and window contents must never enter a picture.
- **Never record the owner's real desktop.** Use a headless browser, a virtual display, an emulator, or a recorded pseudo-terminal.
- **Use believable data.** Short, coherent, in the language of the README, with invented people and `example.com` addresses. No `test123`, no lorem ipsum. Fill enough rows to look used, not so many that it is unreadable. Say "sample data" near the image when a reader could take it for real results.
- **Do not fake the product.** Seeding data, choosing a theme, or fixing a random seed is fine. Editing pixels, drawing an interface that does not exist, or showing an unreleased feature is not.
- **Make no real side effects.** No message sent, no purchase, no deletion, no call to a third-party service with the owner's account. Use the project's own demo or offline mode, or a local stand-in. If neither exists, ask.
- **Remove noise.** Close banners, tooltips, debug overlays, and notifications. Hide the mouse pointer unless it explains the action.
- **Tame randomness.** Use the project's seed option. Without one, control the random source only around the draw (in a browser, replace `Math.random` through `addInitScript`, then restore it), or play from the real state instead of forcing it.
- **Size it for the page.** GitHub shows a README about 830 px wide. Text must stay readable there: use a small window (about 1000 to 1200 px wide) with normal or larger text, never a full 1920 px desktop. Capture stills at twice the density.
- **Follow the shape of the product.** For a narrow or square interface, shrink the window until the empty sides are gone, and show it at its natural size: `<img src="assets/demo.gif" alt="..." width="420">`. Keep it under about 600 px high on the page, so that the features are not pushed away.

## 4. Capture

Use what is installed. Ask before installing a tool on the owner's machine, or use a container. These recipes are starting points: read the tool's help when an option fails.

### Terminal program

[VHS](https://github.com/charmbracelet/vhs) plays a script and writes a GIF and stills. It needs `ttyd` and `ffmpeg`, and has a container image.

```text
Output assets/demo.gif
Set Width 1100
Set Height 640
Set FontSize 20
Set TypingSpeed 60ms
Hide
Type "export HOME=$(mktemp -d) && clear"
Enter
Show
Type "mytool search invoices"
Enter
Sleep 2s
Screenshot assets/preview.png
```

`Hide` and `Show` keep preparation out of the recording. Prefer `Wait` over a long `Sleep` when the output takes a variable time. `asciinema` with `agg` is the alternative. With neither, use a code block with real output. For a full-screen program, ask to install one.

### Web app, site, or browser extension

Use Playwright or the browser tool you already have.

- Prefer the production build: development servers add overlays and badges. Start it on a free port, seed it, and wait for a visible element, not for a fixed time. When results appear after chained delays, read the timings in the source. Wait for fonts: `await page.evaluate(() => document.fonts.ready)`.
- For a still: `viewport: { width: 1200, height: 750 }`, `deviceScaleFactor: 2`. Capture the useful element with `locator.screenshot()` when the rest of the page adds nothing.
- For an animation: perform one user action, wait for its result, take one numbered PNG at normal density, repeat. One frame per state looks cleaner and weighs less than a video.
- When the transition itself is the charm (a flip, a drag, a chart growing), add two or three frames of it: pause it with `document.getAnimations()` and set `currentTime`, or record with `recordVideo` and pass the video to the script. Skip in-between moments that look broken, such as a card seen edge-on.
- Set `colorScheme` explicitly. Use `reducedMotion: "reduce"` for stills, so that no transition is caught halfway.
- An extension needs a persistent context with `--load-extension`, and a local test page instead of a signed-in site.

### Desktop program or game

- On Linux, run it on a virtual display the size of its window, so that nothing needs cropping. Force X11: with `WAYLAND_DISPLAY` set, a program can ignore the virtual display and open on the owner's real desktop.
  ```sh
  env -u WAYLAND_DISPLAY SDL_VIDEODRIVER=x11 GDK_BACKEND=x11 QT_QPA_PLATFORM=xcb \
    xvfb-run -a -s "-screen 0 1000x700x24" ./capture.sh
  ```
  In `capture.sh`, where `$DISPLAY` is the virtual one, start the program in the background, wait for its window, then:
  ```sh
  import -window root frame-01.png                                                  # ImageMagick still
  ffmpeg -f x11grab -video_size 1000x700 -framerate 15 -i "$DISPLAY" -t 8 run.mp4    # recording
  ```
- Send input with `xdotool`, the test hooks of the project, or a small XTest helper kept outside the repository. Without a window manager, keys go to the window under the pointer: move the pointer there first.
- For a simulation, pause it and advance step by step if it allows it. Many short frames (about 0.1 s each) are right here.
- Many games and simulations have a seed, demo, or autoplay option: use it.
- With no way to send input, capture a state that the program reaches alone, if it has one.
- On macOS and Windows, capture one window, never the whole screen. If you are not on the right system, do not imitate the picture: ask the owner for it, and say which moment to capture.

### Mobile app

Use an emulator, never the owner's phone. `adb exec-out screencap -p > shot.png` for stills, `adb shell screenrecord` for motion. Set the clock, battery, and network of the status bar with Android's demo mode. Show two or three screens at about 240 px wide, not one screen at full height.

### Editor plugin or theme

Start the editor with an empty configuration that loads only the plugin and what it needs. Open a real, well-known kind of file. For a plugin that changes how something looks, show before and after.

### Library, API, or service

A short code example with its real output is the preview. Add a picture only if the library draws something. For an API, show one request and a shortened real response. For a service with a dashboard, show the dashboard receiving something.

### Model, dataset, or paper

Show an input next to its output, a real failure included if the README discusses limits, or the main figure. Never pick a chart whose numbers are not in the repository.

### Document, template, or font

Render it and convert the page: `pdftoppm -r 150 -png -singlefile file.pdf preview`. Show the page at a size where the layout is clear, with a link to the PDF.

### Hardware

A photo of the real device, taken by the owner, or a schematic from the repository. You cannot capture this: ask.

## 5. Build the animation

Tell one small story: a starting state, two to eight actions, a result. Hold each state for about 1 second, typed characters for about 0.2 to 0.3, and the result for 2. A simulation runs at its own pace, after a first state held for 1 second. The total should stay under about 12 seconds. End on the clearest result, not on a celebration or a dialog that hides it.

```sh
python3 <skill-dir>/scripts/make_gif.py frames/*.png --out assets/demo.gif --hold 1.0 --last 2.0 --width 1000 --sheet /tmp/sheet.png
python3 <skill-dir>/scripts/make_gif.py start.png key1.png:0.3 key2.png:0.3 result.png:2.5 --out assets/demo.gif
python3 <skill-dir>/scripts/make_gif.py recording.mp4 --out assets/demo.gif --fps 10 --width 1000 --sheet /tmp/sheet.png
```

The script needs `ffmpeg`. It reports frames that did not change, the duration, and the weight, and writes a contact sheet.

- **First frame:** it must work alone. It is what people see when animations are off, and in some link previews. Never start on a blank screen or an empty prompt. If the story is about drawing or typing from nothing, start with the first strokes already there.
- **Weight:** aim under 2 MB. To reduce it, remove states, then lower the width, then the frame rate. Do not reduce it until text is blurred.
- **Comfort:** no flashing, no fast full-screen light and dark alternation, no scrolling text that a reader must follow. A GIF cannot be paused everywhere, so everything it shows must also be written in the README.

## 6. Pick the best, then judge it

Take at least three candidates of different moments, not three angles of the same one. Put them side by side and look at them at README size:

```sh
magick montage a.png b.png c.png -tile 3x -geometry 800x+10+10 candidates.png
```

For an animation, look at the contact sheet: you cannot judge a GIF from its first frame. To choose between animations, compare the first, middle, and last frame of each on one row.

Reject an image if any answer is no:

1. Do I understand what the product does with the text covered?
2. Is the smallest text that matters readable? Its size on the page is `text px x displayed width / image width`: aim for 11 px or more. `displayed width` is the `width` you set, or about 830.
3. Does the interface match the current code, version, and commands of the README?
4. Is it free of real names, emails, tokens, home paths, private titles, and other people's content?
5. Is it free of errors, half-loaded parts, cut edges, and wasted space? A canvas or a board may have empty parts; a page should not.
6. Does it still work on both a light and a dark page? If not, add a second version with `<picture>`.

When subagents are allowed, show the candidates to one that does not know the project, without the README, and ask what the product does and which image made it clear. That answer is worth more than your own opinion. Otherwise say that you chose alone.

Existing image: apply the same six questions. Keep it if it passes; "I can make a new one" is not a reason to replace the owner's picture. If a better moment exists, propose both. If it fails and you cannot capture a new one, crop it to the part that matters or keep the best one available, and report the missing moment.

## 7. Leave it reproducible

Pictures go stale faster than text. If the capture took more than one command, commit the script (`scripts/screenshots.sh`, `demo.tape`, or similar) when the owner agrees, with its seed data, and name the command in `CONTRIBUTING.md`. If you cannot ask, leave it uncommitted and give its path in the report. Do not commit raw frames, recordings, or capture tools.

Delete an old image only when nothing else links to it (`git grep -n <file name>`) and the owner agrees. Otherwise leave it and say that it is unused.

If the capture shows a mistake in the product, such as a wrong key in its help, do not hide it or fix the code: report it.

## When it does not work

Stop after two honest attempts per approach. Then use the next one that applies: another capture tool, a still instead of an animation, a code block with real output, the existing image. Report which picture is missing, the moment it should show, and what blocked it. A README without a picture is better than one with a misleading picture.
