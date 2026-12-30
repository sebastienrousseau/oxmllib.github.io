# SPDX-License-Identifier: Apache-2.0 OR MIT
# oxmllib.com: static documentation site compiled with ssg (Lapis theme)

.PHONY: all build brand clean serve check verify test-snippets theme-sync demo

RUFF ?= ruff

all: build

# ssg comes from mise (mise.toml pins it; CI installs the same release
# from its checksummed archive). prune-output.py reduces the build to
# what Cloudflare serves; `ssg audit` then checks the final files.
build:
	@command -v ssg >/dev/null || { echo "ssg is required: mise install"; exit 1; }
	@# Every page carries the brand keys from brand/<locale>.yml; the
	@# anonymous theme layouts read them from front matter.
	python3 scripts/brand_keys.py --check
	@rm -rf public .build
	@# _layouts/ is the Lapis theme, byte for byte. The playground's
	@# runtime (static/assets/) is this site's own, so the build stages
	@# both into one template directory: ssg then fingerprints
	@# playground.js and pins it with SRI. Images are served from
	@# cloudcdn.pro, never from this site.
	@mkdir -p .build
	@cp -R _layouts .build/layouts
	@cp -R static/assets .build/layouts/assets
	@sed 's|^template_dir = .*|template_dir = ".build/layouts"|' ssg.toml > .build/ssg.toml
	ssg build -f .build/ssg.toml
	@mkdir -p public/assets
	@cp -Rf static/assets/* public/assets/
	@rm -rf .build
	@# Publish highlight.css at root
	@hl=$$(find public -maxdepth 2 -name 'highlight.*.css' -print -quit); [ -n "$$hl" ] && cp -f "$$hl" public/highlight.css || true
	@# Ensure edge headers allow wasm instantiation
	@if [ -f public/_headers ]; then sed -i.bak "s/script-src 'self'/script-src 'self' 'wasm-unsafe-eval'/g" public/_headers && rm -f public/_headers.bak; fi
	@# Generate AI agent discoverability files (llms.txt, llms-full.txt, .md endpoints)
	@python3 scripts/generate_llms.py
	python3 scripts/prune-output.py public
	ssg audit -o public -f ssg.toml --skip-network
	python3 scripts/check-seo.py public https://oxmllib.com

# The checks that need no build. CI runs them first.
verify:
	python3 scripts/check-readme.py
	python3 scripts/check-doc-links.py
	python3 scripts/dependency-gate.py
	python3 scripts/brand_keys.py --check
	python3 scripts/check_asset_versions.py
	$(RUFF) check scripts tests
	$(RUFF) format --check scripts tests
	python3 scripts/coverage_gate.py

# The README's screenshot, from the built site.
demo: build
	bash scripts/demo.sh

# Copy brand/<locale>.yml into the front matter of every page.
brand:
	python3 scripts/brand_keys.py

serve: build
	python3 -m http.server 8000 --bind 127.0.0.1 --directory public

test-snippets:
	cargo fmt --manifest-path examples/Cargo.toml --check
	cargo clippy --manifest-path examples/Cargo.toml --locked --bins -- -D warnings
	cargo run --quiet --manifest-path examples/Cargo.toml --locked --bin hero
	cargo run --quiet --manifest-path examples/Cargo.toml --locked --bin tree

check: build test-snippets
	python3 scripts/check_asset_versions.py
	ssg check --config ssg.toml

# The layouts come from the Lapis theme (themes/lapis) in
# ssg-themes.github.io; CI fails when _layouts/ differs from the theme at
# its pinned commit.
theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

clean:
	@rm -rf public .build *.log examples/target
