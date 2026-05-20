from flask import Flask, redirect
import base64
import zlib

app = Flask(__name__)

@app.route("/go/eJzLKCkpKLbS10-tSE7NyU9Ly0xOzcjPTU7NK0kt0itOzEkt1jUwS9Irzy_KTi0q1ktJLQMA5vIS8Q")
def go(encoded):
    try:
        padding = '=' * (-len(encoded) % 4)

        url = zlib.decompress(
            base64.urlsafe_b64decode(encoded + padding)
        ).decode()

        return redirect(url)

    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run()