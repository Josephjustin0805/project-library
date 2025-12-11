import pytest
import sys
import os
import json
import tempfile

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from storage import MediaStorage

@pytest.fixture
def temp_storage():
    """Create temporary storage for testing"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name
    
    storage = MediaStorage(temp_file)
    yield storage
    
    # Cleanup
    if os.path.exists(temp_file):
        os.remove(temp_file)

def test_create_media(temp_storage):
    """Test creating a new media item"""
    media = temp_storage.create_media(
        name="Test Book",
        publication_date="2024-01-01",
        author="Test Author",
        category="Book"
    )
    
    assert media['name'] == "Test Book"
    assert media['author'] == "Test Author"
    assert media['category'] == "Book"
    assert media['publication_date'] == "2024-01-01"
    assert media['id'] == 1
    
    # Verify it's in storage
    all_media = temp_storage.get_all_media()
    assert len(all_media) == 1
    assert all_media[0]['name'] == "Test Book"

def test_delete_media(temp_storage):
    """Test deleting a media item"""
    # Create a media item
    media = temp_storage.create_media(
        name="To Delete",
        publication_date="2024-01-01",
        author="Author",
        category="Book"
    )
    
    media_id = media['id']
    
    # Delete it
    result = temp_storage.delete_media(media_id)
    assert result == True
    
    # Verify it's gone
    assert len(temp_storage.get_all_media()) == 0
    assert temp_storage.get_media_by_id(media_id) is None
    
    # Try deleting non-existent item
    result = temp_storage.delete_media(999)
    assert result == False

def test_get_media_by_category(temp_storage):
    """Test filtering media by category"""
    # Create multiple items
    temp_storage.create_media("Book 1", "2024-01-01", "Author 1", "Book")
    temp_storage.create_media("Film 1", "2024-01-02", "Director 1", "Film")
    temp_storage.create_media("Book 2", "2024-01-03", "Author 2", "Book")
    temp_storage.create_media("Magazine 1", "2024-01-04", "Editor 1", "Magazine")
    
    # Filter by category
    books = temp_storage.get_media_by_category("Book")
    assert len(books) == 2
    assert all(item['category'] == "Book" for item in books)
    
    films = temp_storage.get_media_by_category("Film")
    assert len(films) == 1
    assert films[0]['name'] == "Film 1"
    
    magazines = temp_storage.get_media_by_category("Magazine")
    assert len(magazines) == 1

def test_search_media_by_name(temp_storage):
    """Test searching media by exact name"""
    temp_storage.create_media("The Great Gatsby", "1925-04-10", "F. Scott Fitzgerald", "Book")
    temp_storage.create_media("1984", "1949-06-08", "George Orwell", "Book")
    
    # Exact match (case insensitive)
    result = temp_storage.search_media_by_name("The Great Gatsby")
    assert result is not None
    assert result['name'] == "The Great Gatsby"
    assert result['author'] == "F. Scott Fitzgerald"
    
    # Case insensitive search
    result = temp_storage.search_media_by_name("the great gatsby")
    assert result is not None
    
    # Non-existent
    result = temp_storage.search_media_by_name("Non Existent Book")
    assert result is None

def test_persistence(temp_storage):
    """Test that data persists to file"""
    # Add data
    temp_storage.create_media("Persistent Book", "2024-01-01", "Author", "Book")
    
    filepath = temp_storage.filepath
    
    # Create new storage instance with same file
    new_storage = MediaStorage(filepath)
    
    # Data should be loaded
    all_media = new_storage.get_all_media()
    assert len(all_media) == 1
    assert all_media[0]['name'] == "Persistent Book"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])