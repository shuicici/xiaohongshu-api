"""
Xiaohongshu API Service
Wraps xhs library to provide API access without requiring user authentication
"""

from flask import Flask, request, jsonify
from xhs import XhsClient
import os
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

# Global client instance
client = None

# Cookie from environment (set this when deploying)
# You need to get this from a logged-in browser session
XHS_COOKIE = os.environ.get('XHS_COOKIE', '')

def get_client():
    global client
    if not client and XHS_COOKIE:
        try:
            client = XhsClient(cookie=XHS_COOKIE)
            app.logger.info("XHS client initialized")
        except Exception as e:
            app.logger.error(f"Failed to initialize client: {e}")
    return client

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'client_ready': get_client() is not None})

@app.route('/search', methods=['POST'])
def search():
    data = request.json
    keyword = data.get('keyword', '')
    page = data.get('page', 1)
    page_size = data.get('page_size', 20)
    
    if not keyword:
        return jsonify({'error': 'keyword is required'}), 400
    
    try:
        c = get_client()
        if not c:
            return jsonify({'error': 'XHS client not initialized. Set XHS_COOKIE environment variable.'}), 503
        
        # Note: xhs search method may vary, adjust accordingly
        # This is a placeholder - actual implementation depends on xhs library API
        result = c.get_search(keyword=keyword, page=page, page_size=page_size)
        return jsonify(result)
    except Exception as e:
        app.logger.error(f"Search error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/note/<note_id>', methods=['GET'])
def get_note(note_id):
    try:
        c = get_client()
        if not c:
            return jsonify({'error': 'XHS client not initialized'}), 503
        
        result = c.get_note(note_id=note_id)
        return jsonify(result)
    except Exception as e:
        app.logger.error(f"Get note error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/user/<user_id>', methods=['GET'])
def get_user(user_id):
    try:
        c = get_client()
        if not c:
            return jsonify({'error': 'XHS client not initialized'}), 503
        
        result = c.get_user(user_id=user_id)
        return jsonify(result)
    except Exception as e:
        app.logger.error(f"Get user error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/notes/<note_id>/comments', methods=['GET'])
def get_comments(note_id):
    try:
        c = get_client()
        if not c:
            return jsonify({'error': 'XHS client not initialized'}), 503
        
        result = c.get_comments(note_id=note_id)
        return jsonify(result)
    except Exception as e:
        app.logger.error(f"Get comments error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
