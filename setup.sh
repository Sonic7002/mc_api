
#!/bin/bash

set -e

pip install -r requirements.txt

# Install GitHub CLI inside the project directory
GH_VERSION="2.83.0"
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
GH_BIN="$PROJECT_DIR/.local/bin"

mkdir -p "$GH_BIN"

wget -q \
    "https://github.com/cli/cli/releases/download/v${GH_VERSION}/gh_${GH_VERSION}_linux_amd64.tar.gz" \
    -O /tmp/gh.tar.gz

tar -xzf /tmp/gh.tar.gz -C /tmp

cp "/tmp/gh_${GH_VERSION}_linux_amd64/bin/gh" "$GH_BIN/gh"

chmod +x "$GH_BIN/gh"

rm -rf /tmp/gh.tar.gz "/tmp/gh_${GH_VERSION}_linux_amd64"

# Add to PATH for this build script
export PATH="$GH_BIN:$PATH"

echo "GitHub CLI installed:"
"$GH_BIN/gh" --version
