
#!/bin/bash

set -e

pip install -r requirements.txt

# Install GitHub CLI locally
GH_VERSION="2.83.0"
mkdir -p "$HOME/.local/bin"

wget -q "https://github.com/cli/cli/releases/download/v${GH_VERSION}/gh_${GH_VERSION}_linux_amd64.tar.gz" -O /tmp/gh.tar.gz

tar -xzf /tmp/gh.tar.gz -C /tmp

cp "/tmp/gh_${GH_VERSION}_linux_amd64/bin/gh" "$HOME/.local/bin/gh"

chmod +x "$HOME/.local/bin/gh"

rm -rf /tmp/gh.tar.gz "/tmp/gh_${GH_VERSION}_linux_amd64"

# Add to PATH
export PATH="$HOME/.local/bin:$PATH"

echo "GitHub CLI installed:"
gh --version
