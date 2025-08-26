# 🏥 Hospital Management System (Enterprise Level)

A comprehensive **Hospital Management System** built with modern technologies to streamline healthcare operations, patient management, and administrative tasks.

## 🎯 **Overview**

This enterprise-level Hospital Management System provides a complete solution for healthcare facilities to manage patients, doctors, appointments, pharmacy operations, and billing in one integrated platform.

## 🚀 **Features**

### **👥 Patient Management**
- ✅ **Complete Patient Records** (CRUD operations)
- ✅ **Medical History** tracking
- ✅ **Patient Registration** with detailed information
- ✅ **Search & Filter** patients by various criteria
- ✅ **Patient Dashboard** with personal health records
- ✅ **Emergency Contact** management

### **👨‍⚕️ Doctor Management**
- ✅ **Doctor Profiles** with specializations
- ✅ **Schedule Management** with availability slots
- ✅ **Appointment Booking** system
- ✅ **Doctor Dashboard** with patient appointments
- ✅ **Consultation History** tracking
- ✅ **Department-wise** doctor organization

### **📅 Appointment System**
- ✅ **Online Booking** with real-time availability
- ✅ **Appointment Calendar** view
- ✅ **Automated Reminders** (SMS/Email)
- ✅ **Rescheduling & Cancellation**
- ✅ **Walk-in Registration**
- ✅ **Queue Management**

### **💊 Pharmacy Module**
- ✅ **Medicine Inventory** management
- ✅ **Prescription Processing**
- ✅ **Stock Alerts** for low inventory
- ✅ **Supplier Management**
- ✅ **Expiry Date** tracking
- ✅ **Medicine Search** and categorization

### **💰 Billing System**
- ✅ **Invoice Generation** with itemized billing
- ✅ **Payment Processing** (Cash, Card, Insurance)
- ✅ **Insurance Claims** management
- ✅ **Payment History** tracking
- ✅ **Outstanding Dues** monitoring
- ✅ **Receipt Generation**

### **📊 Admin Dashboard**
- ✅ **Real-time Analytics** and KPIs
- ✅ **Revenue Reports** with charts
- ✅ **Patient Statistics** and trends
- ✅ **Doctor Performance** metrics
- ✅ **Inventory Reports**
- ✅ **Financial Summaries**

### **🔐 Security & Access Control**
- ✅ **Role-based Access** (Admin, Doctor, Nurse, Receptionist)
- ✅ **User Authentication** with JWT
- ✅ **Data Encryption** for sensitive information
- ✅ **Audit Logs** for all operations
- ✅ **HIPAA Compliance** ready
- ✅ **Secure API** endpoints

## 🏗️ **Architecture**

### **Backend (Django REST Framework)**
- **Framework**: Django 4.2 + Django REST Framework
- **Database**: PostgreSQL 15
- **Authentication**: JWT with refresh tokens
- **API Documentation**: Swagger/OpenAPI
- **Task Queue**: Celery with Redis
- **File Storage**: AWS S3 compatible

### **Frontend (React)**
- **Framework**: React 18 with TypeScript
- **State Management**: Redux Toolkit
- **UI Library**: Material-UI (MUI)
- **Charts**: Chart.js / Recharts
- **Forms**: React Hook Form with Yup validation
- **Routing**: React Router v6

### **Database (PostgreSQL)**
- **Primary DB**: PostgreSQL 15
- **Cache**: Redis 7
- **Search**: PostgreSQL Full-Text Search
- **Backup**: Automated daily backups
- **Migrations**: Django migrations

## 📁 **Project Structure**

```
hospital-management-system/
├── backend/                     # Django backend
│   ├── hospital_management/     # Main Django project
│   ├── apps/                    # Django applications
│   │   ├── patients/           # Patient management
│   │   ├── doctors/            # Doctor management
│   │   ├── appointments/       # Appointment system
│   │   ├── pharmacy/           # Pharmacy module
│   │   ├── billing/            # Billing system
│   │   ├── users/              # User management
│   │   └── reports/            # Reports & analytics
│   ├── requirements.txt        # Python dependencies
│   └── manage.py              # Django management
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── components/        # Reusable components
│   │   ├── pages/             # Page components
│   │   ├── store/             # Redux store
│   │   ├── services/          # API services
│   │   └── utils/             # Utility functions
│   ├── package.json           # Node dependencies
│   └── public/                # Static assets
├── database/                   # Database scripts
│   ├── migrations/            # Database migrations
│   ├── seeds/                 # Sample data
│   └── backups/               # Backup scripts
├── docs/                       # Documentation
│   ├── API.md                 # API documentation
│   ├── DEPLOYMENT.md          # Deployment guide
│   └── USER_GUIDE.md          # User manual
├── scripts/                    # Utility scripts
│   ├── setup.sh              # Environment setup
│   ├── deploy.sh             # Deployment script
│   └── backup.sh             # Backup script
├── docker-compose.yml          # Docker configuration
└── README.md                  # This file
```

## 🚀 **Quick Start**

### **Prerequisites**
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Redis 7+
- Docker & Docker Compose (optional)

### **Installation**

#### **1. Clone the Repository**
```bash
git clone https://github.com/naughtyXarunabh/hotel-management-system.git
cd hospital-management-system
```

#### **2. Backend Setup**
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env with your database credentials

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load sample data
python manage.py loaddata fixtures/sample_data.json

# Start development server
python manage.py runserver
```

#### **3. Frontend Setup**
```bash
cd frontend

# Install dependencies
npm install

# Setup environment variables
cp .env.example .env
# Edit .env with your API endpoints

