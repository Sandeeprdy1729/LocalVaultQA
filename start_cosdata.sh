#!/bin/bash
# Ensure we are in /opt/cosdata
cd /opt/cosdata

# Ensure config is where binary expects it (CWD)
if [ -f "config/config.toml" ]; then
    cp config/config.toml config.toml
fi

echo "Detailed Startup: Running binary with fixed key..."
exec /root/cosdata-v0.1.2-beta/bin/cosdata --admin-key "my_secure_password" --confirmed
