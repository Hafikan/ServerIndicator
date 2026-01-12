#!/usr/bin/python3
"""
Server Indicator - GNOME App Indicator for managing server URLs
"""
import gi
import json
import os

gi.require_version('Gtk', '3.0')
gi.require_version('AppIndicator3', '0.1')
from gi.repository import Gtk, AppIndicator3, Gdk

CONFIG_DIR = os.path.expanduser("~/.config/server-indicator")
CONFIG_FILE = os.path.join(CONFIG_DIR, "servers.json")


def ensure_config():
    """Ensure config directory and file exist"""
    os.makedirs(CONFIG_DIR, exist_ok=True)
    if not os.path.exists(CONFIG_FILE):
        default_data = {
            "categories": {
                "Production": [],
                "Staging": [],
                "Development": [],
                "Uncategorized": []
            }
        }
        save_config(default_data)
    return load_config()


def load_config():
    """Load servers from JSON config"""
    try:
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {"categories": {"Uncategorized": []}}


def save_config(data):
    """Save servers to JSON config"""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


class AddServerDialog(Gtk.Dialog):
    """Dialog for adding/editing a server"""
    
    def __init__(self, parent, categories, server=None):
        title = "Sunucu Düzenle" if server else "Yeni Sunucu Ekle"
        super().__init__(title=title, transient_for=parent, flags=0)
        self.add_buttons(
            Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
            Gtk.STOCK_OK, Gtk.ResponseType.OK
        )
        self.set_default_size(400, 300)
        
        box = self.get_content_area()
        box.set_spacing(10)
        box.set_margin_top(10)
        box.set_margin_bottom(10)
        box.set_margin_start(10)
        box.set_margin_end(10)
        
        # Alias
        alias_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        alias_label = Gtk.Label(label="İsim/Alias:")
        alias_label.set_width_chars(12)
        alias_label.set_xalign(0)
        self.alias_entry = Gtk.Entry()
        self.alias_entry.set_hexpand(True)
        self.alias_entry.set_placeholder_text("Prod Server")
        alias_box.pack_start(alias_label, False, False, 0)
        alias_box.pack_start(self.alias_entry, True, True, 0)
        box.pack_start(alias_box, False, False, 0)
        
        # URL/IP
        url_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        url_label = Gtk.Label(label="URL/IP:")
        url_label.set_width_chars(12)
        url_label.set_xalign(0)
        self.url_entry = Gtk.Entry()
        self.url_entry.set_hexpand(True)
        self.url_entry.set_placeholder_text("192.168.1.100 veya https://example.com")
        url_box.pack_start(url_label, False, False, 0)
        url_box.pack_start(self.url_entry, True, True, 0)
        box.pack_start(url_box, False, False, 0)
        
        # Port
        port_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        port_label = Gtk.Label(label="Port:")
        port_label.set_width_chars(12)
        port_label.set_xalign(0)
        self.port_entry = Gtk.Entry()
        self.port_entry.set_hexpand(True)
        self.port_entry.set_placeholder_text("22, 8080, 443 (opsiyonel)")
        port_box.pack_start(port_label, False, False, 0)
        port_box.pack_start(self.port_entry, True, True, 0)
        box.pack_start(port_box, False, False, 0)
        
        # Username
        user_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        user_label = Gtk.Label(label="Kullanıcı:")
        user_label.set_width_chars(12)
        user_label.set_xalign(0)
        self.user_entry = Gtk.Entry()
        self.user_entry.set_hexpand(True)
        self.user_entry.set_placeholder_text("root, admin (opsiyonel)")
        user_box.pack_start(user_label, False, False, 0)
        user_box.pack_start(self.user_entry, True, True, 0)
        box.pack_start(user_box, False, False, 0)
        
        # Key/Password hint
        key_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        key_label = Gtk.Label(label="Anahtar/Not:")
        key_label.set_width_chars(12)
        key_label.set_xalign(0)
        self.key_entry = Gtk.Entry()
        self.key_entry.set_hexpand(True)
        self.key_entry.set_placeholder_text("~/.ssh/prod_key veya şifre ipucu (opsiyonel)")
        key_box.pack_start(key_label, False, False, 0)
        key_box.pack_start(self.key_entry, True, True, 0)
        box.pack_start(key_box, False, False, 0)
        
        # Category
        cat_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        cat_label = Gtk.Label(label="Kategori:")
        cat_label.set_width_chars(12)
        cat_label.set_xalign(0)
        self.category_combo = Gtk.ComboBoxText()
        for cat in categories:
            self.category_combo.append_text(cat)
        self.category_combo.set_active(0)
        cat_box.pack_start(cat_label, False, False, 0)
        cat_box.pack_start(self.category_combo, True, True, 0)
        box.pack_start(cat_box, False, False, 0)
        
        # Extra notes
        notes_label = Gtk.Label(label="Ekstra Notlar:")
        notes_label.set_xalign(0)
        box.pack_start(notes_label, False, False, 0)
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_min_content_height(80)
        self.notes_view = Gtk.TextView()
        self.notes_view.set_wrap_mode(Gtk.WrapMode.WORD)
        self.notes_buffer = self.notes_view.get_buffer()
        scrolled.add(self.notes_view)
        box.pack_start(scrolled, True, True, 0)
        
        # Pre-fill if editing
        if server:
            self.alias_entry.set_text(server.get('alias', ''))
            self.url_entry.set_text(server.get('url', ''))
            self.port_entry.set_text(server.get('port', ''))
            self.user_entry.set_text(server.get('user', ''))
            self.key_entry.set_text(server.get('key', ''))
            self.notes_buffer.set_text(server.get('notes', ''))
            # Set category
            for i, cat in enumerate(categories):
                if cat == server.get('category', 'Uncategorized'):
                    self.category_combo.set_active(i)
                    break
        
        self.show_all()
    
    def get_server_data(self):
        start, end = self.notes_buffer.get_bounds()
        return {
            'alias': self.alias_entry.get_text().strip(),
            'url': self.url_entry.get_text().strip(),
            'port': self.port_entry.get_text().strip(),
            'user': self.user_entry.get_text().strip(),
            'key': self.key_entry.get_text().strip(),
            'notes': self.notes_buffer.get_text(start, end, False).strip(),
            'category': self.category_combo.get_active_text()
        }


