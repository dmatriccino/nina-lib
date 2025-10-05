# Deployment Guide - Home Lab Linux Server

## Option 1: Install as Editable Package (Recommended for Development)

This approach lets you modify the library and see changes immediately.

```bash
# On your Linux server
cd /path/to/nina-library

# Create and activate venv
python3 -m venv venv
source venv/bin/activate

# Install in editable mode
pip install -e .

# Install additional MCP dependencies
pip install pyyaml

# Test the MCP module
python -c "from nina_client import NINAClient; print('✓ Library installed')"
```

Now your MCP server can import `nina_client` directly.

---

## Option 2: Install as Regular Package

For production deployment where you don't need to modify the library:

```bash
# On your Linux server
cd /path/to/nina-library

# Create and activate venv
python3 -m venv venv
source venv/bin/activate

# Install the package
pip install .

# Install additional dependencies
pip install pyyaml
```

---

## Option 3: Install from Git (If You Push to GitHub)

If you push this to GitHub, you can install directly:

```bash
pip install git+https://github.com/yourusername/nina-library.git
```

---

## Deploying Your MCP Server

### 1. Copy Files to Server

```bash
# From your Mac to Linux server
scp -r /Users/dmatriccino/workspace/programming/nina-library \
  user@homelab-server:/opt/mcp/nina-library/
```

### 2. Set Up on Server

```bash
# SSH into server
ssh user@homelab-server

# Navigate to directory
cd /opt/mcp/nina-library

# Set up venv and install
python3 -m venv venv
source venv/bin/activate
pip install -e .
pip install pyyaml

# Test it works
python -c "
from nina_client import NINAClient
print('✓ Library ready')
"
```

### 3. Run Your MCP Server

```bash
# Activate venv
source /opt/mcp/nina-library/venv/bin/activate

# Run your MCP server (adjust to your actual command)
python mcp/polaris.py
```

### 4. Set Up as Systemd Service (Optional)

Create `/etc/systemd/system/nina-mcp.service`:

```ini
[Unit]
Description=NINA MCP Server
After=network.target

[Service]
Type=simple
User=your-user
WorkingDirectory=/opt/mcp/nina-library
Environment="PATH=/opt/mcp/nina-library/venv/bin"
ExecStart=/opt/mcp/nina-library/venv/bin/python mcp/polaris.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl daemon-reload
sudo systemctl enable nina-mcp
sudo systemctl start nina-mcp
sudo systemctl status nina-mcp
```

---

## Project Structure After Deployment

```
/opt/mcp/nina-library/
├── venv/                    # Virtual environment
├── src/nina_client/         # Installed library
├── mcp/
│   ├── polaris.py          # Your MCP server
│   └── config.yaml         # Configuration
├── examples/               # Examples (optional)
└── setup.py               # Package definition
```

---

## Updating the Library

### If Installed as Editable (-e)
Just pull/update the code - changes take effect immediately:
```bash
cd /opt/mcp/nina-library
git pull  # if using git
# Changes are live!
```

### If Installed as Regular Package
Reinstall after changes:
```bash
cd /opt/mcp/nina-library
source venv/bin/activate
pip install --upgrade --force-reinstall .
```

---

## Verifying Installation

```bash
source venv/bin/activate

# Check library is installed
pip show nina-client

# Test imports
python -c "
from nina_client import (
    NINAClient,
    get_all_equipment_status,
    get_camera_info,
    EquipmentStatus,
)
print('✓ All imports successful')
"

# Test MCP module
python -c "
import sys
sys.path.insert(0, 'mcp')
from polaris import (
    tool_nina_remote_equipment_status,
    tool_nina_remote_imaging_status,
    tool_nina_remote_guiding_stats,
)
print('✓ MCP tools loaded')
"
```

---

## Why Install as Library?

✅ **Clean imports**: `from nina_client import NINAClient`  
✅ **No path manipulation**: No sys.path hacks  
✅ **Proper dependency management**: pip handles it  
✅ **Reusable**: Can use in multiple projects  
✅ **Professional**: Standard Python practice  
✅ **Maintainable**: Clear separation of library vs application code  

---

## Recommendation

**Use Option 1 (Editable Install)** because:
- You're still developing/testing
- Easy to modify and see changes
- No reinstall needed after changes
- Your MCP server and library are co-located
