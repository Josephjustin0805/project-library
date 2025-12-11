import json
import os
from datetime import datetime

class MediaStorage:
    def __init__(self, filepath='data/media.json'):
        self.filepath = filepath
        self.data = []
        self.next_id = 1
        self.load_data()
    
    def load_data(self):
        """Load data from JSON file"""
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r') as f:
                    self.data = json.load(f)
                    if self.data:
                        self.next_id = max(item['id'] for item in self.data) + 1
            except (json.JSONDecodeError, KeyError):
                self.data = []
                self.next_id = 1
        else:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
            self.save_data()
    
    def save_data(self):
        """Save data to JSON file"""
        with open(self.filepath, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def get_all_media(self):
        """Get all media items"""
        return self.data
    
    def get_media_by_category(self, category):
        """Get media items by category"""
        return [item for item in self.data if item['category'].lower() == category.lower()]
    
    def search_media_by_name(self, name):
        """Search media by exact name"""
        for item in self.data:
            if item['name'].lower() == name.lower():
                return item
        return None
    
    def get_media_by_id(self, media_id):
        """Get media item by ID"""
        for item in self.data:
            if item['id'] == media_id:
                return item
        return None
    
    def create_media(self, name, publication_date, author, category):
        """Create a new media item"""
        new_item = {
            'id': self.next_id,
            'name': name,
            'publication_date': publication_date,
            'author': author,
            'category': category
        }
        self.data.append(new_item)
        self.next_id += 1
        self.save_data()
        return new_item
    
    def delete_media(self, media_id):
        """Delete a media item by ID"""
        initial_length = len(self.data)
        self.data = [item for item in self.data if item['id'] != media_id]
        
        if len(self.data) < initial_length:
            self.save_data()
            return True
        return False