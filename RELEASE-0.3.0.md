# AnTT Reader 0.3.0

This release preserves the complete 0.2.0 course, including all 69 code-reading questions, 57 meaning-to-code choices and 29 short completions in English and Russian. No exercises, hints or teaching explanations were removed or rewritten.

## Progress

Already completed lessons stay complete across updates. Additional exercises remain available for practice without revoking an earned lesson completion. Answers, notes, review dates, language and reading size are retained.

Returning to the reading path or opening Settings keeps the current lesson and question. Continue resumes the same attempt with its selected option or typed fragment and opened hints. Relaunching the app also resumes the saved question. A completed final course question returns to the path when its finish button is pressed.

Version 2 cleared its bookmark on returning home. If an imported v2 notebook has no bookmark, version 3 finds the furthest core lesson with study activity and resumes its first unanswered question. If that lesson was complete, it opens the following unfinished lesson. Earlier unanswered additions do not force a return to the start. An explicit saved bookmark takes priority over this fallback. The fallback does not invent answers or mark incomplete lessons as completed.

Imports into a fresh notebook restore the saved study position. Imports into a notebook with an existing position preserve the local bookmark and notes while merging completion and answers.

## Install

Install `dist/antt-reader-0.3.0.apk` as an update over the existing installation. The application ID, local WebView origin, progress storage key and release signing certificate are unchanged. The Android version code increases to 3. Uninstalling the app clears its local storage, so retain the installation when updating or import an exported notebook.

## Validation

The progress regression tests check that earlier completed lessons remain complete even when later questions are unanswered, including during optional review. The browser upgrade test runs the actual v2 assets, creates answers and a partial fill attempt, then loads v3 at the same origin. It checks retained progress, continuation through Home and Settings, reload, recovery when v2 cleared its bookmark, and import into a fresh notebook. It also compares all course chapters and exercises with v2.

The full browser suite exercises every question, all hints and both languages, plus touch scrolling and the Inventory. Release checks verify the signed APK's update identity and bundled assets and compare the application contents with the pinned Nix build. Detailed results are in `validation/` in the source archive.

No physical Android device is attached in this environment. Browser upgrade tests establish persistence behavior at a fixed WebView-style origin; they are separate from installing the update on a phone.

The source history starts with a 0.2.0 baseline and records completion preservation, resume behavior and this release in separate commits.
