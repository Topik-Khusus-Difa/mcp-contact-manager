import pytest
from database import MongoDBManager

@pytest.fixture(scope="module")
def db():
    # Gunakan database terpisah untuk testing agar tidak mengganggu data asli
    manager = MongoDBManager(db_name="mcp_contact_test_db")
    manager.clear_database() # Bersihkan data sebelum test
    yield manager
    manager.clear_database() # Bersihkan data setelah test selesai

def test_add_and_get_contact(db):
    db.add_contact("Budi Santoso", "budi@example.com", "IT", "081234567890")
    
    contact = db.get_contact_by_name("Budi")
    assert contact is not None
    assert contact["email"] == "budi@example.com"
    assert contact["department"] == "IT"

def test_get_contacts_by_department(db):
    db.add_contact("Siti Aminah", "siti@example.com", "HR", "089876543210")
    db.add_contact("Agus Setiawan", "agus@example.com", "HR", "087654321098")
    
    hr_contacts = db.get_contacts_by_department("HR")
    assert len(hr_contacts) == 2

def test_delete_contact(db):
    db.add_contact("Joko", "joko@example.com", "Sales", "08111222333")
    
    assert db.get_contact_by_name("Joko") is not None
    
    db.delete_contact("Joko")
    
    assert db.get_contact_by_name("Joko") is None
