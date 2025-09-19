# Ticketing AI Support System

This is a simple AI-based ticket answering system. It can **group similar support tickets** and provide **automated responses** for common queries.


## **Project Structure**

ticket-bot/
│
├── app.py # Main Flask application
├── model.py # AI model training and utilities
├── responses.py # Predefined responses for ticket categories
├── ticket_model.pkl # Trained machine learning model
├── index.html # Frontend HTML for submitting tickets
├── requirements.txt # Python dependencies
└── .gitignore # Git ignore rules



## **Ticket Examples**

"I forgot my password, how to reset it?"  
"I can't log in, as password is incorrect."  
"How to see leave balance?"

The system groups tickets into categories such as:

| Category           | Example Response                                         |
|-------------------|----------------------------------------------------------|
| Password/Login     | "You can reset your password using the reset link."     |
| Leave/HR           | "To see your leave balance, check the HR portal."      |

---

## **Setup Instructions**

1. **Clone the repository**

git clone https://github.com/YashaswiniM18/ticket-bot.git
cd ticket-bot

2. **Create and activate a virtual environment**

python -m venv venv
venv\Scripts\activate       # Windows
# OR
source venv/bin/activate    # Mac/Linux

3. **Install dependencies**

pip install -r requirements.txt

4. **Run the Flask app**

python app.py

5. **Open the app in your browser**

http://127.0.0.1:5000


<img width="627" height="935" alt="image" src="https://github.com/user-attachments/assets/a218bba4-bda2-4eb4-8989-fa2a8fc9d226" />

