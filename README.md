# FastAPI Blog and Authentication Service
## Project Overview
This is a robust and secure authentication service built with FastAPI. It provides user management and blog post functionality with a focus on modern security practices, including:

- **JWT (JSON Web Tokens):** Used for stateless authentication.
- Refresh Tokens: Implemented with a token revocation mechanism to prevent unauthorized access after logout.
- **Password Hashing:** Uses bcrypt via the passlib library for secure password storage.
- **Environment Variables:** Securely manages sensitive information like SECRET_KEY and database URLs using the python-dotenv library.
- **HTTP-only Cookies:** Stores refresh tokens in secure, HTTP-only cookies to mitigate Cross-Site Scripting (XSS) attacks.

The service is built with a clear separation of concerns, using routers for different API endpoints and an ORM (SQLAlchemy) for database interactions.

## Key Features
### User Management:

- Create a new user account.
- Securely login with username and password.
- Logout and revoke the refresh token.

### Authentication:

- Issue short-lived access tokens and long-lived refresh tokens.
- Refresh access tokens using a valid refresh token.
- Protect API endpoints with token-based authentication.

### Blog Management:

- Create, read, update, and delete blog posts.
- Associate blog posts with their respective user (owner).
- Access all blogs or only the blogs of the currently authenticated user.

Project Structure
```bash
Project
 ├──.env
 ├──README.md
 ├──requirments.txt
 └── pack/
    ├── main.py               # Main FastAPI application
    ├── database.py           # Define database for example sqlite
    ├── hashing.py            # Deal with hashing specifically with password hashing
    ├── models.py             # Create schema in this
    ├── oauth2password.py
    ├── schemas.py
    ├── __init__.py
    └── routers/
        ├── __init__.py
        ├── authentication.py 
        ├── blog.py           # Blog post endpoints
        └── user.py           # User management endpoints
    └── repository/
        ├── blog.py       # SQLAlchemy database configuration
        └── user.py        # Pydantic data models

```
### Getting Started
- Prerequisites
    - Python 3.10+
        ```bash
        pip (Python package installer)
        ```
### Installation
- Clone the repository:

    ```
    # Bash

    git clone https://github.com/abyshergill/FastAPI_Blog_and_Authentication_Service.git
    cd FastAPI_Blog_and_Authentication_Service
    ```
- Create a virtual environment (recommended):
    ```bash
        # Create Virtual environment with name .venv ( You can choose any name instead of .venv )
        python -m venv .venv     # Windows
        python3 -m venv .venv    # Linux/Mac

        # source Activate your Virtual enviroument  
        .venv/bin/activate       # On Windows, 
        .venv\Scripts\activate`  # On Mac and Linux
    ```
- Install the dependencies:

    ```Bash
    pip install -r requirements.txt
    ```

    <u>**Note:**</u> The requirements.txt file is assumed to contain the necessary libraries like **fastapi, uvicorn, sqlalchemy, passlib, python-jose, and python-dotenv.**

- Configuration
    - **Create a .env file:**
    In the root directory of your project, create a file named .env.

    - **Add environment variables:**
Add the following variables to your .env file. Replace the example values with your own secure, randomly generated secrets.
    ```Bash
    # Code snippet
    SECRET_KEY="your-super-secret-key-that-is-long-and-randomly-generated"
    ALGORITHM="HS256"
    DATABASE_URL="sqlite:///./blog.db/"
    ```
    **You can generate a strong secret key using Python:**

    ```Bash
    import secrets
    print(secrets.token_urlsafe(32))
    Running the Application
    Run the FastAPI server:
    ```
## Run the FASTAPI Application
```Bash
uvicorn pack.main:app --reload
```
### Access the API documentation:
- Your API will now be running on **http://127.0.0.1:8000.** 
- You can access the interactive API documentation (Swagger UI) at: **http://127.0.0.1:8000/docs**

### API Endpoints
The API is fully documented with FastAPI's automatic docs. Here is a summary of the main endpoints:

#### **User Section**
- Post **/login** 
- POST **/token/refresh** Refresh your access token.
- POST **/logout** 
- POST **/user/register**
- DELETE **/user/delete/{user_name}** Delete user by username
- GET **/user/myinfo**   Get the current user 


#### **Blog Section**
- GET **/blog/all**
- POST **/blog/create**
- GET **/blog/myblogs**
- PUT **/blog/update/{blog_title}**
- DELETE **/blog/delete/{blog_title}**

### Security Notes
- **HTTPS:** In production, ensure your application is served over HTTPS and that the secure=True flag is set for the refresh token cookie.

- **Database:** The current setup uses a SQLite database for simplicity. For production, consider using a more robust database like PostgreSQL or MySQL.

- **Secret Management:** The .env file is meant for local development. For production deployment, use a dedicated secrets management service provided by your cloud provider (e.g., AWS Secrets Manager, Google Cloud Secret Manager).