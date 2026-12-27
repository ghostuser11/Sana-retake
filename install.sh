#!/bin/sh
# For macOS and glibc Linux. Keep all downloaded tools in the user's home.
set -eu

download() {
  printf 'Sana-retake | Downloading %s\n' "$1"
  curl -fsSL --proto '=https' --proto-redir '=https' --retry 3 --connect-timeout 30 -o "$tmp/archive" "$2"
  if command -v sha256sum >/dev/null 2>&1; then
    result=$(sha256sum < "$tmp/archive")
  else
    result=$(shasum -a 256 < "$tmp/archive")
  fi
  if [ "${result%% *}" != "$3" ]; then
    echo "Bad SHA-256 for $1. Stopping before extraction." >&2
    exit 1
  fi
  mkdir "$tmp/tools/$1"
  tar -xzf "$tmp/archive" -C "$tmp/tools/$1" --strip-components "$4"
}

install_sana() (
  umask 077
  case "$(uname -s)-$(uname -m)" in
    Darwin-arm64) platform=darwin-arm64; git_os=macOS-arm64
      node_sha=61736b6519adcc3142aba5a7cffe0763cd750f96b58a27ea4c95f109d9fe6515
      git_sha=50d3cc0c2370304a137f52083912607b458fd05b2e1fed323379a8d264b5582a ;;
    Darwin-x86_64) platform=darwin-x64; git_os=macOS-x64
      node_sha=e03baed9ebdf74d98987bff133984d3546458ace517fe6669c6e995ff0c61a32
      git_sha=4522e2bdcc52c8f205f5fe561d337a24fa0a16d190ac47eb85fcc09a5fdb9da4 ;;
    Linux-aarch64|Linux-arm64) platform=linux-arm64; git_os=ubuntu-arm64
      node_sha=445cbe20f8dd106dabd470c81bcb0f7758684dac81dc2b68dffcb8af6de927b5
      git_sha=6b6ee4dd181bc513d4a5b63be9ddfd11c629c870a6bcd4fa5485ab9348f6e8be ;;
    Linux-x86_64) platform=linux-x64; git_os=ubuntu-x64
      node_sha=1866b4e5a0116e006cdffd40c32980429760613406df18fa5e8900efd0a662cd
      git_sha=ec5d29407d0cf0a0cbd00bbd89b79a91a8213c03581893fcc5e3709387c9ca19 ;;
    *) echo "Unsupported OS or architecture" >&2; exit 1 ;;
  esac
  base="${HOME:?}/.sana-retake"
  tools="$base/portable-v1"
  mkdir -p "$base"
  tmp=$(mktemp -d "$base/install.XXXXXXXX")
  trap 'rm -rf "$tmp"' EXIT
  trap 'exit 1' HUP INT TERM
  if [ ! -d "$tools" ]; then
    mkdir "$tmp/tools"
    download node "https://nodejs.org/dist/v26.15.1/node-v26.15.1-$platform.tar.gz" "$node_sha" 1
    download git "https://github.com/desktop/dugite-native/releases/download/v2.56.1-1/dugite-native-v2.56.1-43cd244-$git_os.tar.gz" "$git_sha" 0
    "$tmp/tools/node/bin/node" --version
    "$tmp/tools/git/bin/git" --version
    if [ ! -d "$tools" ]; then mv "$tmp/tools" "$tools"; fi
  fi
  export PATH="$tools/node/bin:$tools/git/bin:$PATH"
  export GIT_EXEC_PATH="$tools/git/libexec/git-core" GIT_TEMPLATE_DIR="$tools/git/share/git-core/templates"
  export GIT_TERMINAL_PROMPT=0
  unset npm_execpath GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
  cd "$tmp"
  revision=6c6d1bf9dbc0e766589b3ad62c49ab4db5195192
  git init -q repo
  cd repo
  git fetch -q --depth=1 https://github.com/ghostuser11/Sana-retake.git "$revision"
  git -c core.hooksPath=/dev/null checkout -q --detach "$revision"
  "$tools/node/bin/node" setup.mjs
)

install_sana
