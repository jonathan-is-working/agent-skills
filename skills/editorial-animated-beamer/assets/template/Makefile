LATEXMK ?= latexmk

.PHONY: all animated handout check clean
all: animated handout

animated:
	$(LATEXMK) -pdf -Werror -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main-animated.tex

handout:
	$(LATEXMK) -pdf -Werror -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex

check: all
	@set -eu; for document in main main-animated; do \
	  LC_ALL=C pdfinfo "build/$$document.pdf" | grep -Eq '^Pages:[[:space:]]+[1-9][0-9]*$$'; \
	  if grep -Fq 'Overfull' "build/$$document.log"; then \
	    grep -Fn 'Overfull' "build/$$document.log"; \
	    exit 1; \
	  fi; \
	done

clean:
	rm -rf -- build
