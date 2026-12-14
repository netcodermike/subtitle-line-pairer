# Subtitle Line Pairer

Pair cue intervals between subtitle tracks by greatest temporal overlap and flag unmatched cues.

![Sample run from Subtitle Line Pairer](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Supply arrays of [start seconds, end seconds]. Pairs are selected greedily in reference order, favoring the greatest overlap and then candidate order.

Set the optional `minimumOverlapSeconds` to ignore short intersections. An overlap at the threshold qualifies. Cue times and overlaps are compared as decimal values.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.
