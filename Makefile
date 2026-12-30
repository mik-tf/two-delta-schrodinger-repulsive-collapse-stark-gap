PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := two-delta-schrodinger-repulsive-collapse-stark-gap.pdf

.PHONY: all check c99 figures pdf lean sums verify-sums clean

all: check c99 figures pdf

check: results/check_asymptotics.txt results/check_witnesses.txt

results/check_%.txt: code/check_%.py code/common.py
	@mkdir -p results
	$(PYTHON) -B $< > $@.tmp && mv $@.tmp $@
	@tail -n 1 $@

c99:
	@mkdir -p results
	bash -o pipefail -c 'bash code/run_c99_cert.sh | tee results/c99_cert.txt.tmp' && mv results/c99_cert.txt.tmp results/c99_cert.txt
	cp results/c99_cert.txt code/c99_cert_record.txt

figures:
	$(PYTHON) -B code/make_figures.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md $(wildcard figures/*.png)
	$(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md $(wildcard figures/*.png intro/figures/*.png)
	cd intro && $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

lean:
	cd lean && ulimit -s unlimited && lake build && lake env lean AxiomsCheck.lean && lake env leanchecker TwoDeltaGap.Core

sums:
	find README.md paper.md $(PAPER_PDF) intro code figures lean/TwoDeltaGap lean/TwoDeltaGap.lean lean/AxiomsCheck.lean lean/Challenge.lean lean/lakefile.lean lean/lean-toolchain lean/lake-manifest.json results -maxdepth 2 -type f ! -name SHA256SUMS ! -name '*.pyc' | LC_ALL=C sort | xargs sha256sum > results/SHA256SUMS

verify-sums:
	sha256sum -c --quiet results/SHA256SUMS

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
