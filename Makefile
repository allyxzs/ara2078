.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2078 demo
grafico:
	./bin/ara2078 grafico assets/grafico.svg
serve:
	./bin/ara2078 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2078 grafico /tmp/ara2078-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2078-grafico-check.svg
	./bin/ara2078 demo > /dev/null
	./bin/ara2078 evaluate exemplo/cenario.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
