🚀 Notes App (Flask + SQLite + AWS Ready)

A simple yet powerful Notes Web Application built using Flask, SQLite, and modern features like:

✔ Create notes
✔ Edit notes
✔ Delete notes
✔ Upload images
✔ Tag notes
✔ Soft Delete (Trash)
✔ Search notes
✔ Sort notes
✔ Authentication (Register + Login)

This project is designed to be clean, beginner-friendly, and deployable on AWS EC2 or Render.

🌟 Features
📝 Notes Management

Create notes with title, content, and an optional image

Edit existing notes

Delete notes (moves to Trash, not permanently deleted)

🔍 Search & Sort

Search notes by title or content

Sort by newest → oldest or oldest → newest

Filter notes by tags

🏷 Tag System

Add tags to categorize notes

Filter notes by tag

🗑 Trash (Soft Delete)

Notes are not permanently deleted — moved to Trash

Restore or permanently delete from Trash

👤 User Authentication

Register new account

🛠 Tech Stack
Layer	Technology
Backend	Flask (Python)
Database	SQLite
Frontend	HTML + CSS (Jinja2 Templates)
File Storage	Local static/uploads
Future Deployment	AWS EC2 / S3 / RDS

📁 Project Structure

aws-notes-app/
│── app.py
│── db.py
│── notes.db
│── requirements.txt
│
├── static/
│   ├── style.css
│   └── uploads/
│
└── templates/
    ├── base.html
    ├── index.html
    ├── create.html
    ├── edit.html
    ├── view.html
    ├── login.html
    └── register.html

⚙️ Installation & Setup

1️⃣ Clone the repo
git clone https://github.com/shreyansh-singh20/aws-notes-app.git
cd aws-notes-app

2️⃣ Create & activate virtual environment
python -m venv venv
Windows:
venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the app
python app.py

Now visit:
👉 http://127.0.0.1:5000

🗑 How Soft Delete (Trash) Works

Deleting a note sets is_trashed = 1

Trash page shows all trashed notes

Users can:

Restore → Moves back to main notes

Delete Permanently → Removed from DB

🧪 Upcoming Improvements

Dark Mode

Multi-user shared notes

S3 image storage

EC2 Deployment (AWS)

React frontend

🌎 Deployment Ready

This project is structured so it can be deployed to:

AWS EC2

Install Python

Clone repo

pip install -r requirements.txt

Run using Gunicorn + Nginx

Render / Railway

One-click deployment

🤝 Contributing

Pull requests are welcome! Feel free to open issues or suggest improvements.

⭐ Show Your Support

If you like this project, give it a star ⭐ on GitHub!
Login securely (password hashing)

Each user sees only their own notes
