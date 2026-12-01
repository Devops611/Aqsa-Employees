#!/bin/sh
set -eu
cd "$(dirname "$0")"
node -e 'if(Number(process.versions.node.split(".")[0])<22)process.exit(1)'
node --check server.mjs
node --check public/app.js
npm test
printf '\nStaging checks passed. Production approval is NOT granted.\n'
