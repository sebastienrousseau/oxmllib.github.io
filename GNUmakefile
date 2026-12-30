# SPDX-License-Identifier: Apache-2.0 OR MIT
# The Unix build contract for the site. There is nothing to install.
#
#   make              build the site into public/
#   make dist         build it and write public-sha256.txt
#   make checksums    write public-sha256.txt for the build in public/
#
# GNU make reads this file before Makefile; the include keeps every
# development target (verify, check, serve, ...) available.

.DEFAULT_GOAL := build

include Makefile

.PHONY: dist checksums

dist: build checksums

# sbom.cdx.json is left out: its timestamp changes on every build.
checksums:
	@test -d public || { echo "no public/: run make build first"; exit 1; }
	(cd public && find . -type f ! -name sbom.cdx.json -print0 | LC_ALL=C sort -z | xargs -0 shasum -a 256) > public-sha256.txt
