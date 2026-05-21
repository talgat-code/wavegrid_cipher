import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, request, jsonify, send_file
from cipher import encrypt, decrypt

app = Flask(__name__)
_HTML = os.path.join(os.path.dirname(__file__), 'index.html')


@app.route('/')
def index():
    return send_file(_HTML)


@app.route('/api/encrypt', methods=['POST'])
def api_encrypt():
    d = request.get_json(force=True) or {}
    text, keyword = d.get('text', ''), d.get('keyword', '')
    if not text:    return jsonify(error='Text required'), 400
    if not keyword: return jsonify(error='Keyword required'), 400
    try:
        result = encrypt(text, keyword)
        result['steps']['wave_order'] = [list(x) for x in result['steps']['wave_order']]
        return jsonify(result)
    except ValueError as e:
        return jsonify(error=str(e)), 400
    except Exception as e:
        return jsonify(error=str(e)), 500


@app.route('/api/decrypt', methods=['POST'])
def api_decrypt():
    d = request.get_json(force=True) or {}
    ct, keyword = d.get('ciphertext', ''), d.get('keyword', '')
    orig_len = d.get('original_length')
    if not ct:       return jsonify(error='Ciphertext required'), 400
    if not keyword:  return jsonify(error='Keyword required'), 400
    if orig_len is None: return jsonify(error='original_length required'), 400
    try:
        result = decrypt(ct, keyword, int(orig_len))
        result['steps']['wave_order'] = [list(x) for x in result['steps']['wave_order']]
        return jsonify(result)
    except ValueError as e:
        return jsonify(error=str(e)), 400
    except Exception as e:
        return jsonify(error=str(e)), 500
