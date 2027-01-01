---
name: start
description: Plans, builds and checks development work with the protocols that fit it. Use before changing code: to add or change a feature, even a small one such as one endpoint or one field, to start a web or phone app or a project, to design or redesign a screen, to fix a bug or a slow or overloaded app, or to touch money, personal data, permissions or migrations. Also for a security review, a site that search engines do not show, a technical decision that is costly to undo, choosing a development tool, cutting token usage, organizing long or parallel work, preparing a repo for Claude Code, or handing work to another session. Not for an obvious edit in one place (a text, a color, a typo), questions that only need an answer, or work that is not software.
allowed-tools: Read(~/.claude/plugins/cache/universal-ai-development-kit/**)
argument-hint: "[what you want to build, fix or decide]"
---

# Start

Get the developer a better result than working without a method: understand the task, load only the protocols that improve it, do the work, and show that it works.

What the developer says and the project's own CLAUDE.md win over this kit. Reply in the developer's language.

## 1. Choose

Read [catalog.md](catalog.md) and the part of the project that the request touches. Then size the task by what it really changes, not only by the words of the request:

| Size | How to recognize it | Protocols | Before the first edit |
|---|---|---|---|
| Trivial | An obvious change in one place | None. Ignore the rest of this file | One sentence: what you will change and where |
| Small | One function or file, low risk. Also a bug with a clear cause that is fixed in one place and brings back what was intended, even if it touches money or permissions | None, unless `debug` or a module of `security` applies | Say what you are going to do |
| Medium | A new feature, or several files | Every one that applies | A short spec, and say what you are going to do |
| Large | Several components, an app that fails or slows down under load, or a change to how money, personal data or permissions work, or to the shape of stored data | Every one that applies | A spec, and say what you are going to do. Then end your turn and wait for the developer's yes |
| Review | They want a diagnosis, not a change: security, search engines, token usage | The one for that topic | Say what you will look at. Change nothing until they choose from the report |
| Decision | They are choosing, not building yet | None, or `tools` if they are choosing a tool. Recommend one option and say what would change your mind. If any of the options would be costly to undo, the answer ends with a line that offers `council`, even when you are sure | Nothing |

When they ask for a fix and it is small, fix it. Data that the bug already saved wrong is a separate decision: say how to recognize it, and ask.

Pick every protocol that improves this result and none that does not apply, because irrelevant text makes the work worse. When a protocol is a folder, pick only the modules you need. If nothing in the catalog covers the need, say so and work without it. Read your picks before you write the spec or any code.

The line that ends a decision, which only starts something if the developer says yes:

> **Council:** before you decide, five independent opinions and an anonymous review. It costs six subagents and several minutes. Do you want it?

As you open the protocols, tell the developer in one short sentence what you chose: "Medium task: flow (build) and security (inputs), without interface." If you picked none, say that instead.

## 2. Prepare the context

Spend most of your reading on the project, not on the kit. You are ready to write code when you know:

- what has to change and what depends on it
- the conventions and tests the change must respect
- how the libraries involved behave in the versions this project uses, from their documentation
- what counts as done, and which command or observation proves it

Ask about decisions that you cannot settle yourself and that would change the result. Put independent questions together, each with the answer you recommend, and follow up when an answer opens a new decision. Hand long searches to a subagent that returns a summary.

The spec goes in `docs/specs/` or wherever the project keeps them: decisions that need the developer, first; then goal, scope and what stays out, constraints, other decisions with their reasons, risks, how each requirement will be checked, and the protocols in use. In plan mode, the plan is the spec.

## 3. Say what you are going to do

Right before the first change, whatever the size, tell the developer in one short sentence what you will change, and in another the choices you made for them: "I will add `GET /invoices` in `api.py`, test first. Same access as `/orders`, amounts in cents." If you have not said the size and the protocols yet, say them first, as a message of its own. Then make the change without waiting for an answer, unless a protocol you chose asks for a yes first, as `interface` does before a new look.

Keep each message this short. Between tool calls, a longer one reaches the developer cut down to a summary.

In a large task, the message that presents the spec opens with these lines, and your turn ends there:

> **Size:** large, because it changes stored data and who may edit it.
> **Using:** flow (define, build) and security (access). **Not using:** scalability, because there is no load problem.
> **Plan:** with your yes, the migration and its test first, then the page. At the end, a subagent reviews the result.
> **Decided:** old records stay as they are.

## 4. Do the work

Follow the spec. If it turns out to be wrong, say so and correct it before you continue. If the task grows or changes, size it again and load what is missing.

## 5. Check and report

Check the finished work once against the spec, by running it. Report the commands, what they printed, and what you could not test. Say what ended up different from what you announced. The last line repeats the size, the protocols used and what you left out, so that it is all in one place.

## During the whole session

- **One start serves the whole session.** When a new request arrives, size it again with the table in step 1, and read only the protocols that it needs and you have not read yet. Do not open this file or the catalog again. Keep to what you have already decided with the developer. If a request collides with one of those decisions, say so before you change anything and ask which one wins.
- **After compaction** this file comes back but the protocols do not. Read again the ones named in the spec before you continue.
- **Native features first.** When Claude Code already does a step, use it and add only what is missing.
- **External tools** are not installed, enabled or run without the developer's yes. Say what the tool does, what it installs or sends out and what it costs, and give a command that affects only this project.
- **Other methodologies**, such as superpowers, agent-skills or ECC, may be active. Say so once, let them run their steps and add only what they do not cover.
