"""
Application Entry Point
Runs the Flask development server
"""

from app import create_app

# Create Flask application
app = create_app()

if __name__ == '__main__':
    import os
    
    print("=" * 60)
    print("🤖 VENDING MACHINE - MEALY MACHINE IMPLEMENTATION")
    print("=" * 60)
    print("Server starting on http://localhost:5000")
    print("API endpoints available at http://localhost:5000/api")
    print("=" * 60)
    
    # Run the application
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False') == 'True'
    app.run(debug=debug, host='0.0.0.0', port=port)
