#!/bin/bash
set -e  # Stop if any command fails
export PATH=/usr/local/bin:/usr/bin:/bin
exec > >(tee -a /var/log/deploy.log) 2>&1

echo "🚀 Starting deployment..."

REPO_DIR="/home/egh455-g5/EGH455/webserver"
SVELTE_DIR="$REPO_DIR/interface"
STATIC_DIR="$REPO_DIR/static"

echo "Pulling latest changes from GitHub..."
cd "$REPO_DIR"
/usr/bin/git reset --hard
/usr/bin/git pull

echo "Installing dependencies (in case of updates)..."
cd "$SVELTE_DIR"
/usr/bin/npm install

echo "Building Svelte frontend..."
/usr/bin/npm run build

echo "Cleaning old static files..."
rm -rf "$STATIC_DIR"/*

echo "Copying new build into Flask static folder..."
cp -r build/* "$STATIC_DIR/"

echo "Restarting Flask service..."
sudo systemctl restart egh455.service

echo "Deployment complete!"
