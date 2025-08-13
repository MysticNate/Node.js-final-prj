# Poker Game Management System - Streamlit GUI

This is a Streamlit-based GUI application that consumes the Express.js API for
managing poker games.

## Setup Instructions

1. **Install Python dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Make sure your Express.js server is running:**

   - The server should be running on `http://localhost:5500`
   - Start it with: `npm start` from the main API directory

3. **Run the Streamlit application:**

   ```bash
   streamlit run app.py
   ```

4. **Access the application:**
   - Open your browser to `http://localhost:8501`
   - Login with your existing user credentials

## Features

### For Admin Users:

- **Dashboard**: Overview of system statistics
- **Users Management**: View, create, and delete users
- **Games Management**: View, create, resolve, and delete games
- **Global Statistics**: View and manage global system statistics

### For Regular Users:

- **Dashboard**: Personal overview
- **My Profile**: Update personal information (email, username, password)
- **My Games**: View games they've participated in

## API Integration

The application uses the `api_client.py` module to interact with your Express.js
API:

- **Authentication**: JWT token-based authentication
- **CRUD Operations**: Full Create, Read, Update, Delete operations
- **Error Handling**: Graceful handling of API errors
- **Session Management**: Persistent login sessions

## File Structure

```
streamlit-gui/
├── app.py              # Main Streamlit application
├── api_client.py       # API client for Express.js backend
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Login Credentials

Use the same login credentials you have for your Express.js API:

- Email and password from your existing user database
- Admin users will have access to all management features
- Regular users will have limited access to their own data

## Notes

- Make sure your Express.js server allows CORS if you encounter connection
  issues
- The application automatically handles JWT token expiration
- All data modifications go through your Express.js API, maintaining data
  consistency
- The GUI is completely separate from your API code for safety
