# AI CRM & Contact Manager MCP

Proyek ini adalah implementasi **Model Context Protocol (MCP)** menggunakan **Python** untuk menghubungkan AI (seperti GitHub Copilot/Claude) dengan database **MongoDB**. Proyek ini difokuskan pada Sistem Manajemen Kontak/Karyawan, memungkinkan AI untuk mengelola dan mencari data karyawan secara langsung.

## 🚀 Fitur Utama
- **MongoDB Integration**: Penyimpanan data kontak karyawan (Nama, Email, Departemen, Telepon).
- **Automated Testing**: Pengujian koneksi dan fungsi CRUD menggunakan `pytest`.
- **MCP Protocol**: Menyediakan *tools* (`cari_kontak_nama`, `cari_kontak_departemen`, `tambah_kontak`) agar AI bisa berinteraksi dengan database.

## 📁 Struktur Folder
- `database.py`: Logika koneksi dan fungsi CRUD ke MongoDB.
- `server.py`: Implementasi server MCP untuk mengekspos *tools* ke AI Client.
- `test_database.py`: Script pengujian otomatis.

## 🛠️ Persiapan Lingkungan

1. **Instalasi MongoDB**: Pastikan MongoDB sudah terinstal dan berjalan di port `27017`.
2. **Instalasi Library**:
   ```bash
   py -m pip install pymongo pytest mcp
   ```

## 🧪 Cara Menjalankan Testing
Sebelum menggunakan server, pastikan logika database berfungsi:
```bash
py -m pytest test_database.py
```

## 🤖 Integrasi dengan VS Code (Copilot)
Tambahkan konfigurasi berikut pada `.vscode/settings.json` di VS Code Anda:

```json
{
    "mcp.servers": {
        "contact-manager-mcp": {
            "command": "py",
            "args": ["c:/Users/DIFFA/Downloads/mcp-contact-manager/server.py"]
        }
    }
}
```
