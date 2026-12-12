from flask import Flask, redirect, render_template_string, request, session, url_for

app = Flask(__name__)
app.secret_key = "local-demo-secret-change-for-real-app"

LOGIN_HTML = """
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Transflower Retail | Login</title></head>
<body>
  <main>
    <h1>Transflower Retail Store</h1>
    <h2>Customer Login</h2>
    {% if error %}<p id="errorMessage" role="alert">{{ error }}</p>{% endif %}
    <form method="post" action="/login">
      <label for="email">Email</label>
      <input id="email" name="email" type="email" autocomplete="username" required>
      <label for="password">Password</label>
      <input id="password" name="password" type="password" autocomplete="current-password" required>
      <button id="loginButton" type="submit">Login</button>
    </form>
  </main>
</body>
</html>
"""

DASHBOARD_HTML = """
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Customer Dashboard</title></head>
<body>
  <main id="dashboard">
    <h1>Welcome, <span id="customerName">{{ customer_name }}</span></h1>
    <p>You are signed in to Transflower Retail Store.</p>
    <form method="post" action="/logout">
      <button id="logoutButton" type="submit">Logout</button>
    </form>
  </main>
</body>
</html>
"""

DEMO_EMAIL = "rahul@test.com"
DEMO_PASSWORD = "Test@123"


@app.get("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        if email == DEMO_EMAIL and password == DEMO_PASSWORD:
            session["customer_name"] = "Rahul"
            return redirect(url_for("dashboard"))
        return render_template_string(LOGIN_HTML, error="Invalid email or password"), 401
    return render_template_string(LOGIN_HTML, error=None)


@app.get("/dashboard")
def dashboard():
    customer_name = session.get("customer_name")
    if not customer_name:
        return redirect(url_for("login"))
    return render_template_string(DASHBOARD_HTML, customer_name=customer_name)


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
