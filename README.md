# TripEase – Flight & Train Booking System

TripEase is a full-stack travel booking web application that allows users to search, book, pay for, and manage flight and train tickets through a unified platform.

## 🚀 Features
- User authentication using JWT
- Flight and train search with real-time seat availability
- Booking creation and management
- Razorpay payment gateway integration (test mode)
- Booking cancellation with automatic seat rollback
- Unified “My Bookings” dashboard
- Downloadable tickets for flights and trains

## 🛠 Tech Stack
**Frontend**
- React.js
- HTML, CSS
- Axios

**Backend**
- Django
- Django REST Framework
- JWT Authentication

**Database**
- PostgreSQL

**Payments**
- Razorpay
# Project Structures
Travel_project/
├── backend/
│ ├── bookings/
│ ├── trains/
│ ├── flights/
│ ├── payments/
│ └── manage.py
├── frontend/
│ └── src/
└── README.md
## ▶️ Setup Instructions

### Backend
```bash
cd backend
pip install -r requirements.txt
python manage.py runserver
### Frontend
cd frontend
npm install
npm run dev

👤 Author

Ashok Kumar Verma
GitHub: https://github.com/Ashokverma21

## ⚙️ Project Structure