class AddCategoryDialog(Gtk.Dialog):
    """Dialog for adding a new category"""
    
    def __init__(self, parent):
        super().__init__(title="Yeni Kategori", transient_for=parent, flags=0)
        self.add_buttons(
            Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
            Gtk.STOCK_OK, Gtk.ResponseType.OK
        )
        
        box = self.get_content_area()
        box.set_spacing(10)
        box.set_margin_top(10)
        box.set_margin_bottom(10)
        box.set_margin_start(10)
        box.set_margin_end(10)
        
        hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        label = Gtk.Label(label="Kategori Adı:")
        self.entry = Gtk.Entry()
        self.entry.set_placeholder_text("Yeni kategori adı")
        hbox.pack_start(label, False, False, 0)
        hbox.pack_start(self.entry, True, True, 0)
        box.pack_start(hbox, False, False, 0)
        
        self.show_all()
    
    def get_category_name(self):
        return self.entry.get_text().strip()


class ServerDetailsDialog(Gtk.Dialog):
    """Dialog showing server details"""
    
    def __init__(self, parent, server):
        super().__init__(
            title=server.get('alias', server.get('url', 'Sunucu')),
            transient_for=parent,
            flags=0
        )
        self.add_buttons(Gtk.STOCK_CLOSE, Gtk.ResponseType.CLOSE)
        self.set_default_size(350, 250)
        self.server = server
        
        box = self.get_content_area()
        box.set_spacing(8)
        box.set_margin_top(15)
        box.set_margin_bottom(15)
        box.set_margin_start(15)
        box.set_margin_end(15)
        
        fields = [
            ("URL/IP", server.get('url', '-')),
            ("Port", server.get('port', '-') or '-'),
            ("Kullanıcı", server.get('user', '-') or '-'),
            ("Anahtar/Not", server.get('key', '-') or '-'),
            ("Kategori", server.get('category', '-')),
        ]
        
        for label_text, value in fields:
            hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
            label = Gtk.Label(label=f"<b>{label_text}:</b>")
            label.set_use_markup(True)
            label.set_width_chars(12)
            label.set_xalign(0)
            value_label = Gtk.Label(label=value)
            value_label.set_xalign(0)
            value_label.set_selectable(True)
            hbox.pack_start(label, False, False, 0)
            hbox.pack_start(value_label, True, True, 0)
            box.pack_start(hbox, False, False, 0)
        
        if server.get('notes'):
            notes_label = Gtk.Label(label="<b>Notlar:</b>")
            notes_label.set_use_markup(True)
            notes_label.set_xalign(0)
            box.pack_start(notes_label, False, False, 5)
            
            notes_value = Gtk.Label(label=server.get('notes'))
            notes_value.set_xalign(0)
            notes_value.set_line_wrap(True)
            notes_value.set_selectable(True)
            box.pack_start(notes_value, False, False, 0)
        
        # Copy buttons
        btn_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
        btn_box.set_margin_top(10)
        
        copy_url_btn = Gtk.Button(label="URL Kopyala")
        copy_url_btn.connect("clicked", self.copy_url)
        btn_box.pack_start(copy_url_btn, True, True, 0)
        
        if server.get('user'):
            copy_ssh_btn = Gtk.Button(label="SSH Komutu Kopyala")
            copy_ssh_btn.connect("clicked", self.copy_ssh)
            btn_box.pack_start(copy_ssh_btn, True, True, 0)
        
        box.pack_start(btn_box, False, False, 0)
        
        self.show_all()
    
    def copy_url(self, widget):
        clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
        url = self.server.get('url', '')
        if self.server.get('port'):
            url += f":{self.server['port']}"
        clipboard.set_text(url, -1)
        clipboard.store()
    
    def copy_ssh(self, widget):
        clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
        cmd = f"ssh {self.server.get('user')}@{self.server.get('url')}"
        if self.server.get('port'):
            cmd += f" -p {self.server['port']}"
        if self.server.get('key') and self.server['key'].startswith('~'):
            cmd += f" -i {self.server['key']}"
        clipboard.set_text(cmd, -1)
        clipboard.store()


