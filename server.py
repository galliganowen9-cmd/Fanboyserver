from flask import Flask, request, render_template_string, render_template, redirect, session
import os
from datetime import datetime
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
from cryptography.fernet import Fernet

app = Flask(__name__)
app.secret_key = os.urandom(32)

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

USERNAME = "admin"
PASSWORD = generate_password_hash("fanboys")

# KEY_FILE = "secret.key"

# if os.path.exists(KEY_FILE):
	# with open(KEY_FILE, "rb") as f:
		# enc_key = f.read()
# else:
	# enc_key = Fernet.generate_key()
	# with open(KEY_FILE, "wb") as f:
		# f.write(enc_key)
# cipher = Fernet(enc_key)

PAGE = """
<!doctype html>
<html>
  <head>
    <meta name="viewport" content="width=device-width, initial-scale=1"/>
    <title>FanPOV Upload</title>
  </head>
  <body style="font-family: Arial; max-width: 720px; margin: 40px auto;">
    <h2>FanPOV - Raspberry Pi Upload</h2>
    <form method="POST" action="/upload" enctype="multipart/form-data">
      <input type="file" name="file" accept="image/*" required />
      <button type="submit" style="margin-left: 10px;">Upload</button>
    </form>
    <p style="margin-top: 20px;">
      Uploaded files are saved to the uploads folder.
    </p>
  </body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def index():
	if request.method == "POST":
		user = request.form.get("username").strip()
		pw = request.form.get("password").strip()
		print("DEBUG:", repr(user), repr(pw))
		if user == USERNAME and check_password_hash(PASSWORD, pw):
			session["logged_in"] = True
			return redirect("/")

	if not session.get("logged_in"):
		return """
		<h2>FanPOV Login</h2>

		<form method="POST">
		Username:<br>
		<input type="text" name="username"><br><br>

		Password:<br>
		<input type="password" name="password"><br><br>

		<button type="submit">Login</button>
		</form>
		"""
	return render_template("index.html")

@app.post("/upload")
def upload():

	if not session.get("logged_in"):
		return redirect("/")

	if "file" not in request.files:
		return "No file field found.", 400

	f = request.files["file"]
	if f.filename == "":
		return "No file selected.", 400

	ts = datetime.now().strftime("%Y%m%d_%H%M%S")
	safe_name = "".join(c for c in f.filename if c.isalnum() or c in ("-", "_", ".", " "))
	out_name = f"{ts}_{safe_name}"
	out_path = os.path.join(UPLOAD_DIR, out_name)

	f.save(out_path)
	
	# file_bytes = f.read()
	# encrypted = cipher.encrypt(file_bytes)
	
	# with open(out_path + ".enc", "wb") as ef:
		# ef.write(encrypted)


	return f"""
	<!docutype html>
	<html>
	<head>
		<title>Upload Complete</title>
	</head>
	<body style="font-family Arial; text-aligh: center; margin-top: 50px;">
	<h2>Upload Successful</h2>
	<p>Saved as: <strong>{out_name}</strong></p>
	<br>
	<a href="/" style="
		padding: 10px 20px;
		background-color: #000000;
		color: white;
		text-decoration: none;
		border-radius: 4px; 
	">
		Back to Upload Page
	</a>
	</body>
	</html>
	"""
	
# @app.route("/decrypt/<filename>")
# def decrypt_file(filename):
	# if not session.get("logged_in"):
		# return redirect("/")
		
	# enc_path = os.path.join(UPLOAD_DIR, filename + ".enc")
	
	# if not os.path.exists(enc_path):
		# return "File not found", 404
	
	# with open(enc_path, "rb") as ef:
		# encrypted = ef.read()
	
	# decrypted = cipher.decrypt(encrypted)
	
	# return decrypted

# if __name__ == "__main__":
	# app.run(host="0.0.0.0", port=5000)
	
if __name__ == "__main__":
	app.run(host="127.0.0.1", port=5000, debug =False)
