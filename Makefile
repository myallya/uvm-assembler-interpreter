.PHONY: test build
test:
	python -m pytest tests/ -v
build:
	python -m src.cli assemble tests/programs/test_isa.asm out.bin --test