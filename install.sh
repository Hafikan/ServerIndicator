#!/bin/bash

# Server Indicator - Installation Script

set -e

echo "=== Server Indicator Kurulumu ==="

# Check dependencies
echo "Bağımlılıklar kontrol ediliyor..."

if ! pacman -Qi python-gobject &> /dev/null; then
    echo "python-gobject kuruluyor..."
    sudo pacman -S --noconfirm python-gobject
fi

if ! pacman -Qi libappindicator-gtk3 &> /dev/null; then
    echo "libappindicator-gtk3 kuruluyor..."
    sudo pacman -S --noconfirm libappindicator-gtk3
fi

if ! pacman -Qi gnome-shell-extension-appindicator &> /dev/null; then
    echo "gnome-shell-extension-appindicator kuruluyor..."
    sudo pacman -S --noconfirm gnome-shell-extension-appindicator
fi

# Install to /opt
echo "Uygulama kuruluyor..."
sudo mkdir -p /opt/server-indicator
sudo cp server_indicator.py /opt/server-indicator/
sudo chmod +x /opt/server-indicator/server_indicator.py

# Create config directory
mkdir -p ~/.config/server-indicator

# Copy example config if no config exists
if [ ! -f ~/.config/server-indicator/servers.json ]; then
    echo "Örnek config kopyalanıyor..."
    cp servers.example.json ~/.config/server-indicator/servers.json
fi

# Install desktop entry for autostart
echo "Autostart ayarlanıyor..."
mkdir -p ~/.config/autostart
cp server-indicator.desktop ~/.config/autostart/

# Install desktop entry for applications menu
mkdir -p ~/.local/share/applications
cp server-indicator.desktop ~/.local/share/applications/

# Enable GNOME extension
echo "GNOME extension aktif ediliyor..."
gnome-extensions enable appindicatorsupport@rgcjonas.gmail.com 2>/dev/null || true

echo ""
echo "=== Kurulum tamamlandı! ==="
echo ""
echo "Çalıştırmak için:"
echo "  /usr/bin/python3 /opt/server-indicator/server_indicator.py"
echo ""
echo "Veya logout/login yapın, otomatik başlayacak."
echo ""
echo "Config dosyası: ~/.config/server-indicator/servers.json"
