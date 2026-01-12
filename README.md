# Server Indicator

A lightweight GNOME app indicator for managing and quick-accessing your server credentials. Keep all your server URLs, IPs, ports, and connection details one click away in your system tray.

![GNOME](https://img.shields.io/badge/GNOME-Shell-blue?logo=gnome)
![Python](https://img.shields.io/badge/Python-3.x-yellow?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

- 🖥️ **System Tray Integration** — Lives in your GNOME top bar, always accessible
- 📁 **Categories** — Organize servers by environment (Production, Staging, Dev, etc.)
- 🏷️ **Alias Support** — Give friendly names to your servers
- 📋 **One-Click Copy** — Instantly copy URL, IP, or full SSH command to clipboard
- 🔐 **Store Credentials** — Keep track of ports, usernames, SSH keys, and notes
- 📤 **Export/Import** — Backup and sync your config across machines
- 🎨 **Native GTK** — Follows your system theme

## 📸 Screenshot

```
┌─────────────────────────────┐
│ ━━ Production ━━           │
│   Web Server — :22         │►  URL Kopyala
│   Database — :5432         │   SSH Komutu Kopyala
│ ━━ Staging ━━              │   Detaylar...
│   Test API — :8080         │   ───────────
│ ─────────────────────────  │   Düzenle
│ ➕ Sunucu Ekle              │   Sil
│ 📁 Kategori Ekle            │
│ 🗂️ Kategorileri Yönet       │
│ ─────────────────────────  │
│ 📤 Export                   │
│ 📥 Import                   │
│ ─────────────────────────  │
│ Çıkış                       │
└─────────────────────────────┘
```

## 🚀 Installation

### Arch Linux

```bash
# Install dependencies
sudo pacman -S python-gobject libappindicator-gtk3 gnome-shell-extension-appindicator

# Enable the extension
gnome-extensions enable appindicatorsupport@rgcjonas.gmail.com

# Clone and install
git clone https://github.com/YOURUSERNAME/server-indicator.git
cd server-indicator
./install.sh
```

### Ubuntu/Debian

```bash
# Install dependencies
sudo apt install python3-gi gir1.2-appindicator3-0.1 gnome-shell-extension-appindicator

# Enable the extension
gnome-extensions enable appindicatorsupport@rgcjonas.gmail.com

# Clone and install
git clone https://github.com/YOURUSERNAME/server-indicator.git
cd server-indicator
./install.sh
```

### Manual Installation

```bash
# Copy the script
sudo mkdir -p /opt/server-indicator
sudo cp server_indicator.py /opt/server-indicator/
sudo chmod +x /opt/server-indicator/server_indicator.py

# Run it
/usr/bin/python3 /opt/server-indicator/server_indicator.py
```

## ⚙️ Configuration

Config file location: `~/.config/server-indicator/servers.json`

### JSON Structure

```json
{
  "categories": {
    "Production": [
      {
        "alias": "Web Server",
        "url": "192.168.1.100",
        "port": "22",
        "user": "admin",
        "key": "~/.ssh/prod_key",
        "notes": "Main web server running nginx",
        "category": "Production"
      }
    ],
    "Staging": [],
    "Development": []
  }
}
```

### Server Fields

| Field | Required | Description |
|-------|----------|-------------|
| `alias` | No | Friendly display name |
| `url` | **Yes** | IP address or hostname |
| `port` | No | Port number |
| `user` | No | SSH username |
| `key` | No | SSH key path or password hint |
| `notes` | No | Additional notes |
| `category` | Yes | Category name |

## 🔄 Sync Across Machines

### Option 1: Cloud Storage Symlink

```bash
# Move config to synced folder
mv ~/.config/server-indicator/servers.json ~/GoogleDrive/
ln -s ~/GoogleDrive/servers.json ~/.config/server-indicator/servers.json
```

### Option 2: Export/Import

1. Click **📤 Export** and save to a shared location
2. On another machine, click **📥 Import**
3. Choose **Merge** (add to existing) or **Replace** (overwrite all)

### Option 3: Syncthing

Add `~/.config/server-indicator/` to your Syncthing shared folders.

## 🚀 Autostart

The installer automatically adds autostart. To manually configure:

```bash
# Create autostart entry
cat > ~/.config/autostart/server-indicator.desktop << EOF
[Desktop Entry]
Type=Application
Name=Server Indicator
Exec=/usr/bin/python3 /opt/server-indicator/server_indicator.py
Icon=network-server-symbolic
X-GNOME-Autostart-enabled=true
EOF
```

## 🛠️ Dependencies

- Python 3.x
- GTK 3.0
- AppIndicator3
- GNOME Shell Extension: AppIndicator Support

## 📝 Usage Tips

- **Left-click** on a server to see submenu options
- **SSH Command Copy** automatically builds: `ssh user@host -p port -i key`
- Use **categories** to organize by environment, client, or project
- **Notes field** is great for storing API endpoints, documentation links, or reminders

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs
- Suggest features
- Submit pull requests

## 📄 License

MIT License - feel free to use, modify, and distribute.

## 🙏 Acknowledgments

Built with [GTK](https://www.gtk.org/) and [AppIndicator](https://github.com/AyatanaIndicators/libayatana-appindicator).

---

**Made with ☕ for sysadmins who are tired of `cat ~/.ssh/config | grep -A5 prod`**
