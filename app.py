"""
Flask Backend for FactChecker
Provides REST API endpoints for the web interface
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from langgraph_workflow import check_fact
from storage import storage

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'True') == 'True'
app.config['PORT'] = int(os.getenv('FLASK_PORT', 5000))


@app.route('/')
def index():
    """Serve the main web interface"""
    return render_template('index.html')


@app.route('/api/check-fact', methods=['POST'])
def api_check_fact():
    """
    API endpoint to check a fact

    Request JSON:
    {
        "query": "Do tomatoes contain antioxidants?"
    }

    Response JSON:
    {
        "success": true,
        "query": "...",
        "agree_result": {...},
        "opposite_result": {...},
        "judge_result": {...},
        "timestamp": "2025-11-07T10:30:00Z"
    }
    """
    try:
        data = request.get_json()

        if not data or 'query' not in data:
            return jsonify({
                'success': False,
                'error': 'Missing query parameter'
            }), 400

        query = data['query'].strip()

        if not query:
            return jsonify({
                'success': False,
                'error': 'Query cannot be empty'
            }), 400

        # Run fact checking workflow
        result = check_fact(query)

        # Prepare response
        response = {
            'success': True,
            'query': result.get('query', query),
            'agree_result': result.get('agree_result', {}),
            'opposite_result': result.get('opposite_result', {}),
            'judge_result': result.get('judge_result', {}),
        }

        if result.get('error'):
            response['warning'] = result['error']

        return jsonify(response), 200

    except Exception as e:
        print(f"[API Error] {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Internal server error: {str(e)}'
        }), 500


@app.route('/api/history', methods=['GET'])
def api_get_history():
    """
    Get fact check history

    Query params:
    - limit: number of recent facts to retrieve (default: 10)

    Response JSON:
    {
        "success": true,
        "facts": [...]
    }
    """
    try:
        limit = request.args.get('limit', 10, type=int)
        facts = storage.get_recent_facts(limit=limit)

        return jsonify({
            'success': True,
            'facts': facts
        }), 200

    except Exception as e:
        print(f"[API Error] {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Failed to retrieve history: {str(e)}'
        }), 500


@app.route('/api/clear-memory', methods=['POST'])
def api_clear_memory():
    """
    Clear agent memory

    Request JSON:
    {
        "agent": "Agree" | "Opposite" | "Judge" | "all"
    }
    """
    try:
        data = request.get_json()
        agent = data.get('agent', 'all')

        if agent == 'all':
            storage.clear_all_memory()
            message = 'All agent memories cleared'
        else:
            storage.clear_agent_memory(agent)
            message = f'{agent} agent memory cleared'

        return jsonify({
            'success': True,
            'message': message
        }), 200

    except Exception as e:
        print(f"[API Error] {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Failed to clear memory: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def api_health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'FactChecker API',
        'version': '1.0.0'
    }), 200


@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    print("=" * 80)
    print("FactChecker AI Agent - Starting Server (With Web Search!)")
    print("=" * 80)
    print(f"Server running at: http://localhost:{app.config['PORT']}")
    print(f"Debug mode: {app.config['DEBUG']}")
    print(f"Web Search: ENABLED")
    print("=" * 80)

    app.run(
        host='0.0.0.0',
        port=app.config['PORT'],
        debug=False,  # Disable debug to avoid watchdog memory issues
        use_reloader=False
    )
