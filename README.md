# graph-architecture-decisions

Compare SQL and SPARQL over the same synthetic asset records and inspect two decision records with explicit tradeoffs.

## Run

Python 3.10 or newer, in a fresh virtual environment:

```
python -m pip install -r requirements.txt
python reproduce.py
```

Results are written to `actual/` and checked against `expected/`. The run exits with an error if a check fails. A passing run prints:

```
{"query_patterns": 2, "patterns_with_equal_expected_answers": 2, "operational_assets": [["A-100", "north"], ["A-300", "south"]], "A-100_source_records": ["erp/E1", "maintenance/M1"], "performance_comparison": "not measured"}
```

## Read more

- Walkthrough: https://thompsonaxiomata.com/resources/graph-architecture-decisions
- Docs: https://thompsonaxiomata.com/docs/architectures/
- Learn: https://learn.thompsonaxiomata.com/tracks/ontologies-and-knowledge-graphs/shacl-and-sparql-basics/

All data is invented for teaching. Scope, limits and provenance are in [README.txt](README.txt). MIT licensed; see [LICENSE.txt](LICENSE.txt).

Made by [Thompson Axiomata](https://thompsonaxiomata.com/).

## Verify saved results

After running `python reproduce.py`, run `python -m unittest -v` from the repository root. The tests compare the complete comparison report, including the source records for A-100 against [the expected outputs](expected/). The comparison covers two query patterns. It measures answer agreement only.
