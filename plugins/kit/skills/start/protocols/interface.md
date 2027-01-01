# Interface

For screens that people see in a browser or in a desktop window: new ones, or existing ones that look improvised. Skip it for a text or a color, and for native phone apps, which have `mobile.md`.

The look belongs to the developer. What this protocol adds is a direction agreed before building, a screen that still does everything it did, and a check made by looking at it.

## 1. Look before you design

- **Open the screen** at phone and computer width, with real data and with awkward data: nothing, one row, two hundred rows, a very long name.
- **Write down what it does today:** each action, field, accepted value, message and shortcut. That list goes in the spec, and you check it again at the end. Whatever would stop working is a decision for the developer, not a detail of the design.
- **Look at whose data it shows,** such as customers' names, and who can open the page. If anyone can, ask the developer whether it should stay visible before you give it more room.
- **Look for a design system:** a `DESIGN.md`, theme variables, a component library. If there is one, follow it and go to step 3. No design plugin either: it would bring a second taste.
- **Say what already works.** If the screen is fine, fix only what is wrong. A redesign is not the default answer to "improve it".

## 2. Agree on a direction

Start with the main task: what people come to do here, and how the new screen makes it shorter, such as repeating the last order instead of searching for each product again. A direction that only changes the look is half a direction.

Then the look, taken from the product: who uses it, where, how often and in what hurry. A tool open all day and a page seen once need different things. Write it in `DESIGN.md`, in this order, with only the sections that decide something:

| Section | What it settles |
|---|---|
| Overview | Who it is for, the main task and its steps, and how it should feel |
| Colors | Four to six, each with its job, and which text goes on which background |
| Typography | One or two families, the sizes, and where each one goes |
| Layout | Widths, spacing, and what comes first on a phone |
| Motion | What moves, for how long, and what happens with reduced motion |
| Voice & Content Strategy | Tone, names of things, texts for empty, loading and error |
| Components | Buttons, fields and lists, with focus, error and disabled |
| Do's and Don'ts | The patterns this product avoids, by name. "Not generic" only swaps one default look for another |

Compare it with the request, point by point. Then send it to the developer with what will change on the screen, and wait for their yes. If they do not know what they want, offer two or three directions with a different structure, not three palettes.

In that same message, offer one tool if it fits, so that they answer once:

| Situation | Tool |
|---|---|
| New screens | `claude plugin install frontend-design@claude-plugins-official --scope local` |
| A screen that exists and looks generic | [unslop](https://github.com/heydamir/unslop). Check its colors afterwards: one of its greens has too little contrast for text |
| A public page where the design decides, and they accept a cost several times higher | [impeccable](https://github.com/pbakaus/impeccable). Its `critique` and `polish` also work on a page that exists. Say first that it installs three hooks and downloads a program the first time |
| A desktop app: WPF, WinUI, Avalonia, JavaFX, PySide | The main skill of [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), which needs Python |
| Mockups to choose from before any code | `/design`, built in. It needs a paid plan and leaves the mockups on a private page of claude.ai. Without it, one HTML file with the proposals |
| Charts | `/dataviz`, built in |

One design plugin at a time: they contradict each other. Without any of them, this protocol is enough. The commands are at the end.

## 3. Build

- Change how it looks, not what it does. Same requests, same data, same accepted values, unless the developer agreed to something else.
- Real content. A missing testimonial, figure or photo stays out and goes on a list for the developer. It is never invented.
- Every state exists: empty, loading, error, long text, focus, disabled.
- For a transition, [transitions.dev](https://transitions.dev) has ready recipes. They cover the motion, not the focus or the screen reader.

## 4. Check it by looking

Take screenshots at **320, 768 and 1280 pixels wide**, and look at them. The phone one is never skipped: it is the one that breaks most and the one most often left out.

- **With what you have:** the Browser pane of the desktop app, `claude --chrome`, or `/verify`.
- **Without them:** any installed browser of the Chrome family can take a screenshot from the command line. Look also for Edge, Brave or Vivaldi, and in the user's own folder, not only in the usual ones. Give it a time limit, because it can hang. If you do not find one, ask where it is.
- **A trap:** with `--headless --window-size=320,…` the image is 320 pixels wide, but the page is laid out at about 500, so it shows a screen that no phone has. Load the page inside a frame of the real width, `<iframe src="/" style="width:320px;height:800px">`, on the same local server.
- **For tests that will be repeated,** or for Safari's engine: Playwright, as tests of the project, with the developer's yes.

If nothing here can open a page, say so in the first line of the report, with the widths and states that the developer has to look at. "The code looks right" is not a check.

| Check | It passes when |
|---|---|
| Width | At 320, `document.documentElement.scrollWidth` is not larger than `innerWidth`. Text at 200 % loses nothing |
| Text contrast | 4.5 to 1, or 3 to 1 for large text. Calculate it for each pair of colors, in light and dark. Do not judge it by eye |
| Controls and states | 3 to 1 against what surrounds them |
| Keyboard | Everything can be reached and used, in a logical order, and the focus is always visible |
| Targets | 24 × 24 pixels at least. For a thumb, better 44 |
| Motion | Nothing essential is lost with `prefers-reduced-motion`. What moves by itself for more than five seconds can be paused |
| Screen reader | Every control has a name, and results and errors are announced |
| What it did before | Each line of the list in step 1, tried again |

Two rounds of corrections at most. Then show the screenshots: the developer has the last word on the look.

## Common mistakes

- Rewriting the page and finding out later that something it did is gone.
- Showing only the full, happy screen.
- Copying the look of a known brand. [The examples](https://github.com/VoltAgent/awesome-design-md) of `DESIGN.md` are useful for the format.

## Commands

Each one installs the version that was reviewed, for this project only:

- **unslop:** `claude plugin marketplace add heydamir/unslop#86c7e48a902b3ebab404a79489efdf16ae068773 --scope local`, then `claude plugin install unslop@heydamir --scope local`
- **impeccable:** `claude plugin marketplace add pbakaus/impeccable#98b3a9d307d5e2477bac5fba66b557c8728bf3ad --scope local`, then `claude plugin install impeccable@impeccable --scope local`
- **ui-ux-pro-max:** `npx skills add nextlevelbuilder/ui-ux-pro-max-skill@c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6 --skill ui-ux-pro-max -a claude-code`

---
Format of `DESIGN.md` from [Google Labs](https://github.com/google-labs-code/design.md) (Apache-2.0, still alpha). With Node, `npx @google/design.md lint DESIGN.md` checks its structure and its contrast. Thresholds from [WCAG 2.2](https://www.w3.org/TR/WCAG22/), level AA, except 44 pixels, which is Apple's usual size for a control. Judging the screen first and leaving it alone if it is fine is an idea from unslop, by Damir Sokolovsky (CC BY 4.0). Reviewed on 2026-12-31.
