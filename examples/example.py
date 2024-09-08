import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from dni_nie import validate_spanish_id

result = validate_spanish_id('x-1234567-l')
print(result)
