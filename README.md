# AnTT Reader 0.3.1

An offline Android course in English and Russian for people who know some mathematics and programming. The goal is to read AnTT assumptions, conclusions and software invariants independently.

This release has 66 core reading lessons, three optional proof examples, 61 Inventory entries and three progressive hints per exercise. Every lesson presents an explanation and a source excerpt before its questions. There are 155 exercises, including 57 meaning-to-code choices and 29 small completions, with three progressive hints for every exercise. Trivial introductions retain one question. Wrong interpretations receive specific feedback. The core path includes function application, binders, implication, witnesses, lists, recursive definitions, state changes, surrounding assumptions and specification review.

The app includes small diagrams, short explanatory tables, notes in the learner’s own words, review scheduling, language switching and progress export/import. It has no internet permission or account requirement. The APK contains all course content and its font. It does not include a live AnTT or Rattle engine and does not claim to verify arbitrary projects on the device.

## Try the app

After building locally, the signed APK is [dist/antt-reader-0.3.1.apk](dist/antt-reader-0.3.1.apk). It installs alongside Lean Offline under the separate application ID `app.anttreader`. It supports Android 8.0 and later with a reasonably recent Android System WebView. This release uses the existing Lean Offline signing certificate.

The course is an early version. It does not claim to teach the full cubical theory, advanced concurrency specifications, separation logic or all of Rattle’s library vocabulary. Hints are always available, including at the final reading checkpoint. Independent reading is encouraged rather than enforced with a lockout.

## Source layout

| Directory | Purpose |
|---|---|
| `content/` | Bilingual lessons, Inventory entries, interface translations and content validation |
| `web/` | Shared offline interface, generated course JSON and font |
| `android/` | Small Java WebView host and application resources |
| `examples/` | Complete AnTT companions to the teaching excerpts |
| `tests/` | End-to-end browser and Android checks |
| `tools/` | Content checking, APK building and release checks |
| `validation/` | Generated reports and screenshots, excluded from Git |
| `dist/` | Generated APK and archives, excluded from Git |

The app and course are original work. Imported app and course licensing is retained in [LICENSE-APACHE-2.0.txt](LICENSE-APACHE-2.0.txt) and [NOTICE.md](NOTICE.md); the repository’s initial MIT [LICENSE](LICENSE) is preserved. AnTT and Rattle syntax and examples follow the repository documentation and retain upstream attribution in [NOTICE.md](NOTICE.md). The application uses no lean4game client code or Lean runtime. The learning pattern draws on Lean Offline.

## Build

With the pinned Nix inputs, on x86-64 Linux, run the following from this directory.

```sh
nix build path:.
```

Use the explicit `path:.` form to load the local source directly. This also works with Git SHA-256 checkouts on Nix versions whose Git backend cannot read that object format.

The result contains `result/antt-reader-0.3.1-unsigned.apk`. Nix fetches the pinned Android SDK, JDK and build tools. AnTT and Rattle are not required to build the app. Signing credentials are kept outside the repository and Nix store.

The direct builder also accepts an Android SDK, JDK 17, and executable `aapt2` through arguments or environment variables. It compiles Java and uses Android’s D8, AAPT2, zipalign and apksigner, without Gradle or Maven dependencies.

```sh
python3 content/build.py
python3 tools/build-apk.py --sdk /path/to/android-sdk --jdk /path/to/jdk17 --aapt2 /path/to/aapt2 --unsigned
python3 tools/build-apk.py --sdk /path/to/android-sdk --jdk /path/to/jdk17 --aapt2 /path/to/aapt2 --signing /private/signing.properties --keystore /private/reader.jks
```

By default, the signed builder reads `~/leanapp-signing/signing.properties`; its keystore is `~/leanapp-signing/leanoffline.jks`. Keep this directory private and outside the checkout. `ANTT_SIGNING_PROPERTIES` or `--signing` selects another properties file. Neither file is part of this repository.

The private signing properties file needs `storeFile`, `storePassword`, `keyAlias` and `keyPassword`. The builder uses a sibling keystore with the configured filename unless `--keystore` is provided. Passwords are passed through private temporary files and are never printed.

## Add a language

Add its locale code to `LOCALES` in `content/build.py`. Supply that locale in every `T` mapping using a keyword such as `de="..."` and add a matching interface dictionary in `content/ui.py`. The runtime lists languages from the generated bundle. The content builder checks that localized strings have exactly the expected locales, that UI keys match, and that every lesson’s Inventory references exist. Keep source excerpts identical across languages. Translate prose and review terminology in context.

Adding languages does not require changing the Java host or the question logic. Review typography and expansion on a small screen before release. English and Russian were authored together for this release. Learner feedback has informed both language versions. No independent classroom study has been performed.

