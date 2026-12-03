<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Home Page</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>

<body>

    <header>
        <h2>Contact Manager</h2>

        <nav>
            <a href="{{ url_for('home') }}">Home</a>
            <a href="{{ url_for('contact') }}">Contact</a>
            <a href="{{ url_for('view') }}">View Records</a>
        </nav>
    </header>

    <section class="home">

        <div class="home-content">
            <h1>Welcome to Contact Manager</h1>

            <p>
                Manage your contact details easily.
                Add, view, edit and delete your records
                from one place.
            </p>

            <a href="{{ url_for('contact') }}" class="btn">Go to Contact</a>
        </div>

    </section>

</body>

</html>

- {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  }

body {
font-family: Arial, sans-serif;
background: #f4f7f5;
color: #263b35;
}

/_ Navbar _/
header {
background: #163832;
color: white;
padding: 20px 7%;
display: flex;
justify-content: space-between;
align-items: center;
box-shadow: 0 3px 12px rgba(0, 0, 0, 0.12);
}

header h2 {
font-size: 26px;
letter-spacing: 0.5px;
}

nav {
display: flex;
gap: 30px;
}

nav a {
color: white;
text-decoration: none;
font-size: 16px;
transition: 0.3s;
}

nav a:hover {
color: #a8d5b5;
}

/_ Home Page _/
.home {
min-height: 85vh;
display: flex;
justify-content: center;
align-items: center;
text-align: center;
padding: 30px;
}

.home-content {
max-width: 700px;
background: white;
padding: 55px 45px;
border-radius: 14px;
box-shadow: 0 8px 30px rgba(22, 56, 50, 0.08);
}

.home-content h1 {
font-size: 43px;
color: #163832;
margin-bottom: 20px;
line-height: 1.3;
}

.home-content p {
font-size: 18px;
color: #65736d;
line-height: 1.8;
margin-bottom: 30px;
}

.btn {
display: inline-block;
background: #235347;
color: white;
text-decoration: none;
padding: 14px 30px;
border-radius: 6px;
font-size: 16px;
transition: 0.3s;
}

.btn:hover {
background: #163832;
transform: translateY(-2px);
}

















<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Contact Page</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>

<body>

    <header>
        <h2>Contact Manager</h2>

        <nav>
            <a href="{{ url_for('home') }}">Home</a>
            <a href="{{ url_for('contact') }}">Contact</a>
            <a href="{{ url_for('view') }}">View Records</a>
        </nav>
    </header>

    <section class="contact-section">

        <div class="contact-box">

            <h1>Contact Form</h1>
            <p>Enter your details below</p>

            <form action="{{ url_for('contact') }}" method="POST">

                <div class="form-group">
                    <label>Name</label>
                    <input type="text" name="name" placeholder="Enter your name" required>
                </div>

                <div class="form-group">
                    <label>Email</label>
                    <input type="email" name="email" placeholder="Enter your email" required>
                </div>

                <div class="form-group">
                    <label>Phone</label>
                    <input type="tel" name="phone" placeholder="Enter your phone number" required>
                </div>

                <div class="form-group">
                    <label>Message</label>
                    <textarea name="message" rows="4" placeholder="Enter your message" required></textarea>
                </div>

                <button type="submit" class="submit-btn">Submit</button>

            </form>

        </div>

    </section>

</body>

</html>




/* Contact Page */
.contact-section {
    min-height: 85vh;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 40px 20px;
}

.contact-box {
    width: 100%;
    max-width: 550px;
    background: white;
    padding: 38px;
    border-radius: 12px;
    box-shadow: 0 8px 30px rgba(22, 56, 50, 0.08);
}

.contact-box h1 {
    color: #163832;
    font-size: 30px;
    margin-bottom: 8px;
}

.contact-box p {
    color: #78847e;
    margin-bottom: 28px;
}

.form-group {
    margin-bottom: 20px;
}

.form-group label {
    display: block;
    margin-bottom: 9px;
    color: #163832;
    font-weight: bold;
}

.form-group input,
.form-group textarea {
    width: 100%;
    padding: 13px;
    border: 1px solid #d5ded8;
    border-radius: 6px;
    font-size: 15px;
    outline: none;
    font-family: Arial, sans-serif;
    transition: 0.3s;
}

.form-group input:focus,
.form-group textarea:focus {
    border-color: #235347;
    box-shadow: 0 0 0 3px rgba(35, 83, 71, 0.09);
}

.form-group textarea {
    resize: vertical;
}

.submit-btn {
    width: 100%;
    padding: 14px;
    background: #235347;
    color: white;
    border: none;
    border-radius: 6px;
    font-size: 16px;
    cursor: pointer;
    transition: 0.3s;
}

.submit-btn:hover {
    background: #163832;
}
