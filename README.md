# ExamSprint

Distribute integer study sessions by topic priority using largest remainders.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Provide nonnegative topic weights and an integer number of sessions. Ties use the input order.

## Example input

```json
{
  "weights": {
    "COAL": 5,
    "OOP": 3,
    "Stats": 2
  },
  "sessions": 7
}
```

## Example result

```json
{
  "COAL": 4,
  "OOP": 2,
  "Stats": 1
}
```

## Reference check

The built-in test evaluates `output == {"COAL":4,"OOP":2,"Stats":1}` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
