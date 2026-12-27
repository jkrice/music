import random

# Output file path
OUTPUT_FILE = "all_music_intervals_organized.txt"

# Parent deck name (Key -> Clef -> Octave subdecks are nested underneath)
PARENT_DECK = "Music Intervals"

# Configuration: adjust as needed
MIN_MIDI = 21   # A0 (lowest key on standard 88-key piano)
MAX_MIDI = 108  # C8 (highest key on standard 88-key piano)
INCLUDE_HARMONIC = True
INCLUDE_MELODIC_ASC = True
INCLUDE_MELODIC_DESC = True
SHUFFLE_CARDS = True

# 12 major keys and their ABC key signature accidental offsets
# Format: KeyName: {letter: accidental_semitones}
MAJOR_KEYS = {
    "C":  {},
    "G":  {"F": 1},
    "D":  {"F": 1, "C": 1},
    "A":  {"F": 1, "C": 1, "G": 1},
    "E":  {"F": 1, "C": 1, "G": 1, "D": 1},
    "B":  {"F": 1, "C": 1, "G": 1, "D": 1, "A": 1},
    "F":  {"B": -1},
    "Bb": {"B": -1, "E": -1},
    "Eb": {"B": -1, "E": -1, "A": -1},
    "Ab": {"B": -1, "E": -1, "A": -1, "D": -1},
    "Db": {"B": -1, "E": -1, "A": -1, "D": -1, "G": -1},
    "Gb": {"B": -1, "E": -1, "A": -1, "D": -1, "G": -1, "C": -1},
}

# Standard intervals:
# (display_name, tag_name, full_name, semitones, diatonic_steps, quality_tag, extra_tags)
INTERVALS = [
    ("P1", "perf1", "Perfect unison", 0, 0, "perfect", []),
    ("m2", "min2",  "Minor 2nd", 1, 1, "minor", []),
    ("M2", "maj2",  "Major 2nd", 2, 1, "major", []),
    ("m3", "min3",  "Minor 3rd", 3, 2, "minor", []),
    ("M3", "maj3",  "Major 3rd", 4, 2, "major", []),
    ("P4", "perf4", "Perfect 4th", 5, 3, "perfect", []),
    ("A4", "aug4",  "Augmented 4th (Tritone)", 6, 3, "augmented", ["tritone"]),
    ("d5", "dim5",  "Diminished 5th (Tritone)", 6, 4, "diminished", ["tritone"]),
    ("P5", "perf5", "Perfect 5th", 7, 4, "perfect", ["maj5"]),
    ("m6", "min6",  "Minor 6th", 8, 5, "minor", []),
    ("M6", "maj6",  "Major 6th", 9, 5, "major", []),
    ("m7", "min7",  "Minor 7th", 10, 6, "minor", []),
    ("M7", "maj7",  "Major 7th", 11, 6, "major", []),
    ("P8", "perf8", "Perfect octave", 12, 7, "perfect", []),
]

LETTERS = ["C", "D", "E", "F", "G", "A", "B"]
NATURAL_SEMITONES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ACC_TO_ABC = {-2: "__", -1: "_", 0: "=", 1: "^", 2: "^^"}
ACC_TO_TEXT = {-2: "𝄫", -1: "♭", 0: "", 1: "♯", 2: "𝄪"}


def midi_to_note_info(letter_idx, octave, key_accs):
    """Return (midi_pitch, letter, acc_offset) for a diatonic note in the given key."""
    letter = LETTERS[letter_idx % 7]
    acc = key_accs.get(letter, 0)
    midi = (octave + 1) * 12 + NATURAL_SEMITONES[letter] + acc
    return midi, letter, acc


def format_abc_pitch(letter, acc, octave, key_accs):
    """Format a pitch in ABC notation relative to the current key signature."""
    key_acc = key_accs.get(letter, 0)
    acc_str = ACC_TO_ABC[acc] if acc != key_acc else ""

    if octave <= 4:
        base = letter.upper() + ("," * (4 - octave))
    else:
        base = letter.lower() + ("'" * (octave - 5))
    return acc_str + base


def format_note_name(letter, acc, octave):
    """Format a human-readable note name (e.g., C♯4, B♭3)."""
    return f"{letter}{ACC_TO_TEXT[acc]}{octave}"


def build_abc(key_name, n1_abc, n2_abc, is_bass, mode):
    """Build the single-line ABC string using <br> separators."""
    if mode == "harmonic":
        unit_len = "L:1/1"
        music = f"[{n1_abc}{n2_abc}]|"
        rest = "z|"
        staff_width = 180
    else:
        # Half notes (L:1/2) fit both melodic notes into a single measure;
        # z2 gives the resting voice the exact same 1-measure duration.
        unit_len = "L:1/2"
        music = f"{n1_abc}{n2_abc}|"
        rest = "z2|"
        staff_width = 220

    if is_bass:
        v1 = rest
        v2 = music
    else:
        v1 = music
        v2 = rest

    return (
        f'<pre class="abc">'
        f'X:1<br>'
        f'%%staffwidth {staff_width}<br>'
        f'%%stretchlast 0<br>'
        f'M:none<br>'
        f'{unit_len}<br>'
        f'K:{key_name}<br>'
        f'V:1 clef=treble<br>'
        f'{v1}<br>'
        f'V:2 clef=bass<br>'
        f'{v2}'
        f'</pre>'
    )


