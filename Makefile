# === Agentic Offline Labs — Consolidated Reading Pack Makefile ===
# Requires: Python 3.9+ with 'trafilatura' and 'markdownify' installed.
# Repo structure assumed:
#   research/reading-pack-generator/
#     └─ scripts/fetch_markdown_any.py
#     └─ research/docs/<pack>/{reading_list.json, INDEX.md, THEME_MAP.md}

PY ?= python3
GEN := research/reading-pack-generator
ARTIFACTS := artifacts

# All supported packs. Feel free to add more here.
PACKS := claude-code claude-code-hooks mcp-servers bedrock-enterprise real-world-use-cases

# --- Utility ---
.PHONY: help deps verify-packs
help:
	@echo "Targets:"
	@echo "  deps                  - verify python deps (trafilatura, markdownify)"
	@echo "  fetch-<pack>          - download & convert a specific pack to Markdown"
	@echo "  zip-<pack>            - zip a specific pack into artifacts/"
	@echo "  list-<pack>           - list generated Markdown files for a pack"
	@echo "  clean-<pack>          - remove generated Markdown for a pack (keeps INDEX/THEME_MAP)"
	@echo "  fetch-all | zip-all | list-all | clean-all"
	@echo "  verify-packs          - check URLs, files and produce a report in artifacts/"
	@echo "Packs:"
	@echo "  $(PACKS)"

deps:
	@$(PY) -m pip show trafilatura >/dev/null 2>&1 || (echo "Missing: trafilatura"; exit 1)
	@$(PY) -m pip show markdownify >/dev/null 2>&1 || (echo "Missing: markdownify"; exit 1)
	@echo "All deps OK"

verify-packs:
	@mkdir -p $(ARTIFACTS)
	@$(PY) $(GEN)/scripts/verify_packs.py --artifacts $(ARTIFACTS)

# --- Generic pattern targets ---
.PHONY: fetch-% zip-% list-% clean-%

fetch-%:
	@echo '==> Fetching pack: $*'
	@$(PY) $(GEN)/scripts/fetch_markdown_any.py $*

zip-%:
	@echo '==> Zipping pack: $*'
	@mkdir -p $(ARTIFACTS)
	@cd $(GEN) && zip -r ../../$(ARTIFACTS)/$*-reading-$$(/bin/date +%Y%m%d-%H%M%S).zip \
		research/docs/$*/*.md \
		research/docs/$*/INDEX.md \
		research/docs/$*/THEME_MAP.md 2>/dev/null || true
	@echo 'Artifacts written to $(ARTIFACTS)/'

list-%:
	@ls -1 $(GEN)/research/docs/$*/*.md 2>/dev/null || true

clean-%:
	@echo '==> Cleaning generated Markdown for $* (keeps INDEX/THEME_MAP)'
	@rm -f $(GEN)/research/docs/$*/*.md

# --- Rollups ---
.PHONY: fetch-all zip-all list-all clean-all
fetch-all: $(addprefix fetch-, $(PACKS))
zip-all:   $(addprefix zip-,   $(PACKS))
list-all:  $(addprefix list-,  $(PACKS))
clean-all: $(addprefix clean-, $(PACKS))
