# AnTT Reader 0.1.0

This first release contains 66 core reading lessons across eleven chapters, three optional proof examples and 61 Inventory entries. All instruction, questions, answer feedback and 207 progressive hints are available in English and Russian. The app uses a read–solve sequence and a few small diagrams and tables. It assumes programming and basic mathematical knowledge.

The course covers assumptions, goals, function application, dependent binders and pairs, Boolean tests, lists, recursive definitions, models, state changes, type and loop invariants, implicit and instance inputs, enclosing module parameters, axioms and the limits of a checked specification. The final questions combine definitions with software contracts and ask what remains unspecified.

The APK has the separate ID `app.anttreader`, version code 1, minimum SDK 26 and target SDK 35. It contains no native ABI-specific libraries. It is signed with the existing Lean Offline release certificate and installs alongside that app. Its content and font are bundled, with no internet permission, account or AI service.

## Completed checks

- The content builder validates both languages, stable lesson IDs, answer shape, hint counts and Inventory references.
- Browser traversal completed all 69 lessons in English and Russian. Each was exercised with an empty answer, a wrong interpretation and the authored correct interpretation. All 414 hint reveals were exercised. The tests also covered Inventory searches and return to the exercise, notes, progress persistence, review, export/import, active language switching, large text and a desktop layout. The browser report recorded no page errors or page-width overflow at a 390-pixel viewport.
- AnTT accepted 51 complete companion declarations with no rejected declarations or holes, using `--no-cache`. No project axioms were enabled. The checker refused a deliberately wrong natural-number equality.
- APK signature verification and alignment checks passed. The package’s assets match the delivered source files, and the permission check confirms no internet permission.
- The pinned Nix build succeeded. The unsigned Nix package has the same application entries and bytes as the signed delivery.

These checks are different kinds of evidence. The prose and authored interpretations require editorial judgment. Companion proof checking does not formally verify the Android application or supply a fresh Rattle executable theorem for each excerpt. The app grades the bundled reading exercises and does not run a general proof checker on student devices.

## Native Android verification

The Android 15 software emulator was unstable in this environment without hardware acceleration. Its system watchdog restarted the framework during startup. Increasing the test device’s hardware timeout multiplier allowed startup, but the system and its WebView remained unresponsive during the attempted smoke test. These were emulator test failures, so they are not counted as passed native checks. The Android 11 fallback did not complete startup during the validation attempt. Neither attempt is counted as a successful native course run. See `validation/android-status.json` for the explicit status.

Consult `validation/android-results.json`, when present, for completed native checks and the device used. Physical-device testing remains outstanding. This record must not be interpreted as successful testing of all supported Android versions.

## Review limits

No independent native-speaker review of the Russian text or classroom learning study has been performed. The course is a first version and does not claim to teach every advanced AnTT construction or every Rattle specification vocabulary. The next useful learning evaluation is independent interpretation of unfamiliar statements after a delay.

The source archive excludes signing credentials, caches and compiler build products. The complete AnTT companions and the browser/native checking scripts are included.
