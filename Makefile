.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1834 demo
grafico:
	./bin/ara1834 grafico assets/grafico.svg
serve:
	./bin/ara1834 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1834 grafico /tmp/ara1834-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1834-grafico-check.svg
	./bin/ara1834 demo > /dev/null
	./bin/ara1834 pace exemplo/plano.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