def format_tags(tag_name, quality_tag, extra_tags, mode_tags, clef_tag, key_name, octave):
    """Assemble a clean space-separated Anki tag string."""
    tags = ["music_intervals", tag_name, quality_tag]
    tags.extend(extra_tags)
    tags.extend(mode_tags)
    tags.extend([clef_tag, f"key_{key_name.lower()}", f"octave_{octave}"])
    return " ".join(tags)


def generate_cards():
    cards = []

    for key_name, key_accs in MAJOR_KEYS.items():
        for octave in range(0, 9):
            for letter_idx in range(7):
                m1, l1, acc1 = midi_to_note_info(letter_idx, octave, key_accs)
                if not (MIN_MIDI <= m1 <= MAX_MIDI):
                    continue

                is_bass = m1 < 60
                clef_label = "Bass Clef" if is_bass else "Treble Clef"
                clef_tag = "bass" if is_bass else "treble"

                # Subdeck hierarchy: Parent -> Key -> Clef -> Octave (based on lower note)
                deck_name = f"{PARENT_DECK}::Key of {key_name}::{clef_label}::Octave {octave}"

                for display_name, tag_name, full_name, target_semi, diatonic_steps, quality_tag, extra_tags in INTERVALS:
                    m2_target = m1 + target_semi
                    if m2_target > MAX_MIDI:
                        continue

                    upper_total_idx = letter_idx + diatonic_steps
                    l2_idx = upper_total_idx % 7
                    o2 = octave + (upper_total_idx // 7)
                    l2 = LETTERS[l2_idx]

                    natural_m2 = (o2 + 1) * 12 + NATURAL_SEMITONES[l2]
                    acc2 = m2_target - natural_m2

                    if abs(acc2) > 2:
                        continue

                    n1_abc = format_abc_pitch(l1, acc1, octave, key_accs)
                    n2_abc = format_abc_pitch(l2, acc2, o2, key_accs)
                    n1_txt = format_note_name(l1, acc1, octave)
                    n2_txt = format_note_name(l2, acc2, o2)

                    if INCLUDE_HARMONIC:
                        abc = build_abc(key_name, n1_abc, n2_abc, is_bass, "harmonic")
                        front = f"What interval is this? (Harmonic)<br><br>{abc}"
                        back = (
                            f"<b>{full_name} ({display_name})</b><br>"
                            f"{target_semi} semitones ({n1_txt} – {n2_txt})<br>"
                            f"Key: {key_name} major | {clef_label} | Octave {octave}"
                        )
                        tags = format_tags(
                            tag_name, quality_tag, extra_tags,
                            ["harmonic"], clef_tag, key_name, octave
                        )
                        cards.append(f"{deck_name}\t{front}\t{back}\t{tags}")

                    if INCLUDE_MELODIC_ASC:
                        abc = build_abc(key_name, n1_abc, n2_abc, is_bass, "melodic")
                        front = f"What interval is this? (Melodic ascending)<br><br>{abc}"
                        back = (
                            f"<b>{full_name} ({display_name})</b><br>"
                            f"{target_semi} semitones ({n1_txt} → {n2_txt})<br>"
                            f"Key: {key_name} major | {clef_label} | Octave {octave}"
                        )
                        tags = format_tags(
                            tag_name, quality_tag, extra_tags,
                            ["melodic", "ascending"], clef_tag, key_name, octave
                        )
                        cards.append(f"{deck_name}\t{front}\t{back}\t{tags}")

                    if INCLUDE_MELODIC_DESC and target_semi > 0:
                        abc = build_abc(key_name, n2_abc, n1_abc, is_bass, "melodic")
                        front = f"What interval is this? (Melodic descending)<br><br>{abc}"
                        back = (
                            f"<b>{full_name} ({display_name})</b><br>"
                            f"{target_semi} semitones ({n2_txt} → {n1_txt})<br>"
                            f"Key: {key_name} major | {clef_label} | Octave {octave}"
                        )
                        tags = format_tags(
                            tag_name, quality_tag, extra_tags,
                            ["melodic", "descending"], clef_tag, key_name, octave
                        )
                        cards.append(f"{deck_name}\t{front}\t{back}\t{tags}")

    if SHUFFLE_CARDS:
        random.shuffle(cards)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("#separator:tab\n")
        f.write("#html:true\n")
        f.write("#deck column:1\n")
        f.write("#tags column:4\n")
        for card in cards:
            f.write(card + "\n")

    print(f"Generated {len(cards)} cards in '{OUTPUT_FILE}'")


if __name__ == "__main__":
    generate_cards()