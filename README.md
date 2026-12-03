# Unusual Activity Detection

A detector for a short series of sales, cancellations, or expenses. A flag means the point is unusual. It does not say why.

Flag points that sit several standard deviations from the rest, for a person to investigate.

## Features

- The score is the absolute distance from the mean, divided by the standard deviation.
- The cutoff is the z you pass, default 2.
- A flat series flags nothing.
- Fewer than three points is rejected.

## Quick start

```bash
python unusual_activity_detection.py
python test_unusual_activity_detection.py
```

## Example

```python
from unusual_activity_detection import flags
print(flags([{'name':'mon','value':10},{'name':'tue','value':10},{'name':'wed','value':10},{'name':'thu','value':100}])[0]['name'])
```

## How it fits together

The standard deviation uses the whole series, including the unusual point, which makes the bar harder to clear. That is intentional for a short list a person will read.

## Limits

A flag is not a fraud finding and not a reason to block a customer. Investigate the row, then decide.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
