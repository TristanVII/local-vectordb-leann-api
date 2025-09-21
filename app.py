from flask import Flask, request, jsonify
from leann import LeannSearcher
import os

app = Flask(__name__)

# Global searcher instance
searcher = None

@app.route('/search', methods=['POST'])
def search():
    global searcher
    
    data = request.json
    query = data.get('query')
    top_k = data.get('top_k', 5)
    
    if not query:
        return jsonify({'error': 'Query is required'}), 400
    
    if searcher is None:
        return jsonify({'error': 'Index not loaded'}), 400
    
    try:
        search_results = searcher.search(query, top_k=top_k)
        return jsonify([r.text for r in search_results])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/load_index', methods=['POST'])
def load_index():
    global searcher
    
    data = request.json
    index_path = data.get('path')
    
    if not index_path:
        return jsonify({'error': 'path is required'}), 400
    
    try:
        searcher = LeannSearcher(index_path)
        return jsonify({'message': 'Index loaded successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=6969, debug=True)