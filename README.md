# 🚀 Notes App (Flask + SQLite + AWS Ready)

A simple yet powerful **Notes Web Application** built using **Flask**, **SQLite**, and modern features like:

- ✔ Create notes  
- ✔ Edit notes  
- ✔ Delete notes  
- ✔ Upload images  
- ✔ Tag notes  
- ✔ Soft Delete (Trash)  
- ✔ Search notes  
- ✔ Sort notes  
- ✔ Authentication (Register + Login)  

This project is designed to be **clean**, **beginner-friendly**, and **deployable on AWS EC2 or Render**.

---

## 🌟 Features

### 📝 **Notes Management**
- Create notes (title, content, image)
- Edit any note
- Delete (moves to Trash instead of permanent delete)

---

### 🔍 **Search & Sort**
- Search notes by title or content  
- Sort by:
  - Newest → Oldest  
  - Oldest → Newest  
- Filter notes by tags  

---

### 🏷 **Tag System**
- Add multiple tags to notes  
- Filter based on tags  

---

### 🗑 **Trash (Soft Delete)**
- Deleted notes go to Trash
- Restore from Trash
- Permanently delete if needed

---

### 👤 **User Authentication**
- Register new user  
- Secure login (password hashing)  
- Each user sees only **their own notes**  

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Flask (Python) |
| Database | SQLite |
| Frontend | HTML + CSS (Jinja2 Templates) |
| File Storage | Local `static/uploads/` |
| Deployment Ready | AWS EC2, Render, Railway |

---

## 📁 Project Structure
```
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
```

## ⚙️ Installation & Setup

### 1️⃣ **Clone the Repo**
- git clone https://github.com/shreyansh-singh20/aws-notes-app.git
- cd aws-notes-app

---

### 2️⃣ **Create & Activate Virtual Environment**
- python -m venv venv
  windows
- venv\Scripts\activate

---

### 3️⃣ **Install Dependencies**
- pip install -r requirements.txt

---

### 4️⃣ **Run the App**
- python app.py

---


## ✔️ Now Open the App in Browser
### 👉 **http://127.0.0.1:5000**

---

## 🗑 How Soft Delete (Trash) Works

- Notes include an is_trashed field
- When deleted → moved to Trash
- Trash page shows trashed notes
- You can:
    - Restore → back to active notes
    - Permanently Delete → removed from DB
 
---

## 🧪 Upcoming Improvements

### 🌙 **Dark Mode**
### 👥 **Shared notes / collaboration**
### ☁ **AWS S3 storage for images**
### 🚀 **Deployment on AWS EC2 (Gunicorn + Nginx)**
### ⚛ **React frontend version**

---

## 🌎 Deployment Ready
This project is structured so it can easily be deployed on:

## **AWS EC2**
- Install Python
- Clone this repo
- Install dependencies
- Configure Gunicorn + Nginx
- Run app

---

## **Render / Railway**
- One-click deployment supported

---

## 🤝 Contributing

Pull requests are welcome!
Feel free to open issues or suggest improvements.

---

## ⭐ Show Your Support

If this project helped you, give it a star ⭐ on GitHub!
