import string
import random
from datetime import datetime
from flask import Flask, render_template, request, jsonify, redirect

app = Flask(__name__)

# Simple in-memory mock database mirroring your Replit screen capture state
url_database = {
    "yt-vid": {
        "long_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "title": "YouTube Video Reference",
        "clicks": 305,
        "created_at": "May 19, 2026"
    },
    "mdn-js": {
        "long_url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript",
        "title": "MDN JavaScript Guide",
        "clicks": 42,
        "created_at": "May 19, 2026"
    }
}

def generate_short_slug(length=6):
    chars = string.ascii_letters + string.digits
    while True:
        slug = ''.join(random.choice(chars) for _ in range(length))
        if slug not in url_database:
            return slug

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json() or {}
    long_url = data.get('url')
    custom_title = data.get('title') or "Untitled Link"
    
    if not long_url:
        return jsonify({"error": "Invalid destination URL"}), 400
        
    slug = generate_short_slug()
    url_database[slug] = {
        "long_url": long_url,
        "title": custom_title,
        "clicks": 0,
        "created_at": datetime.now().strftime("%b %d, %Y")
    }
    return jsonify({"slug": slug, "data": url_database[slug]}), 201

@app.route('/api/links', methods=['GET'])
def get_all_links():
    return jsonify(url_database)

@app.route('/<slug>')
def redirect_to_dest(slug):
    if slug in url_database:
        url_database[slug]['clicks'] += 1  # Increments analytics counter dynamically
        return redirect(url_database[slug]['long_url'], code=302)
    return "<h3>Error 404: Link Shortcut Not Found</h3>", 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)