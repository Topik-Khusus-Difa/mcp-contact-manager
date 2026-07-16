import asyncio
from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
import mcp.types as types
from database import MongoDBManager

# 1. Inisialisasi Server MCP
server = Server("contact-manager-mcp")
db_manager = MongoDBManager()

# 2. Daftarkan "Tools" (Alat yang bisa dipakai AI)
@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="cari_kontak_nama",
            description="Mencari data kontak karyawan berdasarkan nama",
            inputSchema={
                "type": "object",
                "properties": {
                    "nama": {"type": "string", "description": "Nama karyawan yang dicari"},
                },
                "required": ["nama"],
            },
        ),
        types.Tool(
            name="cari_kontak_departemen",
            description="Mencari semua kontak karyawan di dalam departemen tertentu",
            inputSchema={
                "type": "object",
                "properties": {
                    "departemen": {"type": "string", "description": "Nama departemen (misal: IT, HR, Sales)"},
                },
                "required": ["departemen"],
            },
        ),
        types.Tool(
            name="tambah_kontak",
            description="Menambahkan data kontak karyawan baru",
            inputSchema={
                "type": "object",
                "properties": {
                    "nama": {"type": "string", "description": "Nama lengkap karyawan"},
                    "email": {"type": "string", "description": "Alamat email karyawan"},
                    "departemen": {"type": "string", "description": "Departemen tempat karyawan bekerja"},
                    "telepon": {"type": "string", "description": "Nomor telepon karyawan"},
                },
                "required": ["nama", "email", "departemen", "telepon"],
            },
        )
    ]

# 3. Logika apa yang terjadi saat AI memanggil tool tersebut
@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    if name == "cari_kontak_nama":
        nama = arguments.get("nama")
        contact = db_manager.get_contact_by_name(nama)
        
        if contact:
            # Hapus _id agar mudah dibaca sebagai teks
            contact.pop('_id', None)
            return [types.TextContent(type="text", text=f"Kontak ditemukan: {str(contact)}")]
        else:
            return [types.TextContent(type="text", text=f"Kontak dengan nama '{nama}' tidak ditemukan.")]

    elif name == "cari_kontak_departemen":
        departemen = arguments.get("departemen")
        contacts = db_manager.get_contacts_by_department(departemen)
        
        if contacts:
            for c in contacts:
                c.pop('_id', None)
            return [types.TextContent(type="text", text=f"Ditemukan {len(contacts)} kontak di departemen {departemen}:\n{str(contacts)}")]
        else:
            return [types.TextContent(type="text", text=f"Tidak ada kontak di departemen '{departemen}'.")]

    elif name == "tambah_kontak":
        nama = arguments.get("nama")
        email = arguments.get("email")
        departemen = arguments.get("departemen")
        telepon = arguments.get("telepon")
        
        try:
            inserted_id = db_manager.add_contact(nama, email, departemen, telepon)
            return [types.TextContent(type="text", text=f"Berhasil menambahkan kontak {nama} dengan ID: {inserted_id}")]
        except Exception as e:
            return [types.TextContent(type="text", text=f"Gagal menambahkan kontak: {str(e)}")]
    
    raise ValueError(f"Tool tidak ditemukan: {name}")

# 4. Menjalankan server menggunakan standar I/O
async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="contact-manager-mcp",
                server_version="0.1.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    asyncio.run(main())
