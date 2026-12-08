# SPDX-License-Identifier: Apache-2.0 OR MIT
# oxmllib.com: static documentation site compiled with ssg (oxmllib theme)

.PHONY: all build clean serve check test-snippets theme-sync

all: build

# ssg comes from mise (mise.toml pins it; CI installs the same release
# from its checksummed archive). prune-output.py reduces the build to
# what Cloudflare serves; `ssg audit` then checks the final files.
build:
	@command -v ssg >/dev/null || { echo "ssg is required: mise install"; exit 1; }
	@rm -rf public
	ssg build -f ssg.toml
	@# Copy the playground's runtime files into public/. Images are
	@# served from cloudcdn.pro, never from this site.
	@mkdir -p public/assets
	@cp -Rf _layouts/assets/* public/assets/ 2>/dev/null || true
	@# ssg copies _layouts/favicon.ico into the site; it is served from
	@# cloudcdn.pro instead (ssg plan F73).
	@rm -f public/favicon.ico
	@# Publish highlight.css at root
	@hl=$$(find public -maxdepth 2 -name 'highlight.*.css' -print -quit); [ -n "$$hl" ] && cp -f "$$hl" public/highlight.css || true
	@# Ensure edge headers allow wasm instantiation
	@if [ -f public/_headers ]; then sed -i.bak "s/script-src 'self'/script-src 'self' 'wasm-unsafe-eval'/g" public/_headers && rm -f public/_headers.bak; fi
	@# Generate AI agent discoverability files (llms.txt, llms-full.txt, .md endpoints)
	@python3 scripts/generate_llms.py
	python3 scripts/prune-output.py public
	ssg audit -o public -f ssg.toml --skip-network

serve: build
	python3 -m http.server 8000 --bind 127.0.0.1 --directory public

test-snippets:
	cargo check --manifest-path examples/Cargo.toml --bins

check: build test-snippets
	python3 scripts/check_asset_versions.py
	ssg check --config ssg.toml

# The layouts come from the oxmllib theme in ssg-themes.github.io; CI
# fails when _layouts/ differs from the theme at its pinned commit.
theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

clean:
	@rm -rf public *.log examples/target
