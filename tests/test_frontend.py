import pytest
import sys
import os
import tkinter as tk
from unittest.mock import Mock, patch

# Add frontend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'frontend'))

from gui import LibraryGUI

@pytest.fixture
def gui_app():
    """Create GUI application for testing"""
    root = tk.Tk()
    app = LibraryGUI(root)
    yield app
    root.destroy()

def test_gui_initialization(gui_app):
    """Test that GUI initializes properly"""
    assert gui_app.root is not None
    assert gui_app.api_url == "http://127.0.0.1:5000"
    assert gui_app.selected_media_id is None
    assert gui_app.media_tree is not None
    assert gui_app.details_text is not None

def test_populate_tree(gui_app):
    """Test populating the treeview with data"""
    test_data = [
        {
            'id': 1,
            'name': 'Test Book',
            'author': 'Test Author',
            'category': 'Book',
            'publication_date': '2024-01-01'
        },
        {
            'id': 2,
            'name': 'Test Film',
            'author': 'Test Director',
            'category': 'Film',
            'publication_date': '2024-01-02'
        }
    ]
    
    gui_app.populate_tree(test_data)
    
    # Check that items were added
    children = gui_app.media_tree.get_children()
    assert len(children) == 2
    
    # Check first item values
    first_item = gui_app.media_tree.item(children[0])
    assert first_item['values'][1] == 'Test Book'

def test_search_validation(gui_app):
    """Test search input validation"""
    # Empty search should show warning
    gui_app.search_var.set("")
    
    with patch('tkinter.messagebox.showwarning') as mock_warning:
        gui_app.search_media()
        mock_warning.assert_called_once()

def test_category_filter_validation(gui_app):
    """Test category filter validation"""
    # No category selected should show warning
    gui_app.category_var.set("")
    
    with patch('tkinter.messagebox.showwarning') as mock_warning:
        gui_app.filter_by_category()
        mock_warning.assert_called_once()

def test_delete_without_selection(gui_app):
    """Test delete without selecting an item"""
    gui_app.selected_media_id = None
    
    with patch('tkinter.messagebox.showwarning') as mock_warning:
        gui_app.delete_selected()
        mock_warning.assert_called_once()

def test_status_bar_updates(gui_app):
    """Test that status bar can be updated"""
    test_message = "Test status message"
    gui_app.status_var.set(test_message)
    assert gui_app.status_var.get() == test_message

if __name__ == "__main__":
    pytest.main([__file__, "-v"])