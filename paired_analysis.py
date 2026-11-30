"""Reproduce descriptive paired differences at 5 cash units, all available."""
import csv
from pathlib import Path
from statistics import median

rows = list(csv.DictReader(Path(__file__).with_name('exact_results.csv').open()))
for design in ('cycle', 'random'):
    subset = [r for r in rows if r['design'] == design and r['cash_per_party'] == '5' and r['unavailable_party'] == '0']
    assert len(subset) == 100
    gap = [100 * (int(r['multilateral']) - int(r['gross'])) / int(r['original_value']) for r in subset]
    print(f'{design}: positive gap {sum(x > 0 for x in gap)}/{len(gap)}; median {median(gap):.2f} percentage points')
