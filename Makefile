.PHONY: build test run clean

build:
	python -m compileall src

test:
	pytest -v

run:
	python -m src.cli assemble examples/test_spec.asm out.bin --test

clean:
	rm -f out.bin dump.xml
