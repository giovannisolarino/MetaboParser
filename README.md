
# MetaboParser: Convert MetaboAnalystR Output to a Clean, Analysis-Ready DataFrame

This function ingests the messy wide-format table produced by MetaboAnalystR and reshapes it into a standard metabolomics matrix: samples as rows, features as columns, numeric data properly cast, and group labels attached. It outputs a tidy DataFrame saved as either .xlsx or .csv, ready for downstream chemometrics or machine-learning workflows.


## Requirements

```
pandas == 2.3.3
```
## Usage/Examples

```python
from MetaboAnalyst_parser import MetaboParser

MetaboParser(path = '/your/path', name = 'data_name', format = '.xlsx')
```


## Author

[@giovannisolarino](https://www.github.com/giovannisolarino)
