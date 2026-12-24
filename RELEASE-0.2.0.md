# AnTT Reader 0.2.0

This update addresses the first learner's feedback. It retains 66 core lessons, three optional proof examples and 61 Inventory entries, in English and Russian. There are now 155 exercises, consisting of the original 69 reading questions, 57 meaning-to-code choices and 29 short completions. Every exercise has three progressive hints. Simple introductions retain a single question.

The explanations now distinguish Γ, the name for a context, from ⊢, the separator before its goal. Questions explicitly identify the requested conclusion. The reference lesson explains `.now` through existing bytes, the reference wrapper and mathematical list operations, with a small comparison table. Russian uses «вью» for access to existing data and «обёртка» for the wrapper. The model lesson introduces a set and its search-tree implementation before discussing membership and the details omitted by a model.

Opening an Inventory dialog fixes the lesson in place while allowing the dialog to scroll. Nested definitions retain that lock. Closing restores the original lesson position. Long code samples remain horizontally scrollable.

## Progress and installation

The APK uses `app.anttreader`, version code 2, with the same release signing certificate as 0.1.0. Install it as an update to keep the existing notebook. Previous answers, notes, encountered terms and review history are preserved. Earlier completed lessons with additional questions become partially complete. The newly added questions remain pending and the old reading question remains answered. Old progress exports are still importable, and importing them does not erase answers to new exercises.

The app supports Android 8.0 and later with a recent Android System WebView. It has no internet permission, account requirement or on-device proof engine. Short completions use explicitly accepted fragments with simple whitespace normalization. They do not accept arbitrary equivalent programs or proofs.

## Validation

- Content validation checked both languages, Inventory references, exercise IDs, choice shapes, hint counts and completion templates.
- Browser traversal answered all 155 questions in each language with empty, wrong and correct submissions. It opened all 930 hints, checked lesson completion only after all its questions, and exercised notes, reviews, Inventory return, import/export, reloads and language switching. No page errors or page-width overflow were recorded at 390 pixels.
- Migration tests retained original answers, attempt counts, notes and due dates, left new questions pending, and confirmed that old imports preserve new answers. Invalid imports left the notebook intact.
- Touch tests covered scrolling within the Inventory, its top and bottom boundaries, the backdrop, nested definitions, horizontal code scrolling and exact restoration of the lesson position. The separate narrow-phone test used 360 pixels, touch input and normal UI motion. Current question, choice, typed fragment and hints survive the applicable modal, reload and language-change paths.
- AnTT accepted 74 complete companion declarations in two modules with `--no-cache`, no holes and no project axioms. It refused a deliberately false equality. These companion checks do not constitute a complete Rattle executable proof for every teaching excerpt.
- APK signature verification and alignment passed. Its package identity, update signing certificate and bundled assets were checked. It contains no native ABI-specific libraries and requests no internet permission.
- The pinned Nix build produced application entries identical to those in the signed APK.

No Android device is attached in this environment, so a native run of 0.2.0 remains outstanding. Browser touch tests do not replace testing an actual Android WebView. The earlier software-emulator failures for 0.1.0 are recorded separately under `previousRelease` in `validation/android-status.json`.

The source archive includes the course, interface, complete companion examples, checks and release reports. Signing credentials and build caches are excluded.
