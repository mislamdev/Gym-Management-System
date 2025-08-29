# Gym Management System

A Django REST Framework-based backend for managing a gym, including user registration, authentication, memberships, classes, attendance, payments, feedback, and reporting. The project uses JWT authentication and provides a browsable, auto-generated API documentation with drf-spectacular.

## Features

- **User Management**: Registration, login (JWT), email verification, roles (Admin, Staff, Member)
- **Memberships**: Plans and subscriptions
- **Classes**: Fitness class management and member bookings
- **Attendance**: Track member attendance per class
- **Payments**: Record and report payments
- **Feedback**: Members can review classes
- **Reports**: Admin-only endpoints for membership, attendance, and payment analytics
- **API Documentation**: Swagger and Redoc via drf-spectacular

## Setup

1. **Clone the repository**

```bash
git clone <repo-url>
cd "Gym Management System"
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Apply migrations**

```bash
python manage.py migrate
```

4. **Create a superuser**

```bash
python manage.py createsuperuser
```

5. **Run the development server**

```bash
python manage.py runserver
```

## API Documentation

- **OpenAPI Schema (JSON):** `/api/schema/`
- **Swagger UI:** `/api/docs/`
- **Redoc:** `/api/redoc/`

## Main Endpoints

- **Users:** `/users/`
- **Memberships:** `/memberships/`
- **Classes:** `/classes/`
- **Attendance:** `/attendance/`
- **Payments:** `/payments/`
- **Feedback:** `/feedback/`
- **Reports:** `/reports/` (admin-only)

## Authentication

- JWT authentication via `/users/login/`
- Register via `/users/register/`
- Email verification via `/users/verify-email/`

## Customization

- API schema and docs are generated with [drf-spectacular](https://drf-spectacular.readthedocs.io/)
- Permissions and roles are enforced throughout the API

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -am 'Add some feature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Create a new Pull Request

## License

This project is licensed under the MIT License.

