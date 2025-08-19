🍴 AI-Powered Food Delivery Chatbot-

An intelligent food ordering chatbot built with FastAPI, Dialogflow, and MySQL, 
enabling seamless online ordering, real-time conversation handling, 
and session-based order management.

🚀 Features-

Dialogflow NLP Integration – Understands user queries for food ordering.
FastAPI Backend – High-performance REST API for chatbot and order management.
MySQL Database – Stores orders, users, and menu details.
Session-based Order Handling – Supports order modifications during chat.
Real-time Chat Integration – Web UI with Dialogflow Messenger.
Admin Functionality – Track and manage customer orders.

📂 Project Structure-

food-delivery-chatbot/
│── app/
│   ├── main.py              # FastAPI entry point  
│   ├── api/                 # API routes  
│   │   ├── orders.py        # Order placement & updates  
│   │   ├── menu.py          # Menu retrieval endpoints  
│   │   └── users.py         # User authentication & management  
│   ├── db/                  # Database layer  
│   │   ├── models.py        # SQLAlchemy models  
│   │   ├── schemas.py       # Pydantic schemas  
│   │   └── session.py       # DB connection & session management  
│   ├── services/            # Business logic  
│   │   ├── order_service.py  
│   │   ├── menu_service.py  
│   │   └── dialogflow.py    # Dialogflow webhook handler  
│   └── templates/           # Jinja2 templates (UI)  
│── static/                  # CSS, JS, images  
│── tests/                   # Unit & integration tests  
│── requirements.txt         # Python dependencies  
│── README.md                # Project documentation  
│── .gitignore               # Git ignored files  

⚙️ Installation & Setup-

1️⃣ Clone the Repository
git clone https://github.com/NayansiT/food-delivery-chatbot.git
cd food-delivery-chatbot

2️⃣ Create Virtual Environment & Install Dependencies
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt

3️⃣ Setup MySQL Database
Create a database (e.g., foodchatbot)
Update your database credentials in app/db/session.py
DATABASE_URL = "mysql+pymysql://username:password@localhost/foodchatbot"
Run migrations (if using Alembic) or create tables manually.

4️⃣ Run FastAPI Server-
uvicorn app.main:app --reload
Server will run at: http://127.0.0.1:8000

5️⃣ Connect Dialogflow
Create a Dialogflow agent.
Add Fulfillment Webhook pointing to your FastAPI endpoint:
https://your-domain.com/webhook
Enable intents for order placement, modification, and status checks.


Testing-
Run tests with:
pytest tests/

📸 Screenshots-

### Home Page
![Home Page](Screenshots/Home%20Page.png)

### Order Adding
![Order Adding](Screenshots/Order%20adding.png)

### Order List
![Order List](Screenshots/Order%20list.png)

### Order Placing
![Order Placing](Screenshots/Order%20Placing.png)

### Order Tracking (SQL)
![Order Tracking SQL](Screenshots/Order%20Tracking%20SQL.png)

### Tracking Order
![Tracking Order](Screenshots/Tracking%20Order.png)



Added under static folder

📜 License
This project is licensed under the MIT License – feel free to use and modify.

👨‍💻 Author
[Nayansi Ramesh Trikarwar]
📧 Email: ntrikarwar@gmail.com
🔗 GitHub: https://github.com/NayansiT
🔗 LinkedIn: www.linkedin.com/in/nayansi-trikarwar

