import requests
import streamlit as st
from typing import Optional, Dict, Any, List
import json

class APIClient:
    def __init__(self, base_url: str = "http://localhost:5500/api/v1"):
        self.base_url = base_url
        self.token = None
    
    def set_token(self, token: str):
        """Set the JWT token for authenticated requests"""
        self.token = token
    
    def get_headers(self) -> Dict[str, str]:
        """Get headers with authentication if token exists"""
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers
    
    def make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        """Make HTTP request to the API"""
        url = f"{self.base_url}{endpoint}"
        headers = self.get_headers()
        
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers)
            elif method.upper() == "POST":
                response = requests.post(url, headers=headers, json=data)
            elif method.upper() == "PUT":
                response = requests.put(url, headers=headers, json=data)
            elif method.upper() == "DELETE":
                response = requests.delete(url, headers=headers, json=data)
            else:
                return {"success": False, "error": f"Unsupported method: {method}"}
            
            # Handle response
            if response.status_code == 200 or response.status_code == 201:
                try:
                    response_data = response.json()
                    # If it's an array (like GET /users or GET /games), wrap it in a success format
                    if isinstance(response_data, list):
                        return {"success": True, "data": response_data}
                    # If it already has the expected structure, return as is
                    elif isinstance(response_data, dict):
                        # Add success flag if not present
                        if "success" not in response_data:
                            response_data["success"] = True
                        return response_data
                    else:
                        return {"success": True, "data": response_data}
                except:
                    return {"success": True, "message": "Request successful"}
            else:
                try:
                    error_data = response.json()
                    return {"success": False, "error": error_data.get("message", f"HTTP {response.status_code}")}
                except:
                    return {"success": False, "error": f"HTTP {response.status_code}: {response.text}"}
                    
        except requests.exceptions.ConnectionError:
            return {"success": False, "error": "Cannot connect to server. Make sure the Express.js server is running."}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    # Auth endpoints
    def login(self, email: str, password: str) -> Dict[str, Any]:
        """Login user and get JWT token"""
        data = {"email": email, "pass": password}
        return self.make_request("POST", "/users/login", data)
    
    # User endpoints
    def get_all_users(self) -> Dict[str, Any]:
        """Get all users (admin only)"""
        return self.make_request("GET", "/users")
    
    def get_user(self, user_id: str) -> Dict[str, Any]:
        """Get specific user"""
        return self.make_request("GET", f"/users/{user_id}")
    
    def create_user(self, user_data: Dict) -> Dict[str, Any]:
        """Create new user"""
        return self.make_request("POST", "/users", user_data)
    
    def delete_user_physical(self, user_id: str) -> Dict[str, Any]:
        """Physically delete user"""
        return self.make_request("DELETE", f"/users/{user_id}")
    
    def delete_user_logical(self, user_id: str) -> Dict[str, Any]:
        """Logically delete user"""
        return self.make_request("DELETE", f"/users/logical/{user_id}")
    
    def update_user_admin(self, user_id: str, user_data: Dict) -> Dict[str, Any]:
        """Update user data (admin only)"""
        return self.make_request("PUT", f"/users/{user_id}", user_data)
    
    def update_user_email(self, user_id: str, new_email: str, old_email: str) -> Dict[str, Any]:
        """Update user email"""
        data = {"newEmail": new_email, "oldEmail": old_email}
        return self.make_request("PUT", f"/users/email/{user_id}", data)
    
    def update_user_password(self, user_id: str, new_password: str, old_password: str) -> Dict[str, Any]:
        """Update user password"""
        data = {"newPassword": new_password, "oldPassword": old_password}
        return self.make_request("PUT", f"/users/password/{user_id}", data)
    
    def update_user_username(self, user_id: str, new_username: str) -> Dict[str, Any]:
        """Update user username"""
        data = {"newUsername": new_username}
        return self.make_request("PUT", f"/users/username/{user_id}", data)
    
    def get_user_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """Get user by username - searches through all users"""
        try:
            response = self.get_all_users()
            if response.get("success") and response.get("data"):
                users = response["data"]
                for user in users:
                    if user.get("username") == username:
                        return user
            return None
        except Exception as e:
            print(f"Error finding user by username: {e}")
            return None
    
    def add_favorite_player(self, user_id: str, player_data: Dict) -> Dict[str, Any]:
        """Add favorite player to user"""
        return self.make_request("POST", f"/users/favPlayer/{user_id}", player_data)
    
    def delete_favorite_player(self, user_id: str, player_name: str) -> Dict[str, Any]:
        """Delete favorite player from user"""
        data = {"favPlayerName": player_name}
        return self.make_request("DELETE", f"/users/favPlayer/{user_id}", data)
    
    # Game endpoints
    def get_all_games(self) -> Dict[str, Any]:
        """Get all games"""
        return self.make_request("GET", "/games")
    
    def get_games_by_user(self, user_id: str) -> Dict[str, Any]:
        """Get games for a specific user"""
        return self.make_request("GET", f"/games/user/{user_id}")
    
    def get_user_games(self, user_id: str) -> List[Dict[str, Any]]:
        """Get user games as a list (helper method)"""
        try:
            response = self.get_games_by_user(user_id)
            if response.get("success") and "data" in response:
                return response["data"]
            elif isinstance(response, list):
                return response
            return []
        except Exception as e:
            print(f"Error getting user games: {e}")
            return []
    
    def get_game(self, game_id: str) -> Dict[str, Any]:
        """Get specific game"""
        return self.make_request("GET", f"/games/{game_id}")
    
    def create_game(self, game_data: Dict) -> Dict[str, Any]:
        """Create new game"""
        return self.make_request("POST", "/games", game_data)
    
    def update_game(self, game_id: str, game_data: Dict) -> Dict[str, Any]:
        """Update game"""
        return self.make_request("PUT", f"/games/{game_id}", game_data)
    
    def delete_game(self, game_id: str) -> Dict[str, Any]:
        """Delete game"""
        return self.make_request("DELETE", f"/games/{game_id}")
    
    def resolve_game(self, game_id: str, resolved_string: str) -> Dict[str, Any]:
        """Resolve game"""
        data = {"resolvedString": resolved_string}
        return self.make_request("PUT", f"/games/resolve/{game_id}", data)
    
    def add_player_to_game(self, game_id: str, player_data: Dict) -> Dict[str, Any]:
        """Add player to game"""
        return self.make_request("POST", f"/games/player/{game_id}", player_data)
    
    def remove_player_from_game(self, game_id: str, player_name: str) -> Dict[str, Any]:
        """Remove player from game"""
        data = {"playerName": player_name}
        return self.make_request("DELETE", f"/games/player/{game_id}", data)
    
    def add_debt_to_game(self, game_id: str, debt_data: Dict) -> Dict[str, Any]:
        """Add debt to game"""
        return self.make_request("POST", f"/games/debt/{game_id}", debt_data)
    
    def remove_debt_from_game(self, game_id: str, debtor: str, creditor: str) -> Dict[str, Any]:
        """Remove debt from game"""
        data = {"debtor": debtor, "creditor": creditor}
        return self.make_request("DELETE", f"/games/debt/{game_id}", data)
    
    # Global endpoints
    def get_global_stats(self) -> Dict[str, Any]:
        """Get global statistics"""
        return self.make_request("GET", "/global")
    
    def update_global_stats(self, stats_data: Dict) -> Dict[str, Any]:
        """Update global statistics"""
        return self.make_request("PUT", "/global", stats_data)
    
    def increment_global_stat(self, field: str, value: int = 1) -> Dict[str, Any]:
        """Increment specific global statistic"""
        data = {"value": value}
        return self.make_request("PUT", f"/global/increment/{field}", data)
    
    def reset_global_stats(self) -> Dict[str, Any]:
        """Reset all global statistics"""
        return self.make_request("PUT", "/global/reset")
    
    def initialize_global_stats(self) -> Dict[str, Any]:
        """Initialize global statistics"""
        return self.make_request("POST", "/global")
    
    # Profile Picture endpoints
    def upload_profile_picture(self, user_id: str, image_file) -> Dict[str, Any]:
        """Upload profile picture for user"""
        url = f"{self.base_url}/users/profile-picture/{user_id}"
        headers = {}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        
        try:
            print(f"Uploading profile picture for user: {user_id}")
            print(f"URL: {url}")
            
            # Handle Streamlit UploadedFile object
            if hasattr(image_file, 'read'):
                # For Streamlit UploadedFile, read the content
                file_content = image_file.read()
                file_name = getattr(image_file, 'name', 'profile_picture.jpg')
                file_type = getattr(image_file, 'type', 'image/jpeg')
                print(f"File name: {file_name}, Type: {file_type}, Size: {len(file_content)} bytes")
                
                # Create a tuple for the files parameter
                files = {"profilePicture": (file_name, file_content, file_type)}
            else:
                # For regular file objects
                files = {"profilePicture": image_file}
            
            print("Sending request to server...")
            response = requests.post(url, headers=headers, files=files)
            print(f"Response status: {response.status_code}")
            print(f"Response text: {response.text}")
            
            if response.status_code == 200 or response.status_code == 201:
                try:
                    response_data = response.json()
                    if "success" not in response_data:
                        response_data["success"] = True
                    return response_data
                except:
                    return {"success": True, "message": "Profile picture uploaded successfully"}
            else:
                try:
                    error_data = response.json()
                    return {"success": False, "error": error_data.get("message", f"HTTP {response.status_code}")}
                except:
                    return {"success": False, "error": f"HTTP {response.status_code}: {response.text}"}
        except requests.exceptions.ConnectionError:
            return {"success": False, "error": "Cannot connect to server. Make sure the Express.js server is running."}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def delete_profile_picture(self, user_id: str) -> Dict[str, Any]:
        """Delete profile picture for user"""
        return self.make_request("DELETE", f"/users/profile-picture/{user_id}")
    
    def test_profile_picture_endpoint(self, user_id: str) -> Dict[str, Any]:
        """Test profile picture endpoint connectivity"""
        return self.make_request("GET", f"/users/test/profile-picture/{user_id}")
    
    def test_cloudinary_connection(self) -> Dict[str, Any]:
        """Test Cloudinary connection"""
        return self.make_request("GET", "/users/test/cloudinary")
