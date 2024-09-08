# Spanish DNI and NIE validator

Check the control letter of a Spanish DNI or NIE the moment it is typed.

## Why

A DNI is eight digits plus a letter, and the letter is the remainder of the number divided by 23, looked up in a fixed table. A NIE swaps its leading X, Y or Z for 0, 1 or 2 first. Checking it client-side stops the commonest data-entry errors before they reach an identity verification service.

## What it does

- Upper-cases the input and drops spaces and dashes.
- Recognises DNI (8 digits + letter) and NIE (X, Y or Z + 7 digits + letter).
- Maps the NIE prefix to a digit, takes the number modulo 23 and compares the result with the letter from the TRWAGMYFPDXBNJZSQVHLCKE table.
- Returns the letter it expected, so a form can show a precise message.

## Getting started

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd spanish-dni-nie-validator
python -m unittest discover -s tests
```

## Example

```python
from dni_nie import validate_spanish_id

result = validate_spanish_id('x-1234567-l')
print(result)
```

Result:

```json
{
  "valid": true,
  "type": "NIE",
  "expected_letter": "L",
  "reason": null
}
```

Or from the command line:

```bash
python -m dni_nie 'x-1234567-l'
```

## Known limits

- Only DNI and NIE. Company tax numbers (CIF) and the special NIF forms are not covered.
- A correct letter proves the number is well formed, not that it belongs to a person.

---

## Related tools

To go from a well-formed number to a verified person, FaceOnLive's ID document recognition and face recognition SDKs read the card and compare its photo with a selfie.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## Tests

Run `python -m unittest discover -s tests`. The cases in `tests/cases.json` come from published examples where those exist and from hand-checked values otherwise.

## License

MIT, see [LICENSE](LICENSE).
