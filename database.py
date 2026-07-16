import pymongo
from pymongo.errors import ConnectionFailure

class MongoDBManager:
    def __init__(self, uri="mongodb://localhost:27017/", db_name="mcp_contact_db"):
        self.client = pymongo.MongoClient(uri, serverSelectionTimeoutMS=5000)
        self.db = self.client[db_name]
        self.collection = self.db["contacts"]
        
        # Test connection
        try:
            self.client.admin.command('ping')
            print("Berhasil terhubung ke MongoDB!")
        except ConnectionFailure:
            print("Gagal terhubung ke MongoDB. Pastikan server MongoDB berjalan.")

    def add_contact(self, name, email, department, phone):
        """Menambahkan kontak karyawan baru"""
        contact_data = {
            "name": name,
            "email": email,
            "department": department,
            "phone": phone
        }
        result = self.collection.insert_one(contact_data)
        return str(result.inserted_id)

    def get_contact_by_name(self, name):
        """Mencari kontak berdasarkan nama (case-insensitive partial match)"""
        return self.collection.find_one({"name": {"$regex": name, "$options": "i"}})
        
    def get_contacts_by_department(self, department):
        """Mencari semua kontak di departemen tertentu"""
        cursor = self.collection.find({"department": {"$regex": department, "$options": "i"}})
        return list(cursor)

    def delete_contact(self, name):
        """Menghapus kontak berdasarkan nama"""
        result = self.collection.delete_one({"name": name})
        return result.deleted_count > 0

    def clear_database(self):
        """Menghapus semua data (hanya untuk testing)"""
        self.collection.delete_many({})
