.PHONY: test run install

install:
	pip install -e .

test:
	PYTHONPATH=src python -m unittest discover -s checks -v

run:
	python -m arena_breakout_infinite_overlay_2026 --list
# zkmj-0026