## Check examples

Checking the companions is optional and separate from building the APK. Use the upstream Rattle checkout named in NOTICE.md, which contains an `antt/` directory with the compiler sources and libraries. Build AnTT there if it is not already built. Set `ANTT_SOURCE` to that `antt/` directory, then run the following from this repository.

```sh
python3 tools/check-examples.py --antt-source /path/to/rattle/antt
```

The script creates an isolated project, checks the complete companion definitions without cached verdicts, and requires refusal of a deliberately wrong equality. The teaching UI also contains excerpts, goal displays, and intentionally weak contract variants. They are not presented as complete standalone source files. Checking the companions does not prove the correctness of the Android app itself or establish a fresh full Rattle executable theorem for every quoted contract.

## Interface tests

Install `playwright-core` in a development environment and provide its module path and a Chromium binary if they differ from the defaults in the test script. Serve `web/` as static files.

```sh
python3 -m http.server 8791 --bind 127.0.0.1 --directory web
PLAYWRIGHT_MODULE=/path/to/playwright-core/index.mjs node tests/browser.mjs
```

Run the browser test from this repository’s root, since its reports are written into `validation/`. `READER_URL` overrides the static server address. The tests traverse every question in English and Russian with empty, wrong and correct submissions, all hints, Inventory lookups, notes, progress persistence, review, import/export, active language changes and a desktop layout. They also cover old notebook migration and touch scrolling at Inventory boundaries and through nested definitions. `tests/modal.mjs` adds touch regressions at a 360-pixel viewport with normal UI motion, including horizontal code scrolling and exact lesson-position restoration. `CHROMIUM` can override the browser executable.

An Android emulator test installs the signed APK, opens its actual WebView, and exercises the native application. See `tests/android.mjs` and the release report for the exact scope. Emulator validation is separate from testing a physical phone.

## Progress and privacy

Progress is stored in local WebView storage, including completed lessons, attempts, hint use, review dates, notes and encountered terms. Export produces a versioned JSON file. Import validates known lesson and question IDs and merges answered questions while preserving existing notes. Updates preserve earned lesson completions, earlier answers, notes and the saved lesson and question. New learners complete all questions in a lesson. Additional questions never revoke an already earned lesson completion. Returning home or opening Settings keeps the study bookmark. Continue resumes that question, including its typed fragment and hints. When importing v2 progress whose bookmark was cleared by its Home screen, v3 resumes at the furthest studied core lesson, or the next lesson if that one was complete. Old exports remain importable. Starting a fresh notebook requires confirmation. A failed import leaves the existing notebook intact.

Review timing is a simple learning aid. It does not certify mastery. The app schedules an earlier review after hints or an incorrect attempt, and later reviews after independent successes. No telemetry is sent.

## Add an exercise

The original reading question lives with its lesson in `content/build.py` or `content/recursive.py`. `content/revisions.py` applies learner feedback. `content/exercises.py` adds curated meaning-to-code choices and short completions. Its helpers keep questions, feedback and hints together. Completed answers have stable IDs within a lesson, so preserve those IDs across releases.

A completion has exactly one `___` marker and an explicit accepted-fragment list. Grading trims whitespace at the ends and collapses horizontal spaces. It preserves case, Unicode symbols and required token boundaries. It does not treat different mathematical expressions as equivalent. Use completion tasks only where the requested fragment is unambiguous. Provide a symbol palette when the answer requires unfamiliar Unicode input. No AnTT or Rattle installation is needed on the device.

## Upgrade regression checks

`node tests/progress.mjs` checks completion preservation and legacy bookmark recovery without a browser. `tests/upgrade.mjs` loads the actual released 0.2.0 assets at the same browser origin, makes progress using that interface, then switches to the new assets. It checks both explicit bookmarks and the bookmark that v2 cleared on returning home, as well as export/import into a fresh notebook. It also compares lesson and exercise identities, source excerpts and answers with v2, allowing editorial changes to choice prompts and hints. Both choice directions and every completion must remain intact.

Run browser scripts from the repository root with `READER_URL` pointing to the local static server. The upgrade test needs the previous APK at `dist/antt-reader-0.2.0.apk`, or its path in `V2_APK`. Browser migration checks do not replace installing the APK on Android.

## Validate a local APK

`python3 tools/check-apk.py` checks the signed APK, its bundled assets and its manifest. Set `ANDROID_HOME`, `JAVA_HOME` and `AAPT2` if your tool locations differ. `PREVIOUS_APK=/path/to/older.apk` also checks that its signing certificate matches the earlier release, without copying the older APK into this checkout. Generated APKs, reports and source archives stay under the ignored `dist/` and `validation/` directories.
