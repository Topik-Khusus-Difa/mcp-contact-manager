import sys
import os

from database import MongoDBManager

def main():
    try:
        db = MongoDBManager()
        contact_id = db.add_contact(
            name="Siti",
            email="siti@kantor.com",
            department="HR",
            phone="081234567"
        )
        print(f"Karyawan 'Siti' berhasil ditambahkan dengan ID: {contact_id}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
