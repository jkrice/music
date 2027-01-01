# Music Flashcards

A single-file, browser-based flashcard trainer designed for **piano sight-reading and ear training**. It renders standard music notation via `abcjs` and plays back chords, intervals, and cadences directly in the browser with `ABCJS.synth` (plus a Web Audio API fallback).

## Features

* **Topic-Oriented Landing Page:** Quickly launch **Intervals**, **Chords**, or **Cadences** using the top-level selector and a single **Start** button.
* **Independent Sticky Preferences:** Each topic saves its own settings separately in `localStorage` (`musicFlashcardsTopicPrefs_v11`), so switching between topics preserves your keys, octave range, voicings, and playback timers.
* **Common-Practice Piano Engraving:**
  * Defaults to the comfortable sight-reading register (**Octaves 3, 4, and 5**).
  * Automatically applies `8va` / `15ma` / `8vb` / `15mb` markers and switches to the grand staff when notes cross past standard single-staff ledger thresholds.
  * Filters out extreme enharmonic spellings and excludes rare augmented/diminished octaves (`A8` / `d8`) by default.
* **Audio Playback:** Plays cards at true sounding pitch using `ABCJS.synth` (FluidR3_GM soundfont) with a built-in Web Audio API triangle-wave fallback.
* **Auto-Advance & Debug Mode:** Configurable front/back display timers, card limits, and an optional **Debug** toggle to inspect the generated ABC notation directly beneath the staff.

---

## Study Topics

### 1. Intervals
* **Keys (multi-select):** Any combination of major and minor keys (none selected = all keys).
* **Piano Octave:** Defaults to **Octaves 3, 4, 5**; supports the full 88-key range (`A0–C8`).
* **Color / Quality (multi-select):** Defaults to **Diatonic only** (none selected). Options: `perfect`, `major`, `minor`, `augmented`, `diminished`.
* **Rare Octaves Toggle:** `Include rare octaves (A8 / d8)` is **off** by default.

### 2. Chords
* **Keys & Piano Octave:** Independent multi-select keys and octave range (defaults to `3–5`).
* **Chord Types:** `All chord types`, `Triads`, `7th Chords`, `7th Chords (common voicing)`, `7th Chord Extensions`, and `7th Chord Extensions (common voicings)`.
* **Voicing:**
  * `Close position` (with optional **Include inversions** toggle).
  * `Shell (LH + RH)` — root in LH, guide tones in RH (omits 5th).
  * `Drop 2 (LH + RH)` — root + 5th/lower voice in LH, upper guide tones in RH.
  * `Open extensions (LH + RH)` — root + 7th in LH, 3rd/extensions spread in RH.

### 3. Cadences
* **Keys & Piano Octave:** Independent multi-select keys and upper-voice center register (defaults to `3–5`).
* **Progressions (grouped by Common / Genre):**
  * **Common / Classical:** `I–V–I`, `I–V7–I`, `I–IV–I` (Plagal), `I–IV–V–I`, `I–ii–V–I`, `I–IV–V` (Half), `I–V–vi` (Deceptive).
  * **Jazz:** `ii7–V7–Imaj7`, `Imaj7–ii7–V7–Imaj7`, `iiø7–V7–i7` (Minor).
  * **Pop / Rock:** `I–V–vi–IV`, `I–vi–IV–V` (50s), `I–♭VII–IV–I`.
* **Voicing & Voice Leading:** Supports `Close position` (minimal-motion smooth voice leading in the RH), `Shell (LH + RH)`, `Drop 2 (LH + RH)`, and `Open extensions (LH + RH)`.

---

## Usage

1. Open `index.html` in any modern web browser (no build step or server required; an internet connection is used to load `abcjs` and the soundfont from CDN).
2. Select **Intervals**, **Chords**, or **Cadences** to view or adjust that topic's options.
3. Click **Start** to launch the session.

### Keyboard Shortcuts

| Key | Action |
| :--- | :--- |
| `Space` | Show answer |
| `P` | Play card audio |
| `Enter` or `→` | Next card |

---

## Tech Stack & Versioning

* **Rendering & Audio:** [abcjs](https://www.abcjs.net/) `6.4.4` + Web Audio API fallback.
* **Persistence:** Browser `localStorage` (`musicFlashcardsTopicPrefs_v11`).
* **Cache-Busting:** Update `APP_VERSION` at the top of the `<script>` tag in `index.html` (currently `2027-01-01-v16`) when deploying updates so browsers automatically reload the latest version.

---

## Legacy Anki Workflow

Earlier versions included Python generators (`generate_intervals.py` / `generate_intervals_by_key_clef_octave.py`) that exported tab-delimited text files (`all_music_intervals_organized.txt`) for importing into Anki with `key_<Key>`, `treble`/`bass`, and `octave_<N>` tags[cite: 4]. Use the current single-file `index.html` app for interactive practice with live audio, voicings, and cadences.