# Start development server
npm start
```

#### **4. Database Setup**
```bash
# Create PostgreSQL database
createdb hospital_management

# Run migrations
cd backend
python manage.py migrate
```

### **Using Docker (Recommended)**
```bash
# Start all services
docker-compose up -d

# Run migrations
docker-compose exec backend python manage.py migrate

# Create superuser
docker-compose exec backend python manage.py createsuperuser

# Load sample data
docker-compose exec backend python manage.py loaddata fixtures/sample_data.json
```

## 🌐 **Access Points**

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API Documentation**: http://localhost:8000/api/docs/
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

## 👥 **User Roles & Permissions**

### **🔑 Admin**
- Full system access
- User management
- System configuration
- Reports and analytics
- Billing oversight

### **👨‍⚕️ Doctor**
- Patient records access
- Appointment management
- Prescription writing
- Medical history updates
- Personal schedule management

### **👩‍⚕️ Nurse**
- Patient care records
- Appointment assistance
- Medicine administration
- Vital signs recording
- Patient communication

### **🏥 Receptionist**
- Patient registration
- Appointment booking
- Basic billing operations
- Visitor management
- Phone inquiries

### **💊 Pharmacist**
- Medicine inventory
- Prescription processing
- Stock management
- Supplier coordination
- Expiry tracking

## 📊 **Key Modules**

### **1. Patient Management**
```python
# Key Features
- Patient registration with demographics
- Medical history and allergies
- Insurance information
- Emergency contacts
- Document uploads (ID, insurance cards)
- Search and filtering capabilities
```

### **2. Doctor Scheduling**
```python
# Key Features
- Doctor availability management
- Appointment slot configuration
- Holiday and leave management
- Specialty-based scheduling
- Consultation duration settings
- Recurring appointment patterns
```

### **3. Appointment Booking**
```python
# Key Features
- Real-time availability checking
- Multi-channel booking (web, phone, walk-in)
- Automated confirmations and reminders
- Rescheduling and cancellation
- Waiting list management
- No-show tracking
```

### **4. Pharmacy System**
```python
# Key Features
- Medicine catalog with generic/brand names
- Inventory tracking with real-time updates
- Prescription validation and processing
- Automated reorder points
- Supplier management and purchase orders
- Batch tracking and expiry management
```

### **5. Billing Module**
```python
# Key Features
- Service-based billing with customizable rates
- Insurance claim processing
- Payment method handling
- Invoice generation and printing
- Outstanding balance tracking
- Financial reporting
```

## 📈 **Reports & Analytics**

### **📊 Dashboard Metrics**
- Daily/Monthly patient visits
- Revenue trends and forecasting
- Doctor utilization rates
- Pharmacy sales analytics
- Outstanding payments
- Inventory turnover

### **📋 Operational Reports**
- Patient demographics analysis
- Appointment patterns and trends
- Medicine consumption reports
- Doctor performance metrics
- Financial statements
- Insurance claim summaries

## 🔒 **Security Features**

### **Data Protection**
- **Encryption**: AES-256 for sensitive data
- **Authentication**: JWT with refresh tokens
- **Authorization**: Role-based access control
- **Audit Logging**: Complete activity tracking
- **Data Backup**: Automated daily backups
- **HIPAA Compliance**: Healthcare data protection

### **API Security**
- **Rate Limiting**: Prevent API abuse
- **CORS Configuration**: Secure cross-origin requests
- **Input Validation**: Comprehensive data validation
- **SQL Injection Protection**: Parameterized queries
- **XSS Prevention**: Content Security Policy

## 🚀 **Deployment**

### **Production Deployment**
```bash
# Using Docker
docker-compose -f docker-compose.prod.yml up -d

# Manual deployment
./scripts/deploy.sh production

# Database migration
python manage.py migrate --settings=hospital_management.settings.production
```

### **Environment Configuration**
- **Development**: Local development with debug enabled
- **Staging**: Pre-production testing environment
- **Production**: Live system with optimizations

## 🧪 **Testing**

```bash
# Backend tests
cd backend
python manage.py test

# Frontend tests
cd frontend
npm test

# Integration tests
npm run test:integration

# Coverage report
coverage run --source='.' manage.py test
coverage report
```

## 📚 **API Documentation**

### **Key Endpoints**

#### **Patients**
- `GET /api/patients/` - List all patients
- `POST /api/patients/` - Create new patient
- `GET /api/patients/{id}/` - Get patient details
- `PUT /api/patients/{id}/` - Update patient
- `DELETE /api/patients/{id}/` - Delete patient

#### **Appointments**
- `GET /api/appointments/` - List appointments
- `POST /api/appointments/` - Book appointment
- `GET /api/appointments/available-slots/` - Get available slots
- `PUT /api/appointments/{id}/reschedule/` - Reschedule appointment

#### **Pharmacy**
- `GET /api/medicines/` - List medicines
- `POST /api/prescriptions/` - Create prescription
- `GET /api/inventory/low-stock/` - Get low stock items

#### **Billing**
- `POST /api/invoices/` - Generate invoice
- `GET /api/payments/` - List payments
- `POST /api/payments/process/` - Process payment

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 **Support**

- **Documentation**: [docs/](docs/)
- **Issues**: [GitHub Issues](https://github.com/naughtyXarunabh/hotel-management-system/issues)
- **Email**: support@hospital-management.com
- **Discord**: [Join our community](https://discord.gg/hospital-management)

## 🙏 **Acknowledgments**

- Django REST Framework for the robust backend
- React community for the excellent frontend tools
- PostgreSQL for reliable data storage
- All contributors who helped build this system

---

**Built with ❤️ for healthcare professionals to provide better patient care and streamlined operations.**
