# Bach Chorale Analyzer

An interactive command-line tool for analyzing the four-part harmonized chorales of J.S. Bach. Built with [music21](https://github.com/cuthbertLab/music21) and [Verovio](https://www.verovio.org/), it reports a chorale's structure, labels the scale degree of every note, labels the interval each upper voice forms above the bass, and classifies each interval as consonant or dissonant. The analyses are shown as aligned tables in the terminal or as annotated scores in an HTML page.

## Features

- Choose a chorale by BWV number, or print 10 random BWV numbers to choose from
- See the chorale's title from the music21 corpus when you choose its BWV number
- Summarize measures, repeats, fermatas, time signatures, key signatures, final bass pitch, and key
- Calculate scale degrees for soprano, alto, tenor, and bass
- Calculate soprano, alto, and tenor intervals above the bass at every point where either voice moves
- Classify each interval as consonant or dissonant
- Show annotated scores as an HTML page
- Keep a table of every chorale entered during the session

## Requirements

- Python 3
- [music21](https://pypi.org/project/music21/)
- [Verovio](https://pypi.org/project/verovio/)

## Installation

Clone this repository, then install the libraries:

```bash
pip3 install --upgrade music21 verovio
```

## Usage

Run the script from the repository folder:

```bash
python3 chorale_analyzer.py
```

The program asks for your name, then opens this menu:

| Option | Action |
| ------ | ------ |
| `1` | Enter a BWV number and chorale title |
| `2` | Show the structural analysis |
| `3` | Show the scale degree analysis in the terminal |
| `4` | Show the interval analysis in the terminal |
| `5` | Show the consonance and dissonance analysis in the terminal |
| `6` | Show the scale degree analysis score |
| `7` | Show the interval analysis score |
| `8` | Show a table of all BWV numbers entered |
| `0` | Quit |

Start with option `1`. Enter a BWV number such as `269`, or enter `0` to print 10 random BWV numbers to choose from. The program then shows the corpus title for that chorale and asks you to enter a title. Options `2` through `8` need a chorale loaded first.

### Viewing scores

Options `6` and `7` engrave the annotated score with Verovio and write it to `score.html` in the folder where the program runs. Open that file in a web browser to view the score. In Codio, open the file tree, right-click `score.html`, and select **Preview Static**. Each new score replaces the previous `score.html`.

## Sample output

Structural analysis of BWV 269, *Aus meines Herzens Grunde*:

```text
Number/Measures           Number/Repeats             Repeat Location
 ------------------------- ------------------------- -------------------------
24                        1                          [7]

Number/Fermatas           Fermata Location           Number/Time Signatures
 ------------------------- ------------------------- -------------------------
6                         [4, 7, 10, 14, 18, 21]     1

Time Signature(s)         Number/Key Signatures      Key Signature(s)
 ------------------------- ------------------------- -------------------------
['3/4']                   1                          ['1 sharp(s)']

Final Bass Pitch          Global Key
 ------------------------- -------------------------
G                         G major
```

The first row of the scale degree analysis for the same chorale:

```text
Scale Degree Analysis

S     1   1           5   3       2   1   1           2   3   2   3
A     5   5   6       5   5           3   6   5   6   7   1   7   1
T     3   3   4   3   2   1   7       1   4   3   4       5   5   5
B     1   1   6       7   1   5       6   4       3   2   1   5   1
```

Each column is a point in time where at least one voice begins a note. A blank cell means that voice is holding a note.

## How the analysis works

### Key

The program builds the major and minor keys from the last key signature in the bass, then compares their tonics with the final bass pitch. With one sharp and a final bass note of E, the key is E minor. If neither tonic matches, it uses music21's key analysis of the full score.

### Scale degrees

Each note receives a scale degree from 1 to 7 relative to the key for the whole chorale. In the annotated score, the degrees appear as lyrics under the notes.

### Intervals

Intervals are generic, measured from the bass, and reduced to a value from 1 to 8:

```text
interval = ((upper_degree - bass_degree) % 7) + 1
```

In C major, C5 over G3 gives `((1 - 5) % 7) + 1 = 4`, a fourth. When the result is 1 but the two pitches differ, the label becomes 8, so C5 over C3 is labeled 8.

In the interval table and score, the soprano, alto, and tenor show intervals above the bass, and the bass shows its scale degrees.

### Consonance and dissonance

Each interval is labeled `1` for consonant or `0` for dissonant:

| Class | Intervals | Label |
| ----- | --------- | ----- |
| Consonant | 1, 3, 5, 6, 8 | `1` |
| Dissonant | 2, 4, 7 | `0` |

The bass row shows its scale degrees, as in the interval analysis.

## Limitations

- Chorales load from the music21 corpus only.
- Scores must have four parts in soprano, alto, tenor, bass order, and the bass must contain a key signature.
- Scale degrees ignore accidentals, so F4 and F#4 are both degree 4 in C major.
- Intervals show size only, not quality, so major and minor thirds are both labeled 3.
- Compound intervals are reduced, and different pitches on the same scale degree are labeled 8, even when they are not a true octave apart.
- The analysis uses one key for the whole chorale, so modulations are not tracked.
