from flask import Flask, jsonify, request
from storage import MediaStorage

app = Flask(__name__)
from flask import Flask, jsonify, request
from storage import MediaStorage

app = Flask(__name__)
storage = MediaStorage()

@app.route('/', methods=['GET'])
def home():
    """Welcome endpoint"""
    return jsonify({'message': 'Library Management API', 'version': '1.0', 'endpoints': {
        '/media': 'Get all media',
        '/media/category/<category>': 'Get media by category',
        '/media/search/<name>': 'Search media by name',
        '/media/<id>': 'Get media by ID',
        '/media/create': 'Create new media (POST)',
        '/media/delete/<id>': 'Delete media (DELETE)'
    }}), 200

@app.route('/media', methods=['GET'])
def get_all_media():
    """Get list of all available media items"""
    media_list = storage.get_all_media()
    return jsonify(media_list), 200

@app.route('/media/category/<category>', methods=['GET'])
def get_media_by_category(category):
    """Get media by category (Book / Film / Magazine)"""
    media_list = storage.get_media_by_category(category)
    return jsonify(media_list), 200

@app.route('/media/search/<name>', methods=['GET'])
def search_media_by_name(name):
    """Search media by exact name"""
    media = storage.search_media_by_name(name)
    if media:
        return jsonify(media), 200
    else:
        return jsonify({'error': 'Media not found'}), 404

@app.route('/media/<int:media_id>', methods=['GET'])
def get_media_by_id(media_id):
    """Display metadata for a selected item"""
    media = storage.get_media_by_id(media_id)
    if media:
        return jsonify(media), 200
    else:
        return jsonify({'error': 'Media not found'}), 404

@app.route('/media/create', methods=['POST'])
def create_media():
    """Add a new media item"""
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['name', 'publication_date', 'author', 'category']
    for field in required_fields:
        if field not in data:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    new_media = storage.create_media(
        data['name'],
        data['publication_date'],
        data['author'],
        data['category']
    )
    return jsonify(new_media), 201

@app.route('/media/delete/<int:media_id>', methods=['DELETE'])
def delete_media(media_id):
    """Delete a media item"""
    success = storage.delete_media(media_id)
    if success:
        return jsonify({'message': 'Media deleted successfully'}), 200
    else:
        return jsonify({'error': 'Media not found'}), 404

if __name__ == '__main__':
    print("Starting Flask backend server...")
    print("Backend running at: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)