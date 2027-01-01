# Mobile

For apps that are installed on a phone or a tablet, new or existing. A website that has to look right on a phone is `interface.md`.

An app is expensive to undo: the platform, the accounts and the identifier in the stores are chosen on the first day. And it is easy to write a complete one that nobody has ever started. So first comes what can be run here, then the decisions, then a small app on a real phone.

## 1. What can be run here

Find out before you write the spec, and put it at the top: it decides what you will be able to check.

| Look for | Without it |
|---|---|
| Node, and which version | No Expo or React Native |
| Android SDK, or a phone with USB debugging | Android cannot be tried here |
| A Mac with Xcode | iOS is built in the cloud, and installing that build on an iPhone needs a paid Apple Developer account. Expo Go does not |
| An iPhone and an Android phone at hand | Simulators do not show everything |

If nothing can run, say what to install and stop at the spec. Do not write the app blind.

## 2. Decisions for the developer

Ask in one round, each with the answer you recommend, and leave out what the project already answers:

- **Does it have to be an app?** Often a web app is enough. Added to the home screen, it can send push messages, on an iPhone too, and work without a connection. An app is needed for the stores, for widgets and for work in the background. Apple rejects apps that are a repackaged website.
- **Which platforms,** and which one first.
- **Who signs in and how.** If people create accounts in the app, they must be able to delete them there too.
- **Which server it talks to.** An existing one, with its rules, or a new one, which is a second project.
- **What is sold.** Digital content usually has to go through the store's own payments. Physical goods, and services used outside the app such as a table or a room, have to be charged in another way. Read the rule in force before you decide.
- **What works without a connection,** and what happens to a change made offline.
- **The business rules:** hours, limits, prices, cancellations. An invented one looks finished, so nobody notices it.

## 3. The route

| Project | Route |
|---|---|
| It already has a framework: Flutter, React Native, Kotlin, Swift, .NET MAUI | Keep it, with its official documentation |
| New, for iOS and Android | Expo with React Native |
| New, for one platform, or deep into the system: widgets, watch, background audio | Native: Swift or Kotlin |

**Expo**
- Read the SDK version in `package.json`, and the documentation of that version. It changes several times a year, and what you remember is probably from another one.
- Start with `npx create-expo-app@latest`, not with files written by hand. Add libraries with `npx expo install`, which picks the compatible version.
- Expo Go is for a first look. On an iPhone it is the way to start with no Mac and no paid Apple account, if the version in the App Store supports the SDK of the project: check it, because it sometimes lags behind. An app that will be published uses a development build.
- The official plugin helps if the project already uses Expo: `claude plugin install expo@claude-plugins-official --scope local`. It adds a noticeable cost to every session, so only in this project.

**Android native**
- `android docs search <topic>` searches the official documentation, and `android skills add <skill> --project=.` adds one skill. One or two, never the whole collection. Both need the [Android CLI](https://developer.android.com/tools/agents/android-cli). With `--no-metrics` it sends no usage data.

**iOS native**
- Xcode has its own connection for agents, `xcrun mcpbridge`, which the developer allows in Xcode's Intelligence settings. See [Apple's guide](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode). We have not been able to review its permissions: ask them to read them before turning it on.

Building in the cloud, starting a remote simulator and sending to a store cost money or are public. Each one needs its own yes.

## 4. Design

The same `DESIGN.md` as in `interface.md`, step 2, plus how people move between screens. Each platform keeps its habits: the back gesture on Android, the tab bar on iOS.

For mockups, `/design`, with the same conditions as in `interface.md`. [Sleek](https://github.com/sleekdotdesign/agent-skills) also draws screens, but it needs an account, continued use is paid, and the description leaves the computer. Offer it only if they ask for more than `/design` gives.

## 5. The first slice

One screen that opens on a real phone and reads something true from the server. Only then the rest, one complete path at a time. It proves the tools, the network, the identifier and the signing, which is where projects get stuck.

What the stores ask for changes the design, so it goes in the spec from the start:

- deleting the account inside the app. Google also asks for a web address to do it without the app
- use without an account, when the account adds nothing
- a demo account for the reviewer
- on Android, a minimum target version that goes up every year: [the one in force](https://developer.android.com/google/play/requirements/target-sdk)
- the privacy forms, which must match what the app and its libraries really send
- the app's identifier, which cannot be changed after publishing

## 6. Check

On each platform, running. If only one could be tried, say so in the first line.

- **Edges:** nothing under the notch, the camera or the system bar. Recent versions of Android always draw the app from edge to edge.
- **Large text:** the system's largest size, with nothing cut off.
- **Touch:** controls of 44 × 44 points on iOS and 48 × 48 dp on Android.
- **Screen reader:** one complete path with VoiceOver or TalkBack.
- **Keyboard:** it does not cover the field or the button.
- **Bad moments:** no connection, a slow one, a permission refused, a call in the middle, returning after an hour.
- **The release build,** not only the development one. Some failures only appear there.

## Common mistakes

- A whole app and its server in one go, never started.
- Versions of packages written from memory.
- Rules, prices and data invented so that the screens look full.
- Testing only on the newest and largest phone.

---
Sources: [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) 3.1, 4.2 and 5.1.1, Google Play on [deleting accounts](https://support.google.com/googleplay/android-developer/answer/13327111), [accessibility on Apple platforms](https://developer.apple.com/design/human-interface-guidelines/accessibility) and [on Android](https://developer.android.com/guide/topics/ui/accessibility/apps), [edge to edge](https://developer.android.com/develop/ui/views/layout/edge-to-edge), WebKit on [push messages for web apps](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/), and Expo on [what needs a paid Apple account](https://expo.dev/blog/apple-developer-program-explained-free-vs-paid), [libraries](https://docs.expo.dev/workflow/using-libraries/) and [safe areas](https://docs.expo.dev/develop/user-interface/safe-areas/). Our own wording. Reviewed on 2026-12-31.
