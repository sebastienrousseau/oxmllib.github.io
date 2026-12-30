# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# The development container. The base is pinned by digest, which Dependabot
# keeps current. ssg, ruff and Node are the published builds, each checked
# against its SHA-256; bump ssg here with mise.toml and the workflows.
FROM mcr.microsoft.com/devcontainers/rust:2.1-bookworm@sha256:99196945fec17043ebd2d802b01c9700a68e51722a009612fbc3ab31c1cf325d

ARG SSG_VERSION=0.0.77
RUN case "$(uname -m)" in \
    x86_64) sum=4e2633b0eb55bdfeac9f585e1b1f32a8f5d4b12fcf6eaaa36593982db5a55452 ;; \
    aarch64) sum=e384f20582ed22a2269986eebab2c82e124848d01b06e6d288a7b8f17ed7bc01 ;; \
  esac \
  && curl -fsSLo /tmp/ssg.tar.gz "https://github.com/sebastienrousseau/static-site-generator/releases/download/v$SSG_VERSION/ssg-v$SSG_VERSION-$(uname -m)-unknown-linux-musl.tar.gz" \
  && echo "$sum  /tmp/ssg.tar.gz" | sha256sum --check --strict \
  && tar -xzf /tmp/ssg.tar.gz -C /usr/local/bin ssg \
  && rm /tmp/ssg.tar.gz

ARG RUFF_VERSION=0.15.0
RUN case "$(uname -m)" in \
    x86_64) sum=f2bd69f091517ebc49405319a6e7818b1037e250b8d539336aa0b91c44ffa4aa ;; \
    aarch64) sum=b9860c394ea814a9e9560e80bc798c53b8a3a5120ce961a2555fb563cee9f73b ;; \
  esac \
  && curl -fsSLo /tmp/ruff.tar.gz "https://github.com/astral-sh/ruff/releases/download/$RUFF_VERSION/ruff-$(uname -m)-unknown-linux-musl.tar.gz" \
  && echo "$sum  /tmp/ruff.tar.gz" | sha256sum --check --strict \
  && tar -xzf /tmp/ruff.tar.gz -C /usr/local/bin --strip-components=1 \
  && rm /tmp/ruff.tar.gz

ARG NODE_VERSION=22.24.0
RUN case "$(uname -m)" in \
    x86_64) arch=x64 sum=d97f6cf3dcda8aac8401ffc168b0e6b6debb387a10816752e40e4bc88de33fa2 ;; \
    aarch64) arch=arm64 sum=2c80687029b236cb3db838be270e061391b6cee0bf32ac9aa303a3f15c405152 ;; \
  esac \
  && curl -fsSLo /tmp/node.tar.xz "https://nodejs.org/dist/v$NODE_VERSION/node-v$NODE_VERSION-linux-$arch.tar.xz" \
  && echo "$sum  /tmp/node.tar.xz" | sha256sum --check --strict \
  && tar -xJf /tmp/node.tar.xz -C /usr/local --strip-components=1 \
  && rm /tmp/node.tar.xz

USER vscode