class ServerIndicator:
    def __init__(self):
        self.data = ensure_config()
        
        self.indicator = AppIndicator3.Indicator.new(
            "server-indicator",
            "network-server-symbolic",
            AppIndicator3.IndicatorCategory.APPLICATION_STATUS
        )
        self.indicator.set_status(AppIndicator3.IndicatorStatus.ACTIVE)
        self.indicator.set_title("Server Indicator")
        self.rebuild_menu()
    
    def rebuild_menu(self):
        """Rebuild the indicator menu"""
        self.data = load_config()
        menu = Gtk.Menu()
        
        # Servers by category
        for category, servers in self.data.get('categories', {}).items():
            if servers:  # Only show categories with servers
                # Category header
                cat_item = Gtk.MenuItem(label=f"━━ {category} ━━")
                cat_item.set_sensitive(False)
                menu.append(cat_item)
                
                # Servers in category
                for server in servers:
                    display = server.get('alias') or server.get('url')
                    if server.get('port'):
                        display += f" :{server['port']}"
                    
                    server_item = Gtk.MenuItem(label=f"  {display}")
                    
                    # Submenu for server actions
                    submenu = Gtk.Menu()
                    
                    # Copy URL
                    copy_item = Gtk.MenuItem(label="URL Kopyala")
                    copy_item.connect("activate", self.copy_to_clipboard, server)
                    submenu.append(copy_item)
                    
                    # Copy SSH command if user exists
                    if server.get('user'):
                        ssh_item = Gtk.MenuItem(label="SSH Komutu Kopyala")
                        ssh_item.connect("activate", self.copy_ssh_command, server)
                        submenu.append(ssh_item)
                    
                    # Show details
                    details_item = Gtk.MenuItem(label="Detaylar...")
                    details_item.connect("activate", self.show_details, server)
                    submenu.append(details_item)
                    
                    submenu.append(Gtk.SeparatorMenuItem())
                    
                    # Edit
                    edit_item = Gtk.MenuItem(label="Düzenle")
                    edit_item.connect("activate", self.edit_server, server, category)
                    submenu.append(edit_item)
                    
                    # Delete
                    delete_item = Gtk.MenuItem(label="Sil")
                    delete_item.connect("activate", self.delete_server, server, category)
                    submenu.append(delete_item)
                    
                    submenu.show_all()
                    server_item.set_submenu(submenu)
                    menu.append(server_item)
        
        # Separator
        menu.append(Gtk.SeparatorMenuItem())
        
        # Add server
        add_item = Gtk.MenuItem(label="➕ Sunucu Ekle")
        add_item.connect("activate", self.add_server)
        menu.append(add_item)
        
        # Add category
        add_cat_item = Gtk.MenuItem(label="📁 Kategori Ekle")
        add_cat_item.connect("activate", self.add_category)
        menu.append(add_cat_item)
        
        # Manage categories
        manage_cat_item = Gtk.MenuItem(label="🗂️ Kategorileri Yönet")
        manage_cat_item.connect("activate", self.manage_categories)
        menu.append(manage_cat_item)
        
        menu.append(Gtk.SeparatorMenuItem())
        
        # Export
        export_item = Gtk.MenuItem(label="📤 Export")
        export_item.connect("activate", self.export_config)
        menu.append(export_item)
        
        # Import
        import_item = Gtk.MenuItem(label="📥 Import")
        import_item.connect("activate", self.import_config)
        menu.append(import_item)
        
        menu.append(Gtk.SeparatorMenuItem())
        
        # Quit
        quit_item = Gtk.MenuItem(label="Çıkış")
        quit_item.connect("activate", Gtk.main_quit)
        menu.append(quit_item)
        
        menu.show_all()
        self.indicator.set_menu(menu)
    
    def copy_to_clipboard(self, widget, server):
        clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
        url = server.get('url', '')
        if server.get('port'):
            url += f":{server['port']}"
        clipboard.set_text(url, -1)
        clipboard.store()
    
    def copy_ssh_command(self, widget, server):
        clipboard = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)
        cmd = f"ssh {server.get('user')}@{server.get('url')}"
        if server.get('port'):
            cmd += f" -p {server['port']}"
        if server.get('key') and server['key'].startswith('~'):
            cmd += f" -i {server['key']}"
        clipboard.set_text(cmd, -1)
        clipboard.store()
    
    def show_details(self, widget, server):
        dialog = ServerDetailsDialog(None, server)
        dialog.run()
        dialog.destroy()
    
    def add_server(self, widget):
        categories = list(self.data.get('categories', {}).keys())
        if not categories:
            categories = ['Uncategorized']
            self.data['categories'] = {'Uncategorized': []}
        
        dialog = AddServerDialog(None, categories)
        response = dialog.run()
        
        if response == Gtk.ResponseType.OK:
            server = dialog.get_server_data()
            if server['url']:  # URL is required
                category = server['category']
                if category not in self.data['categories']:
                    self.data['categories'][category] = []
                self.data['categories'][category].append(server)
                save_config(self.data)
                self.rebuild_menu()
        
        dialog.destroy()
    
    def edit_server(self, widget, server, old_category):
        categories = list(self.data.get('categories', {}).keys())
        dialog = AddServerDialog(None, categories, server)
        response = dialog.run()
        
        if response == Gtk.ResponseType.OK:
            new_data = dialog.get_server_data()
            if new_data['url']:
                # Remove from old category
                self.data['categories'][old_category].remove(server)
                # Add to new category
                new_category = new_data['category']
                if new_category not in self.data['categories']:
                    self.data['categories'][new_category] = []
                self.data['categories'][new_category].append(new_data)
                save_config(self.data)
                self.rebuild_menu()
        
        dialog.destroy()
    
    def delete_server(self, widget, server, category):
        dialog = Gtk.MessageDialog(
            transient_for=None,
            flags=0,
            message_type=Gtk.MessageType.QUESTION,
            buttons=Gtk.ButtonsType.YES_NO,
            text=f"'{server.get('alias') or server.get('url')}' silinsin mi?"
        )
        response = dialog.run()
        dialog.destroy()
        
        if response == Gtk.ResponseType.YES:
            self.data['categories'][category].remove(server)
            save_config(self.data)
            self.rebuild_menu()
    
    def add_category(self, widget):
        dialog = AddCategoryDialog(None)
        response = dialog.run()
        
        if response == Gtk.ResponseType.OK:
            name = dialog.get_category_name()
            if name and name not in self.data.get('categories', {}):
                if 'categories' not in self.data:
                    self.data['categories'] = {}
                self.data['categories'][name] = []
                save_config(self.data)
                self.rebuild_menu()
        
        dialog.destroy()
    
    def manage_categories(self, widget):
        dialog = Gtk.Dialog(
            title="Kategorileri Yönet",
            transient_for=None,
            flags=0
        )
        dialog.add_buttons(Gtk.STOCK_CLOSE, Gtk.ResponseType.CLOSE)
        dialog.set_default_size(300, 200)
        
        box = dialog.get_content_area()
        box.set_spacing(10)
        box.set_margin_top(10)
        box.set_margin_bottom(10)
        box.set_margin_start(10)
        box.set_margin_end(10)
        
        label = Gtk.Label(label="Boş kategorileri silmek için seçin:")
        label.set_xalign(0)
        box.pack_start(label, False, False, 0)
        
        for category, servers in list(self.data.get('categories', {}).items()):
            hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
            cat_label = Gtk.Label(label=f"{category} ({len(servers)} sunucu)")
            cat_label.set_xalign(0)
            hbox.pack_start(cat_label, True, True, 0)
            
            if not servers:  # Only allow deleting empty categories
                del_btn = Gtk.Button(label="Sil")
                del_btn.connect("clicked", self.delete_category, category, dialog)
                hbox.pack_start(del_btn, False, False, 0)
            
            box.pack_start(hbox, False, False, 0)
        
        dialog.show_all()
        dialog.run()
        dialog.destroy()
    
    def delete_category(self, widget, category, parent_dialog):
        if category in self.data['categories'] and not self.data['categories'][category]:
            del self.data['categories'][category]
            save_config(self.data)
            self.rebuild_menu()
            parent_dialog.destroy()
            self.manage_categories(None)
    
    def export_config(self, widget):
        """Export config to a file"""
        dialog = Gtk.FileChooserDialog(
            title="Export - Kaydet",
            action=Gtk.FileChooserAction.SAVE,
        )
        dialog.add_buttons(
            Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
            Gtk.STOCK_SAVE, Gtk.ResponseType.OK
        )
        dialog.set_do_overwrite_confirmation(True)
        dialog.set_current_name("servers-backup.json")
        
        # Add JSON filter
        filter_json = Gtk.FileFilter()
        filter_json.set_name("JSON files")
        filter_json.add_pattern("*.json")
        dialog.add_filter(filter_json)
        
        response = dialog.run()
        
        if response == Gtk.ResponseType.OK:
            filename = dialog.get_filename()
            if not filename.endswith('.json'):
                filename += '.json'
            try:
                with open(filename, 'w') as f:
                    json.dump(self.data, f, indent=2, ensure_ascii=False)
                self.show_message("Başarılı", f"Export tamamlandı:\n{filename}")
            except Exception as e:
                self.show_message("Hata", f"Export başarısız:\n{str(e)}", Gtk.MessageType.ERROR)
        
        dialog.destroy()
    
    def import_config(self, widget):
        """Import config from a file"""
        dialog = Gtk.FileChooserDialog(
            title="Import - Dosya Seç",
            action=Gtk.FileChooserAction.OPEN,
        )
        dialog.add_buttons(
            Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
            Gtk.STOCK_OPEN, Gtk.ResponseType.OK
        )
        
        # Add JSON filter
        filter_json = Gtk.FileFilter()
        filter_json.set_name("JSON files")
        filter_json.add_pattern("*.json")
        dialog.add_filter(filter_json)
        
        response = dialog.run()
        
        if response == Gtk.ResponseType.OK:
            filename = dialog.get_filename()
            dialog.destroy()
            
            # Ask merge or replace
            merge_dialog = Gtk.MessageDialog(
                transient_for=None,
                flags=0,
                message_type=Gtk.MessageType.QUESTION,
                buttons=Gtk.ButtonsType.NONE,
                text="Nasıl import edilsin?"
            )
            merge_dialog.format_secondary_text(
                "Birleştir: Mevcut verilerin üzerine ekler\n"
                "Değiştir: Mevcut verileri tamamen siler"
            )
            merge_dialog.add_button("İptal", Gtk.ResponseType.CANCEL)
            merge_dialog.add_button("Birleştir", Gtk.ResponseType.YES)
            merge_dialog.add_button("Değiştir", Gtk.ResponseType.NO)
            
            merge_response = merge_dialog.run()
            merge_dialog.destroy()
            
            if merge_response in (Gtk.ResponseType.YES, Gtk.ResponseType.NO):
                try:
                    with open(filename, 'r') as f:
                        imported_data = json.load(f)
                    
                    if merge_response == Gtk.ResponseType.NO:
                        # Replace
                        self.data = imported_data
                    else:
                        # Merge
                        for category, servers in imported_data.get('categories', {}).items():
                            if category not in self.data['categories']:
                                self.data['categories'][category] = []
                            # Add servers that don't exist (by URL)
                            existing_urls = {s.get('url') for s in self.data['categories'][category]}
                            for server in servers:
                                if server.get('url') not in existing_urls:
                                    self.data['categories'][category].append(server)
                    
                    save_config(self.data)
                    self.rebuild_menu()
                    self.show_message("Başarılı", "Import tamamlandı!")
                except json.JSONDecodeError:
                    self.show_message("Hata", "Geçersiz JSON dosyası!", Gtk.MessageType.ERROR)
                except Exception as e:
                    self.show_message("Hata", f"Import başarısız:\n{str(e)}", Gtk.MessageType.ERROR)
        else:
            dialog.destroy()
    
    def show_message(self, title, message, msg_type=Gtk.MessageType.INFO):
        """Show a message dialog"""
        dialog = Gtk.MessageDialog(
            transient_for=None,
            flags=0,
            message_type=msg_type,
            buttons=Gtk.ButtonsType.OK,
            text=title
        )
        dialog.format_secondary_text(message)
        dialog.run()
        dialog.destroy()


def main():
    indicator = ServerIndicator()
    Gtk.main()


if __name__ == "__main__":
    main()
