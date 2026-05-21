import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from web.server import app

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    print(f'\n  WaveGrid Cipher  ->  http://localhost:{port}\n')
    app.run(host='0.0.0.0', port=port, debug=True)
