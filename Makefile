.PHONY: test watch reset
test:  ; uv run pytest -q
watch: ; watchexec -e py -- uv run pytest -rA --tb=no
reset: ; git checkout -f
