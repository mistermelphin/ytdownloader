.PHONY: build clean test

build:
	uv run pyinstaller ytdownloader.spec --clean --noconfirm

clean:
	rm -rf build/ dist/

test:
	uv run pytest tests/ -v
