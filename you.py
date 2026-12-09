
python -m pylint **/*.py --disable=C0301,C0114,C0115,C0116 --max-line-length=150 2>&1 | Select-Object -Last 10
python -m pytest tests/ -q --tb=short 2>&1 | Select-Object -Last 15
