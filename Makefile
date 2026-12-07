# SPDX-License-Identifier: Apache-2.0 OR MIT
# oxmllib.com — Static documentation site compiled with ssg (Lucid theme)

.PHONY: all build clean serve check audit test-snippets

all: build

build:
	@command -v ssg >/dev/null || { echo "ssg is required: cargo install ssg"; exit 1; }
	@rm -rf public
	ssg build -f ssg.toml
	@# Copy layout assets, images, and CNAME into public/
	@mkdir -p public/images public/assets
	@cp -f images/*.webp images/*.png public/images/ 2>/dev/null || true
	@cp -Rf _layouts/assets/* public/assets/ 2>/dev/null || true
	@# The logo and favicon are served from cloudcdn.pro; the files here are
	@# only the masters it syncs from, so they are not published.
	@rm -f public/assets/logo.svg
	@# ssg copies _layouts/favicon.ico and points ai-plugin.json's logo_url
	@# at <base_url>/favicon.ico; both go to cloudcdn.pro instead.
	@rm -f public/favicon.ico
	@python3 -c 'import json, pathlib; p = pathlib.Path("public/.well-known/ai-plugin.json"); d = json.loads(p.read_text()) if p.exists() else None; d and d.update(logo_url="https://cloudcdn.pro/oxml/v1/favicon.ico"); d and p.write_text(json.dumps(d, indent=2) + "\n")'
	@cp -f CNAME public/CNAME
	@cp -f public/404/index.html public/404.html 2>/dev/null || true
	@touch public/.nojekyll
	@# Publish highlight.css at root
	@hl=$$(find public -maxdepth 2 -name 'highlight.*.css' -print -quit); [ -n "$$hl" ] && cp -f "$$hl" public/highlight.css || true
	@# Ensure edge headers allow wasm instantiation
	@if [ -f public/_headers ]; then sed -i.bak "s/script-src 'self'/script-src 'self' 'wasm-unsafe-eval'/g" public/_headers && rm -f public/_headers.bak; fi
	@# Generate AI agent discoverability files (llms.txt, llms-full.txt, .md endpoints)
	@python3 scripts/generate_llms.py

serve: build
	ssg dev --config ssg.toml

test-snippets:
	cargo check --manifest-path examples/Cargo.toml --bins

check: build test-snippets
	python3 scripts/check_asset_versions.py
	ssg check --config ssg.toml

clean:
	@rm -rf public *.log examples/target
