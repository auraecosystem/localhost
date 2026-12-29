# Download and install nvm:
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.42.0/install.sh | bash
# in lieu of restarting the shell
\. "$HOME/.nvm/nvm.sh"
# Download and install Node.js:
nvm install --only=alpha 27
# Verify the Node.js version:
node -v # Should print "v27.0.0-alpha.0.5.0".
# Verify npm version:
npm -v # Should print "12.2.3".
