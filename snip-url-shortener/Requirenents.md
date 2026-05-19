# Snip — Full-Stack URL Shortener & Engagement Analytics Engine

Snip is a highly performant, lightweight URL shortener built to optimize long, complex hyperlinks into clean, trackable redirects. The application maps short alphanumeric keys to corresponding database values and logs user engagement telemetry in real-time.

## 🚀 Key System Features
* **Dynamic Link Compression:** Converts erratic query strings into uniform shortcuts instantly.
* **Real-Time Click Telemetry:** In-memory tracking loops step up global click parameters upon shortcut routing.
* **Clean Single-Page UI:** Rendered smoothly using asynchronous REST API transactions.

## 🛠️ Architecture Stack
* **Backend Runtime:** Python 3.10
* **Routing Protocol:** Flask Application Engine
* **Frontend Presentation:** HTML5, Modern ES6 JavaScript, Tailwind CSS Framework Engine

## 💻 Setup Instructions
To host this repository locally on your machine, clone down the directory structure and initialize your environments:

```bash
# Clone down this branch
git clone [https://github.com/yourusername/snip-url-shortener.git](https://github.com/yourusername/snip-url-shortener.git)
cd snip-url-shortener

# Install dependencies and launch the server application
pip install flask
python main.py