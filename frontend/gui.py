import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests
from datetime import datetime

class LibraryGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1200x750")
        self.api_url = "http://127.0.0.1:5000"
        
        # Selected media ID
        self.selected_media_id = None
        
        # Configure colors and styles
        self.setup_styles()
        self.create_widgets()
    
    def setup_styles(self):
        """Configure custom styles"""
        # Set color scheme
        self.bg_color = "#f0f4f8"
        self.primary_color = "#2563eb"
        self.secondary_color = "#4f46e5"
        self.success_color = "#10b981"
        self.danger_color = "#ef4444"
        self.dark_color = "#1e293b"
        self.card_color = "#ffffff"
        
        self.root.configure(bg=self.bg_color)
        
        # Configure ttk styles
        style = ttk.Style()
        style.theme_use('clam')
        
        # Frame styles
        style.configure('Card.TFrame', background=self.card_color, relief='flat')
        style.configure('Main.TFrame', background=self.bg_color)
        
        # Label styles
        style.configure('Title.TLabel', 
                       background=self.bg_color,
                       foreground=self.dark_color,
                       font=('Segoe UI', 20, 'bold'))
        
        style.configure('Card.TLabel',
                       background=self.card_color,
                       foreground=self.dark_color,
                       font=('Segoe UI', 10))
        
        style.configure('Header.TLabel',
                       background=self.card_color,
                       foreground=self.dark_color,
                       font=('Segoe UI', 11, 'bold'))
        
        # Button styles
        style.configure('Primary.TButton',
                       background=self.primary_color,
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=0,
                       focuscolor='none',
                       padding=(20, 10))
        
        style.map('Primary.TButton',
                 background=[('active', self.secondary_color)])
        
        style.configure('Success.TButton',
                       background=self.success_color,
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=0,
                       padding=(20, 10))
        
        style.configure('Danger.TButton',
                       background=self.danger_color,
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       borderwidth=0,
                       padding=(20, 10))
        
        # Entry and Combobox styles
        style.configure('Custom.TEntry',
                       fieldbackground='white',
                       font=('Segoe UI', 10),
                       padding=8)
        
        style.configure('Custom.TCombobox',
                       fieldbackground='white',
                       background=self.primary_color,
                       font=('Segoe UI', 10),
                       padding=8)
        
        # LabelFrame style
        style.configure('Card.TLabelframe',
                       background=self.card_color,
                       foreground=self.dark_color,
                       font=('Segoe UI', 11, 'bold'),
                       borderwidth=2,
                       relief='flat')
        
        style.configure('Card.TLabelframe.Label',
                       background=self.card_color,
                       foreground=self.primary_color,
                       font=('Segoe UI', 12, 'bold'))
        
        # Treeview style
        style.configure('Custom.Treeview',
                       background='white',
                       foreground=self.dark_color,
                       fieldbackground='white',
                       font=('Segoe UI', 10),
                       rowheight=30)
        
        style.configure('Custom.Treeview.Heading',
                       background=self.primary_color,
                       foreground='white',
                       font=('Segoe UI', 10, 'bold'),
                       relief='flat')
        
        style.map('Custom.Treeview',
                 background=[('selected', self.primary_color)],
                 foreground=[('selected', 'white')])
    
    def create_widgets(self):
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="20", style='Main.TFrame')
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Header Section
        header_frame = ttk.Frame(main_frame, style='Main.TFrame')
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Title with icon
        title_label = ttk.Label(header_frame, 
                               text="Library Management System", 
                               style='Title.TLabel')
        title_label.pack(side=tk.LEFT)
        
        # Subtitle
        subtitle = ttk.Label(header_frame,
                            text="Manage your books, films, and magazines",
                            font=('Segoe UI', 10),
                            foreground='#64748b',
                            background=self.bg_color)
        subtitle.pack(side=tk.LEFT, padx=(15, 0))
        
        # Control Panel Card
        control_frame = ttk.LabelFrame(main_frame, 
                                      text="  🎛 Controls  ",
                                      padding="20",
                                      style='Card.TLabelframe')
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Button row 1 - Main actions
        btn_row1 = ttk.Frame(control_frame, style='Card.TFrame')
        btn_row1.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 12))
        
        show_all_btn = ttk.Button(btn_row1, 
                                  text="Show All Media",
                                  command=self.show_all_media,
                                  style='Primary.TButton')
        show_all_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Category filter section
        ttk.Label(btn_row1, 
                 text="Filter by Category:",
                 style='Card.TLabel').pack(side=tk.LEFT, padx=(20, 8))
        
        self.category_var = tk.StringVar()
        category_combo = ttk.Combobox(btn_row1, 
                                      textvariable=self.category_var,
                                      values=["Book", "Film", "Magazine"],
                                      state="readonly",
                                      width=18,
                                      font=('Segoe UI', 10))
        category_combo.pack(side=tk.LEFT, padx=(0, 10))
        
        filter_btn = ttk.Button(btn_row1,
                               text="Filter",
                               command=self.filter_by_category,
                               style='Primary.TButton')
        filter_btn.pack(side=tk.LEFT)
        
        # Button row 2 - Search
        btn_row2 = ttk.Frame(control_frame, style='Card.TFrame')
        btn_row2.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 12))
        
        ttk.Label(btn_row2,
                 text="Search by Name:",
                 style='Card.TLabel').pack(side=tk.LEFT, padx=(0, 8))
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(btn_row2,
                                textvariable=self.search_var,
                                width=35,
                                font=('Segoe UI', 10))
        search_entry.pack(side=tk.LEFT, padx=(0, 10), ipady=6)
        
        search_btn = ttk.Button(btn_row2,
                               text="🔎 Search",
                               command=self.search_media,
                               style='Primary.TButton')
        search_btn.pack(side=tk.LEFT)
        
        # Button row 3 - Add/Delete/Refresh
        btn_row3 = ttk.Frame(control_frame, style='Card.TFrame')
        btn_row3.grid(row=2, column=0, sticky=(tk.W, tk.E))
        
        add_btn = ttk.Button(btn_row3,
                            text="Add New Media",
                            command=self.open_add_dialog,
                            style='Success.TButton')
        add_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        delete_btn = ttk.Button(btn_row3,
                               text="🗑 Delete Selected",
                               command=self.delete_selected,
                               style='Danger.TButton')
        delete_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        refresh_btn = ttk.Button(btn_row3,
                                text="Refresh",
                                command=self.show_all_media,
                                style='Primary.TButton')
        refresh_btn.pack(side=tk.LEFT)
        
        # Content area with two panels
        content_frame = ttk.Frame(main_frame, style='Main.TFrame')
        content_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        content_frame.columnconfigure(0, weight=2)
        content_frame.columnconfigure(1, weight=1)
        content_frame.rowconfigure(0, weight=1)
        
        # Media List Card
        list_frame = ttk.LabelFrame(content_frame,
                                   text="  Media Library  ",
                                   padding="15",
                                   style='Card.TLabelframe')
        list_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 15))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Treeview with scrollbar
        tree_container = ttk.Frame(list_frame, style='Card.TFrame')
        tree_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tree_container.columnconfigure(0, weight=1)
        tree_container.rowconfigure(0, weight=1)
        
        tree_scroll = ttk.Scrollbar(tree_container)
        tree_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.media_tree = ttk.Treeview(tree_container,
                                       columns=("ID", "Name", "Author", "Category", "Date"),
                                       show="headings",
                                       yscrollcommand=tree_scroll.set,
                                       style='Custom.Treeview')
        tree_scroll.config(command=self.media_tree.yview)
        
        # Configure columns
        self.media_tree.heading("ID", text="ID")
        self.media_tree.heading("Name", text="Name")
        self.media_tree.heading("Author", text="Author")
        self.media_tree.heading("Category", text="Category")
        self.media_tree.heading("Date", text="Publication Date")
        
        self.media_tree.column("ID", width=50, anchor=tk.CENTER)
        self.media_tree.column("Name", width=250)
        self.media_tree.column("Author", width=180)
        self.media_tree.column("Category", width=120, anchor=tk.CENTER)
        self.media_tree.column("Date", width=130, anchor=tk.CENTER)
        
        self.media_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.media_tree.bind('<<TreeviewSelect>>', self.on_item_select)
        
        # Details Card
        details_frame = ttk.LabelFrame(content_frame,
                                      text="  Media Details  ",
                                      padding="15",
                                      style='Card.TLabelframe')
        details_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Details text with custom styling
        self.details_text = scrolledtext.ScrolledText(details_frame,
                                                      wrap=tk.WORD,
                                                      width=35,
                                                      height=20,
                                                      font=('Segoe UI', 10),
                                                      bg='white',
                                                      fg=self.dark_color,
                                                      relief='flat',
                                                      padx=15,
                                                      pady=15,
                                                      borderwidth=0)
        self.details_text.pack(fill=tk.BOTH, expand=True)
        
        # Initial message in details
        welcome_msg = """
        
        
        Welcome!
        
        Select a media item from the 
        list to view its details here.
        
        Use the controls above to:
        • Browse all media
        • Filter by category
        • Search by name
        • Add new items
        • Delete items
        """
        self.details_text.insert(1.0, welcome_msg)
        self.details_text.config(state=tk.DISABLED)
        
        # Status bar with styling
        status_frame = ttk.Frame(main_frame, style='Card.TFrame', relief='flat')
        status_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(15, 0))
        
        self.status_var = tk.StringVar()
        self.status_var.set("✓ Ready - Backend: http://127.0.0.1:5000")
        
        status_bar = ttk.Label(status_frame,
                              textvariable=self.status_var,
                              font=('Segoe UI', 9),
                              foreground='#64748b',
                              background=self.card_color,
                              padding=(15, 10))
        status_bar.pack(fill=tk.X)
        
        # Load initial data
        self.show_all_media()
    
    def show_all_media(self):
        """Display all media items"""
        try:
            response = requests.get(f"{self.api_url}/media")
            if response.status_code == 200:
                media_list = response.json()
                self.populate_tree(media_list)
                self.status_var.set(f"✓ Loaded {len(media_list)} media items successfully")
            else:
                messagebox.showerror("Error", "Failed to load media")
        except requests.exceptions.ConnectionError:
            messagebox.showerror("Connection Error",
                               "Cannot connect to backend server.\nPlease start the Flask server first.")
            self.status_var.set("✗ Connection Error - Backend not running")
    
    def filter_by_category(self):
        """Filter media by category"""
        category = self.category_var.get()
        if not category:
            messagebox.showwarning("Warning", "Please select a category first")
            return
        
        try:
            response = requests.get(f"{self.api_url}/media/category/{category}")
            if response.status_code == 200:
                media_list = response.json()
                self.populate_tree(media_list)
                self.status_var.set(f"✓ Found {len(media_list)} items in category '{category}'")
            else:
                messagebox.showerror("Error", "Failed to filter media")
        except requests.exceptions.ConnectionError:
            messagebox.showerror("Connection Error", "Cannot connect to backend server")
    
    def search_media(self):
        """Search media by name"""
        name = self.search_var.get().strip()
        if not name:
            messagebox.showwarning("Warning", "Please enter a search term")
            return
        
        try:
            response = requests.get(f"{self.api_url}/media/search/{name}")
            if response.status_code == 200:
                media = response.json()
                self.populate_tree([media])
                self.status_var.set(f"✓ Found: {media['name']}")
            else:
                messagebox.showinfo("Not Found", f"No media found with name '{name}'")
                self.status_var.set("✗ No results found")
        except requests.exceptions.ConnectionError:
            messagebox.showerror("Connection Error", "Cannot connect to backend server")
    
    def populate_tree(self, media_list):
        """Populate treeview with media list"""
        # Clear existing items
        for item in self.media_tree.get_children():
            self.media_tree.delete(item)
        
        # Add new items with alternating row colors
        for idx, media in enumerate(media_list):
            tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
            self.media_tree.insert('', tk.END, values=(
                media['id'],
                media['name'],
                media['author'],
                media['category'],
                media['publication_date']
            ), tags=(tag,))
        
        # Configure row colors
        self.media_tree.tag_configure('evenrow', background='#f8fafc')
        self.media_tree.tag_configure('oddrow', background='white')
    
    def on_item_select(self, event):
        """Handle item selection"""
        selection = self.media_tree.selection()
        if selection:
            item = self.media_tree.item(selection[0])
            values = item['values']
            self.selected_media_id = values[0]
            
            # Display details with nice formatting
            self.details_text.config(state=tk.NORMAL)
            self.details_text.delete(1.0, tk.END)
            
            # Get category emoji
            category_emoji = {
                'Book': '📚',
                'Film': '🎬',
                'Magazine': '📰'
            }.get(values[3], '📄')
            
            details = f"""
{category_emoji} MEDIA DETAILS
{'═' * 35}

ID
   {values[0]}

Title
   {values[1]}

Author/Creator
   {values[2]}

Category
   {values[3]}

Publication Date
   {values[4]}

{'─' * 35}

Click 'Delete Selected' to remove
this item from the library.
"""
            self.details_text.insert(1.0, details)
            self.details_text.config(state=tk.DISABLED)

    def open_add_dialog(self):
        """Open dialog to add new media"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Media")
        dialog.geometry("500x420")
        dialog.configure(bg=self.bg_color)
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Main container
        container = ttk.Frame(dialog, padding="30", style='Card.TFrame')
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title = ttk.Label(container,
                         text="Add New Media Item",
                         font=('Segoe UI', 16, 'bold'),
                         foreground=self.primary_color,
                         background=self.card_color)
        title.grid(row=0, column=0, columnspan=2, pady=(0, 25))
        
        # Form fields with better styling
        fields = [
            ("Name:", "name"),
            ("Author/Creator:", "author"),
            ("Category:", "category"),
            ("Publication Date:", "date")
        ]
        
        entries = {}
        
        for idx, (label_text, field_name) in enumerate(fields, start=1):
            ttk.Label(container,
                     text=label_text,
                     font=('Segoe UI', 10, 'bold'),
                     background=self.card_color).grid(row=idx, column=0, sticky=tk.W, pady=(0, 15), padx=(0, 15))
            
            if field_name == "category":
                var = tk.StringVar()
                entry = ttk.Combobox(container,
                                    textvariable=var,
                                    values=["Book", "Film", "Magazine"],
                                    state="readonly",
                                    font=('Segoe UI', 10),
                                    width=30)
                entries[field_name] = var
            else:
                var = tk.StringVar()
                entry = ttk.Entry(container,
                                 textvariable=var,
                                 font=('Segoe UI', 10),
                                 width=32)
                entries[field_name] = var
                
                if field_name == "date":
                    var.set(datetime.now().strftime("%Y-%m-%d"))
            
            entry.grid(row=idx, column=1, pady=(0, 15), ipady=8)
        
        def save_media():
            name = entries['name'].get().strip()
            author = entries['author'].get().strip()
            category = entries['category'].get()
            pub_date = entries['date'].get().strip()
            
            if not all([name, author, category, pub_date]):
                messagebox.showwarning("Warning", "All fields are required")
                return
            
            try:
                data = {
                    'name': name,
                    'author': author,
                    'category': category,
                    'publication_date': pub_date
                }
                response = requests.post(f"{self.api_url}/media/create", json=data)
                if response.status_code == 201:
                    messagebox.showinfo("Success", "✓ Media added successfully!")
                    dialog.destroy()
                    self.show_all_media()
                else:
                    messagebox.showerror("Error", "Failed to add media")
            except requests.exceptions.ConnectionError:
                messagebox.showerror("Connection Error", "Cannot connect to backend server")
        
        # Buttons
        btn_frame = ttk.Frame(container, style='Card.TFrame')
        btn_frame.grid(row=5, column=0, columnspan=2, pady=(20, 0))
        
        save_btn = ttk.Button(btn_frame,
                             text="Save",
                             command=save_media,
                             style='Success.TButton')
        save_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        cancel_btn = ttk.Button(btn_frame,
                               text="✖ Cancel",
                               command=dialog.destroy,
                               style='Danger.TButton')
        cancel_btn.pack(side=tk.LEFT)
    
    def delete_selected(self):
        """Delete selected media item"""
        if not self.selected_media_id:
            messagebox.showwarning("Warning", "Please select a media item to delete first")
            return
        
        if messagebox.askyesno("Confirm Delete",
                              f"Are you sure you want to delete media ID {self.selected_media_id}?\n\nThis action cannot be undone."):
            try:
                response = requests.delete(f"{self.api_url}/media/delete/{self.selected_media_id}")
                if response.status_code == 200:
                    messagebox.showinfo("Success", "✓ Media deleted successfully!")
                    self.selected_media_id = None
                    self.details_text.config(state=tk.NORMAL)
                    self.details_text.delete(1.0, tk.END)
                    welcome_msg = "\n\n\n  Item deleted.\n\n  Select another item to\n  view its details."
                    self.details_text.insert(1.0, welcome_msg)
                    self.details_text.config(state=tk.DISABLED)
                    self.show_all_media()
                else:
                    messagebox.showerror("Error", "Failed to delete media")
            except requests.exceptions.ConnectionError:
                messagebox.showerror("Connection Error", "Cannot connect to backend server")

def main():
    root = tk.Tk()
    app = LibraryGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()