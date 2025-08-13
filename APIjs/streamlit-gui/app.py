import streamlit as st
import jwt
from api_client import APIClient
from datetime import datetime, timedelta
import json
import pandas as pd
import time

def init_session_state():
    """Initialize session state variables"""
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'user_data' not in st.session_state:
        st.session_state.user_data = None
    if 'api_client' not in st.session_state:
        st.session_state.api_client = APIClient()

def decode_token(token):
    """Decode JWT token to get user information"""
    try:
        # Decode without verification for demo purposes
        # In production, you should verify the signature
        decoded = jwt.decode(token, options={"verify_signature": False})
        return decoded
    except Exception as e:
        return None

def format_profit_loss(amount, show_dollar=True):
    """Format profit/loss with color coding: green if > 0, red if < 0, white if = 0"""
    if amount > 0:
        color = "green"
    elif amount < 0:
        color = "red"
    else:
        color = "white"
    
    dollar = "$" if show_dollar else ""
    return f"<span style='color:{color}; font-weight: bold;'>{dollar}{amount:.2f}</span>"

def login_page():
    """Display login page with signup option"""
    st.title("🎯 Poker Game Management System")
    
    # Initialize session state for page mode
    if 'show_signup' not in st.session_state:
        st.session_state.show_signup = False
    
    # Toggle between login and signup
    if st.session_state.show_signup:
        show_signup_form()
    else:
        show_login_form()

def show_login_form():
    """Display the login form"""
    st.subheader("Please log in to continue")
    
    with st.form("login_form"):
        email = st.text_input("Email", placeholder="Enter your email")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        submit_button = st.form_submit_button("Login", use_container_width=True)
        
        if submit_button:
            if email and password:
                # Attempt login
                response = st.session_state.api_client.login(email, password)
                
                if response.get("success", True) and "token" in response:
                    # Login successful
                    token = response["token"]
                    user_data = decode_token(token)
                    
                    if user_data:
                        st.session_state.logged_in = True
                        st.session_state.user_data = user_data
                        st.session_state.api_client.set_token(token)
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Failed to decode user information")
                else:
                    error_msg = response.get("error", "Login failed")
                    st.error(f"Login failed: {error_msg}")
            else:
                st.error("Please enter both email and password")
    
    # Add signup link
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Don't have an account? Sign up here", use_container_width=True, type="secondary"):
            st.session_state.show_signup = True
            st.rerun()

def show_signup_form():
    """Display the signup form"""
    st.subheader("Create New Account")
    
    with st.form("signup_form"):
        st.write("**Fill in your details to create an account:**")
        
        col1, col2 = st.columns(2)
        with col1:
            user_id = st.text_input("User ID*", placeholder="Enter unique user ID", help="This will be your unique identifier")
            email = st.text_input("Email*", placeholder="Enter your email address")
        with col2:
            password = st.text_input("Password*", type="password", placeholder="Enter your password")
            username = st.text_input("Username*", placeholder="Enter your display name")
        
        submit_button = st.form_submit_button("Create Account", use_container_width=True, type="primary")
        
        if submit_button:
            if user_id and email and password and username:
                # Prepare signup data according to the API format
                signup_data = {
                    "id": user_id,
                    "email": email,
                    "pass": password,
                    "username": username
                }
                
                with st.spinner("Creating your account..."):
                    response = st.session_state.api_client.create_user(signup_data)
                
                if response and response.get("success", True):
                    st.success("🎉 Account created successfully! Logging you in...")
                    
                    # Auto-login after successful signup
                    with st.spinner("Logging you in..."):
                        login_response = st.session_state.api_client.login(email, password)
                    
                    if login_response and login_response.get("success", True) and "token" in login_response:
                        token = login_response["token"]
                        user_data = decode_token(token)
                        
                        if user_data:
                            st.session_state.logged_in = True
                            st.session_state.user_data = user_data
                            st.session_state.api_client.set_token(token)
                            st.success("✅ Welcome to Poker Game Management!")
                            st.rerun()
                        else:
                            st.error("Account created but failed to auto-login. Please try logging in manually.")
                            st.session_state.show_signup = False
                            st.rerun()
                    else:
                        st.error("Account created but failed to auto-login. Please try logging in manually.")
                        st.session_state.show_signup = False
                        st.rerun()
                else:
                    error_msg = response.get("error", "Signup failed") if response else "No response from server"
                    st.error(f"❌ Signup failed: {error_msg}")
            else:
                st.error("⚠️ Please fill in all required fields")
    
    # Add back to login link
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Already have an account? Login here", use_container_width=True, type="secondary"):
            st.session_state.show_signup = False
            st.rerun()

def logout():
    """Logout user and clear session"""
    st.session_state.logged_in = False
    st.session_state.user_data = None
    st.session_state.api_client.set_token(None)
    st.rerun()

def main_app():
    """Main application after login"""
    user_data = st.session_state.user_data
    user_role = user_data.get("role", "user")
    username = user_data.get("username", "User")
    
    # Sidebar for navigation
    st.sidebar.title(f"Welcome, {username}!")
    
    if st.sidebar.button("Logout"):
        logout()
    
    st.sidebar.markdown("---")
    
    # Navigation based on role
    if user_role == "admin":
        pages = {
            "👤 My Profile": "admin_profile",
            "🎮 My Games": "admin_my_games", 
            "📊 Global Stats": "global",
            "👥 All Users": "all_users",
            "🎮 All Games": "all_games"
        }
    else:
        pages = {
            "👤 My Profile": "users",
            "🎮 My Games": "games"
        }
    
    # Page selection
    selected_page = st.sidebar.selectbox("Navigate to:", list(pages.keys()))
    page_key = pages[selected_page]
    
    # Display selected page
    if page_key == "users":
        show_user_profile_page()
    elif page_key == "games":
        show_user_games_page()
    elif page_key == "admin_profile":
        show_user_profile_page()  # Same as regular user profile
    elif page_key == "admin_my_games":
        show_user_games_page()  # Same as regular user games
    elif page_key == "global":
        show_global_page()
    elif page_key == "all_users":
        show_admin_users_page()
    elif page_key == "all_games":
        show_admin_games_page()

def show_admin_users_page():
    """Show all users management page for admin"""
    st.title("👥 All Users - Admin Management")
    
    # Get all users
    response = st.session_state.api_client.get_all_users()
    
    # Handle response format
    users = []
    if response.get("success", True) and "data" in response:
        users = response["data"]
    elif isinstance(response, list):
        users = response
    else:
        # Try to find users in the response
        for key in response.keys() if isinstance(response, dict) else []:
            if isinstance(response[key], list):
                users = response[key]
                break
    
    if not users:
        st.info("ℹ️ No users found")
        return
    
    # Statistics
    total_users = len(users)
    admin_users = len([u for u in users if u.get('role') == 'admin'])
    regular_users = total_users - admin_users
    deleted_users = len([u for u in users if u.get('isDeleted', False)])
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Users", total_users)
    with col2:
        st.metric("Admin Users", admin_users)
    with col3:
        st.metric("Regular Users", regular_users)
    with col4:
        st.metric("Deleted Users", deleted_users)
    
    st.divider()
    
    # Search and filter
    search_term = st.text_input("🔍 Search users", placeholder="Search by username or email...")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        role_filter = st.selectbox("Filter by role", ["All", "admin", "user"])
    with col2:
        status_filter = st.selectbox("Filter by status", ["All", "Active", "Deleted"])
    with col3:
        st.write("")  # Spacing
        if st.button("🔄 Refresh", help="Refresh user list"):
            st.rerun()
    
    # Filter users
    filtered_users = users
    if search_term:
        filtered_users = [u for u in filtered_users if 
                         search_term.lower() in u.get('username', '').lower() or
                         search_term.lower() in u.get('email', '').lower()]
    
    if role_filter != "All":
        filtered_users = [u for u in filtered_users if u.get('role') == role_filter]
    
    if status_filter == "Active":
        filtered_users = [u for u in filtered_users if not u.get('isDeleted', False)]
    elif status_filter == "Deleted":
        filtered_users = [u for u in filtered_users if u.get('isDeleted', False)]
    
    st.subheader(f"Users ({len(filtered_users)})")
    
    # Users table
    for user in filtered_users:
        with st.container():
            col1, col2, col3, col4 = st.columns([4, 1, 1, 2])
            
            with col1:
                # User info with status indicators
                role_icon = "👑" if user.get('role') == 'admin' else "👤"
                status_icon = "❌" if user.get('isDeleted', False) else "✅"
                
                st.write(f"{role_icon} {status_icon} **{user.get('username', 'N/A')}**")
                if user.get('email'):
                    st.caption(f"📧 {user['email']}")
                st.caption(f"🆔 {user.get('_id', 'N/A')}")
                
                # Show additional info if deleted
                if user.get('isDeleted', False):
                    st.caption("🗑️ This user is deleted")
            
            with col2:
                # Show user's game count from user statistics
                user_stats = user.get('userStatistics', {})
                game_count = user_stats.get('gamesRecorded', 0)
                st.metric("Games", game_count)
            
            with col3:
                if st.button(f"ℹ️ Details", key=f"details_user_{user['_id']}", 
                           help="View user details"):
                    st.session_state.view_user_id = user['_id']
                    st.rerun()
            
            with col4:
                # Action buttons
                button_col1, button_col2 = st.columns(2)
                
                with button_col1:
                    if not user.get('isDeleted', False):
                        if st.button(f"🔄 Soft Delete", key=f"soft_delete_{user['_id']}", 
                                   help="Mark as deleted (reversible)"):
                            result = st.session_state.api_client.delete_user_logical(user['_id'])
                            if result.get("success", True):
                                st.success("✅ User soft deleted")
                                time.sleep(1)
                                st.rerun()
                            else:
                                st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
                    else:
                        if st.button(f"↩️ Restore", key=f"restore_{user['_id']}", 
                                   help="Restore deleted user"):
                            # You'll need to implement restore functionality in API
                            st.info("Restore functionality not yet implemented")
                
                with button_col2:
                    if user.get('role') != 'admin':  # Don't allow deleting admin users
                        if st.button(f"🗑️ Delete", key=f"hard_delete_{user['_id']}", 
                                   type="secondary", help="Permanently delete user"):
                            st.session_state.delete_user_id = user['_id']
                            st.session_state.delete_user_name = user.get('username', 'User')
                            st.rerun()
                    else:
                        st.caption("🔒 Protected")
            
            st.divider()
    
    # Handle user deletion confirmation
    if 'delete_user_id' in st.session_state:
        st.error(f"⚠️ **PERMANENT DELETION WARNING**")
        st.warning(f"Are you sure you want to **permanently delete** user **'{st.session_state.delete_user_name}'**?")
        st.write("• This will completely remove the user from the database")
        st.write("• All their games will also be deleted") 
        st.write("• **This action cannot be undone**")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ CONFIRM PERMANENT DELETE", type="primary"):
                result = st.session_state.api_client.delete_user_physical(st.session_state.delete_user_id)
                if result.get("success", True):
                    st.success(f"✅ User '{st.session_state.delete_user_name}' permanently deleted")
                else:
                    st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
                del st.session_state.delete_user_id
                del st.session_state.delete_user_name
                time.sleep(2)
                st.rerun()
        
        with col2:
            if st.button("❌ Cancel"):
                del st.session_state.delete_user_id
                del st.session_state.delete_user_name
                st.rerun()
    
    # Handle user details view
    if 'view_user_id' in st.session_state:
        user_to_view = next((u for u in users if u['_id'] == st.session_state.view_user_id), None)
        
        if user_to_view:
            st.subheader(f"📋 User Details: {user_to_view.get('username', 'N/A')}")
            
            # Show all user data in a readable format
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Basic Information:**")
                st.write(f"• **ID:** `{user_to_view.get('_id', 'N/A')}`")
                st.write(f"• **Username:** {user_to_view.get('username', 'N/A')}")
                st.write(f"• **Email:** {user_to_view.get('email', 'N/A')}")
                st.write(f"• **Role:** {user_to_view.get('role', 'N/A')}")
                st.write(f"• **Status:** {'Deleted' if user_to_view.get('isDeleted', False) else 'Active'}")
            
            with col2:
                st.write("**Additional Data:**")
                # Show any other fields in the user object
                for key, value in user_to_view.items():
                    if key not in ['_id', 'username', 'email', 'role', 'isDeleted', 'pass', 'password']:
                        st.write(f"• **{key}:** {value}")
            
            # Show raw JSON for debugging
            with st.expander("🔧 Raw User Data (Debug)"):
                st.json(user_to_view)
            
            if st.button("❌ Close Details"):
                del st.session_state.view_user_id
                st.rerun()
    
    # Create new user section
    st.divider()
    st.subheader("➕ Create New User")
    
    with st.expander("Create User Form"):
        with st.form("create_user_form"):
            new_user_id = st.text_input("User ID", placeholder="Enter unique user ID")
            new_email = st.text_input("Email", placeholder="Enter email address")
            new_password = st.text_input("Password", type="password", placeholder="Enter password")
            new_username = st.text_input("Username", placeholder="Enter username")
            new_role = st.selectbox("Role", ["user", "admin"])
            
            if st.form_submit_button("➕ Create User", type="primary"):
                if new_user_id and new_email and new_password and new_username:
                    user_data = {
                        "id": new_user_id,
                        "email": new_email,
                        "pass": new_password,
                        "username": new_username,
                        "role": new_role
                    }
                    
                    response = st.session_state.api_client.create_user(user_data)
                    
                    if response.get("success", True):
                        st.success("✅ User created successfully!")
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(f"❌ Failed to create user: {response.get('error', 'Unknown error')}")
                else:
                    st.error("❌ Please fill in all fields")

def show_user_profile_page():
    """Show user's own profile page"""
    st.title("👤 My Profile")
    
    user_data = st.session_state.user_data
    user_id = user_data.get('_id')
    
    # Get fresh user data from API
    user_response = st.session_state.api_client.get_user(user_id)
    
    if user_response.get("success", True):
        # Extract user data from response
        if "data" in user_response:
            fresh_user_data = user_response["data"]
        elif isinstance(user_response, dict) and "_id" in user_response:
            fresh_user_data = user_response
        else:
            fresh_user_data = user_data
        
        # Create tabs for different sections
        tab1, tab2, tab3, tab4 = st.tabs(["📋 Basic Info", "📊 Statistics", "⭐ Favorite Players", "🔧 Update Profile"])
        
        with tab1:
            st.subheader("👤 Profile Information")
            
            # Create a nice info card
            with st.container():
                col1, col2, col3 = st.columns([2, 1, 1])
                
                with col1:
                    # Main profile details in a card-like format
                    st.markdown("### 📋 Account Details")
                    
                    # Display info in a cleaner format without disabled text inputs
                    st.markdown(f"**🆔 User ID:** `{fresh_user_data.get('_id', 'N/A')}`")
                    st.markdown(f"**📧 Email Address:** `{fresh_user_data.get('email', 'N/A')}`")
                    st.markdown(f"**👤 Username:** `{fresh_user_data.get('username', 'N/A')}`")
                    
                    # Role with badge-like display
                    role = fresh_user_data.get('role', 'N/A')
                    if role == 'admin':
                        st.markdown("**🔐 Role:** Administrator")
                    else:
                        st.markdown("**👤 Role:** User")
                
                with col2:
                    st.markdown("### 📅 Account Status")
                    
                    # Account status with icons
                    is_deleted = fresh_user_data.get('isDeleted', False)
                    if is_deleted:
                        st.error("❌ Account Deleted")
                    else:
                        st.success("✅ Account Active")
                    
                    # Creation date
                    created_date = fresh_user_data.get('created_at', 'N/A')
                    if created_date != 'N/A' and 'T' in created_date:
                        created_date = created_date.split('T')[0]
                    st.info(f"📅 Member since: {created_date}")
                    
                    # Quick stats if available
                    user_stats = fresh_user_data.get('userStatistics', {})
                    if user_stats:
                        games_count = user_stats.get('gamesRecorded', 0)
                        st.metric("🎮 Games Played", games_count)
                
                with col3:
                    show_profile_picture_section(user_id, fresh_user_data)
        
        with tab2:
            st.subheader("📊 Your Gaming Statistics")
            user_stats = fresh_user_data.get('userStatistics', {})
            
            if user_stats:
                # Main stats
                st.markdown("### 🎮 General Statistics")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Games Recorded", user_stats.get('gamesRecorded', 0))
                with col2:
                    st.metric("Problems Solved", user_stats.get('problemsSolved', 0))
                with col3:
                    st.metric("Winning Streak", user_stats.get('winningStreak', 0))
                
                # Personal Profit/Loss stats
                st.markdown("### 💰 Personal Performance")
                col1, col2, col3 = st.columns(3)
                with col1:
                    max_profit = user_stats.get('maxProfitPersonal', 0)
                    st.markdown(f"**Max Personal Profit**")
                    st.markdown(format_profit_loss(max_profit), unsafe_allow_html=True)
                with col2:
                    max_loss = user_stats.get('maxLossPersonal', 0)
                    st.markdown(f"**Max Personal Loss**")
                    st.markdown(format_profit_loss(max_loss), unsafe_allow_html=True)
                with col3:
                    st.metric("Max Chips on Table", user_stats.get('maxChipsOnTable', 0))
                
                # Game References for Personal Stats
                st.markdown("### 🎯 Your Best/Worst Game References")
                col1, col2 = st.columns(2)
                with col1:
                    if user_stats.get('maxProfitGameID'):
                        st.info(f"🏆 **Most Profitable Game ID:** {user_stats.get('maxProfitGameID')}")
                    if user_stats.get('maxLossGameID'):
                        st.error(f"💸 **Biggest Loss Game ID:** {user_stats.get('maxLossGameID')}")
                
                with col2:
                    if user_stats.get('maxChipsOnTableGameID'):
                        st.info(f"💰 **Max Chips Game ID:** {user_stats.get('maxChipsOnTableGameID')}")
                
                # All-time records (across all players you've seen)
                st.markdown("### 🌟 All-Time Records You've Witnessed")
                col1, col2 = st.columns(2)
                with col1:
                    max_profit_all = user_stats.get('maxProfitAll', 0)
                    st.markdown("**Biggest Win (All Players)**")
                    st.markdown(format_profit_loss(max_profit_all), unsafe_allow_html=True)
                    if user_stats.get('maxProfitAllName'):
                        st.success(f"🏆 **Winner:** {user_stats.get('maxProfitAllName')}")
                    if user_stats.get('maxProfitAllGameID'):
                        st.info(f"📊 **Game ID:** {user_stats.get('maxProfitAllGameID')}")
                
                with col2:
                    max_loss_all = user_stats.get('maxLossAll', 0)
                    st.markdown("**Biggest Loss (All Players)**")
                    st.markdown(format_profit_loss(max_loss_all), unsafe_allow_html=True)
                    if user_stats.get('maxLossAllName'):
                        st.error(f"💸 **Loser:** {user_stats.get('maxLossAllName')}")
                    if user_stats.get('maxLossAllGameID'):
                        st.info(f"📊 **Game ID:** {user_stats.get('maxLossAllGameID')}")
                
                # Raw Statistics (for debugging/completeness)
                with st.expander("🔍 View All Raw Statistics"):
                    st.json(user_stats)
            else:
                st.info("No gaming statistics available yet.")
        
        with tab3:
            st.subheader("⭐ Your Favorite Players")
            
            # Add refresh button
            if st.button("🔄 Refresh Favorite Players"):
                st.rerun()
            
            # Add new favorite player section
            with st.expander("➕ Add New Favorite Player"):
                with st.form("add_favorite_player_form"):
                    st.write("Add a new favorite player:")
                    player_name = st.text_input("Player Name*", placeholder="Enter player name")
                    phone = st.text_input("Phone*", placeholder="Enter phone number")
                    email = st.text_input("Email*", placeholder="Enter email address")
                    group = st.text_input("Group*", placeholder="Enter group name")
                    
                    if st.form_submit_button("Add Favorite Player"):
                        if player_name and phone and email and group:
                            player_data = {
                                "playerName": player_name,
                                "phone": phone,
                                "email": email,
                                "group": group
                            }
                            response = st.session_state.api_client.add_favorite_player(user_id, player_data)
                            if response.get("success", True):
                                st.success(f"✅ {player_name} has been added to your favorite players! Refresh the page to see the updated list.")
                                st.rerun()
                            else:
                                st.error(f"❌ Failed to add favorite player: {response.get('error', 'Unknown error')}")
                        else:
                            st.error("Please fill in all fields")
            
            # Display favorite players
            fav_players = fresh_user_data.get('favPlayers', [])
            if fav_players:
                st.write(f"**Total Favorite Players:** {len(fav_players)}")
                
                for i, player in enumerate(fav_players):
                    player_name = player.get('playerName', 'Unknown')
                    
                    # Create header with profile picture
                    header_col1, header_col2, header_col3 = st.columns([1, 4, 1])
                    
                    with header_col1:
                        # Show profile picture
                        player_profile = st.session_state.api_client.get_user_by_username(player_name)
                        if player_profile and player_profile.get('profilePicture'):
                            st.image(player_profile['profilePicture'], width=60, caption="")
                        else:
                            st.write("👤")
                    
                    with header_col2:
                        st.write(f"**{player_name}**")
                        st.write(f"Group: {player.get('group', 'N/A')}")
                        profit_loss = player.get('profitLoss', 0)
                        st.markdown(f"**P/L:** {format_profit_loss(profit_loss)}", unsafe_allow_html=True)
                    
                    with header_col3:
                        if st.button(f"🗑️", key=f"remove_fav_{i}", help="Remove from favorites"):
                            response = st.session_state.api_client.delete_favorite_player(
                                user_id, player.get('playerName')
                            )
                            if response.get("success", True):
                                st.success(f"✅ {player_name} has been removed from your favorite players! Refresh the page to see the updated list.")
                            else:
                                st.error(f"❌ Failed to remove: {response.get('error', 'Unknown error')}")
                    
                    # Additional details in expander
                    with st.expander(f"� More details for {player_name}"):
                        detail_col1, detail_col2 = st.columns(2)
                        
                        with detail_col1:
                            st.write(f"**Phone:** {player.get('phone', 'N/A')}")
                            st.write(f"**Email:** {player.get('email', 'N/A')}")
                        
                        with detail_col2:
                            if player.get('created'):
                                st.write(f"**Added:** {player.get('created')}")
                            if player.get('updated'):
                                st.write(f"**Updated:** {player.get('updated')}")
                    
                    # Add separator between players
                    if i < len(fav_players) - 1:
                        st.divider()
            else:
                st.info("No favorite players yet. Add some using the form above!")
        
        with tab4:
            st.subheader("🔧 Update Profile Information")
            
            col1, col2 = st.columns(2)
            
            with col1:
                with st.expander("Update Email"):
                    with st.form("update_email_form"):
                        old_email = st.text_input("Current Email", value=fresh_user_data.get('email', ''))
                        new_email = st.text_input("New Email")
                        
                        if st.form_submit_button("Update Email"):
                            if old_email and new_email:
                                response = st.session_state.api_client.update_user_email(
                                    user_id, new_email, old_email
                                )
                                if response.get("success", True):
                                    st.success("Email updated successfully! Please refresh the page to see changes.")
                                else:
                                    st.error(f"Failed to update email: {response.get('error', 'Unknown error')}")
                            else:
                                st.error("Please fill in both email fields")
                
                with st.expander("Update Username"):
                    with st.form("update_username_form"):
                        new_username = st.text_input("New Username", value=fresh_user_data.get('username', ''))
                        
                        if st.form_submit_button("Update Username"):
                            if new_username:
                                response = st.session_state.api_client.update_user_username(
                                    user_id, new_username
                                )
                                if response.get("success", True):
                                    st.success("Username updated successfully! Please refresh the page to see changes.")
                                else:
                                    st.error(f"Failed to update username: {response.get('error', 'Unknown error')}")
                            else:
                                st.error("Please enter a new username")
            
            with col2:
                with st.expander("Update Password"):
                    with st.form("update_password_form"):
                        old_password = st.text_input("Current Password", type="password")
                        new_password = st.text_input("New Password", type="password")
                        
                        if st.form_submit_button("Update Password"):
                            if old_password and new_password:
                                response = st.session_state.api_client.update_user_password(
                                    user_id, new_password, old_password
                                )
                                if response.get("success", True):
                                    st.success("Password updated successfully!")
                                else:
                                    st.error(f"Failed to update password: {response.get('error', 'Unknown error')}")
                            else:
                                st.error("Please fill in both password fields")
    else:
        st.error(f"Failed to load user data: {user_response.get('error', 'Unknown error')}")

def show_profile_picture_section(user_id, user_data):
    """Show profile picture upload/view section"""
    st.markdown("### 📸 Profile Picture")
    
    # Get current profile picture
    profile_pic = user_data.get('profilePicture', {})
    
    # Display current profile picture or placeholder
    if profile_pic and profile_pic.get('url'):
        st.image(profile_pic['url'], width=150, caption="Your Profile Picture")
        
        # Show remove button
        if st.button("🗑️ Remove Picture", key="remove_profile_pic"):
            with st.spinner("Removing picture..."):
                response = st.session_state.api_client.delete_profile_picture(user_id)
            
            if response and response.get("success", True):
                st.success("✅ Profile picture removed!")
                
                # Update user data in session state to remove the profile picture
                if "profilePicture" in st.session_state.user_data:
                    del st.session_state.user_data["profilePicture"]
                
                # Show confirmation
                st.info("🗑️ Your profile picture has been removed from the entire app!")
                
                # Auto-refresh to show the changes
                time.sleep(1)
                st.rerun()
            else:
                st.error(f"❌ Failed to remove: {response.get('error', 'Unknown error') if response else 'No response'}")
    else:
        # Show placeholder
        st.markdown("""
        <div style="width: 150px; height: 150px; border: 2px dashed #ccc; 
                    display: flex; align-items: center; justify-content: center; 
                    border-radius: 10px; margin-bottom: 10px;">
            <span style="color: #888; font-size: 48px;">👤</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("*No profile picture*")
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Upload new picture",
        type=['png', 'jpg', 'jpeg', 'gif'],
        help="Choose an image file (PNG, JPG, JPEG, GIF)",
        key="profile_pic_uploader"
    )
    
    if uploaded_file is not None:
        # Show preview
        st.image(uploaded_file, width=150, caption="Preview")
        
        # Upload button
        if st.button("📤 Upload Picture", key="upload_profile_pic", type="primary"):
            with st.spinner("Uploading picture..."):
                # Reset file pointer to beginning
                uploaded_file.seek(0)
                response = st.session_state.api_client.upload_profile_picture(user_id, uploaded_file)
            
            if response and response.get("success", True):
                # Show success message with details
                st.success("✅ Profile picture uploaded successfully!")
                
                # Show the uploaded image immediately
                if "profilePicture" in response and response["profilePicture"].get("url"):
                    st.image(response["profilePicture"]["url"], width=200, caption="✨ Your new profile picture!")
                
                # Update user data in session state to reflect the change
                st.session_state.user_data["profilePicture"] = response["profilePicture"]
                
                # Show additional success info
                st.info("🎉 Your profile picture has been updated across the entire app!")
                
                # Auto-refresh after a short delay to show the changes
                time.sleep(1)
                st.rerun()
            else:
                st.error(f"❌ Failed to upload: {response.get('error', 'Unknown error') if response else 'No response'}")

def show_games_page():
    """Show games page based on role"""
    user_data = st.session_state.user_data
    user_role = user_data.get("role", "user")
    
    if user_role == "admin":
        show_admin_games_page()
    else:
        show_user_games_page()

def show_admin_games_page():
    """Show all games management page for admin"""
    st.title("🎮 All Games - Admin Management")
    
    # Get all games
    response = st.session_state.api_client.get_all_games()
    
    # Handle response format
    games = []
    if response.get("success", True) and "data" in response:
        games = response["data"]
    elif isinstance(response, list):
        games = response
    else:
        # Try to find games in the response
        for key in response.keys() if isinstance(response, dict) else []:
            if isinstance(response[key], list):
                games = response[key]
                break
    
    if not games:
        st.info("ℹ️ No games found")
        return
    
    # Calculate statistics
    total_games = len(games)
    resolved_games = len([g for g in games if g.get('resolved', False)])
    unresolved_games = total_games - resolved_games
    total_cash = sum(g.get('totalCashOnTable', 0) for g in games)
    
    # Game types distribution
    game_types = {}
    for game in games:
        game_type = game.get('type', 'Unknown')
        game_types[game_type] = game_types.get(game_type, 0) + 1
    
    # Statistics display
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Games", total_games)
    with col2:
        st.metric("Resolved", resolved_games)
    with col3:
        st.metric("Unresolved", unresolved_games)
    with col4:
        st.metric("Total Cash", f"${total_cash:,.2f}")
    
    # Game types breakdown
    if game_types:
        st.subheader("📊 Game Types Distribution")
        type_cols = st.columns(len(game_types))
        for i, (game_type, count) in enumerate(game_types.items()):
            with type_cols[i]:
                st.metric(game_type, count)
    
    st.divider()
    
    # Search and filter controls
    search_term = st.text_input("🔍 Search games", placeholder="Search by game ID, type, location, or user...")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        type_filter = st.selectbox("Filter by type", ["All"] + list(game_types.keys()))
    with col2:
        status_filter = st.selectbox("Filter by status", ["All", "Resolved", "Unresolved"])
    with col3:
        sort_option = st.selectbox("Sort by", ["Game ID", "Date Created", "Total Cash", "Players"])
    with col4:
        st.write("")  # Spacing
        if st.button("🔄 Refresh", help="Refresh games list"):
            st.rerun()
    
    # Filter games
    filtered_games = games
    if search_term:
        filtered_games = [g for g in filtered_games if 
                         search_term.lower() in str(g.get('_id', '')).lower() or
                         search_term.lower() in g.get('type', '').lower() or
                         search_term.lower() in g.get('location', '').lower()]
    
    if type_filter != "All":
        filtered_games = [g for g in filtered_games if g.get('type') == type_filter]
    
    if status_filter == "Resolved":
        filtered_games = [g for g in filtered_games if g.get('resolved', False)]
    elif status_filter == "Unresolved":
        filtered_games = [g for g in filtered_games if not g.get('resolved', False)]
    
    # Sort games
    if sort_option == "Total Cash":
        filtered_games.sort(key=lambda x: x.get('totalCashOnTable', 0), reverse=True)
    elif sort_option == "Players":
        filtered_games.sort(key=lambda x: len(x.get('players', [])) or len(x.get('gamePlayers', [])), reverse=True)
    
    st.subheader(f"Games ({len(filtered_games)})")
    
    # Games display
    for game in filtered_games:
        with st.container():
            # Game header
            col1, col2, col3, col4 = st.columns([3, 1, 1, 2])
            
            with col1:
                status_icon = "✅" if game.get('resolved', False) else "⏳"
                st.write(f"{status_icon} **Game {game.get('_id', 'N/A')}**")
                st.caption(f"🎯 {game.get('type', 'Unknown Type')} • 📍 {game.get('location', 'Unknown Location')}")
                if game.get('gameUserNote'):
                    st.caption(f"📝 {game.get('gameUserNote')}")
            
            with col2:
                st.metric("Cash", f"${game.get('totalCashOnTable', 0):,.2f}")
            
            with col3:
                # Get player count - check both 'players' and 'gamePlayers' fields
                players_count = len(game.get('players', [])) or len(game.get('gamePlayers', []))
                st.metric("Players", players_count)
            
            with col4:
                # Action buttons
                btn_col1, btn_col2 = st.columns(2)
                
                with btn_col1:
                    if st.button(f"ℹ️ Details", key=f"details_game_{game.get('_id')}", 
                               help="View game details"):
                        st.session_state.view_game_id = game.get('_id')
                        st.rerun()
                
                with btn_col2:
                    if st.button(f"🗑️ Delete", key=f"delete_game_{game.get('_id')}", 
                               type="secondary", help="Delete game"):
                        st.session_state.delete_game_id = game.get('_id')
                        st.session_state.delete_game_name = f"Game {game.get('_id', 'Unknown')}"
                        st.rerun()
            
            # Show players preview
            players = game.get('players', []) or game.get('gamePlayers', [])
            if players:
                st.write("**Players:**")
                player_cols = st.columns(min(len(players), 4))  # Max 4 columns
                for i, player in enumerate(players[:4]):  # Show max 4 players
                    with player_cols[i]:
                        # Handle both 'profit' and 'profitLoss' fields
                        profit = player.get('profit', 0) or player.get('profitLoss', 0)
                        profit_color = format_profit_loss(profit)
                        st.markdown(f"• {player.get('playerName', 'Unknown')}: {profit_color}", unsafe_allow_html=True)
                
                if len(players) > 4:
                    st.caption(f"... and {len(players) - 4} more players")
            
            st.divider()
    
    # Handle game deletion confirmation
    if 'delete_game_id' in st.session_state:
        st.error(f"⚠️ **DELETION WARNING**")
        st.warning(f"Are you sure you want to delete **'{st.session_state.delete_game_name}'**?")
        st.write("• This will permanently remove the game from the database")
        st.write("• All associated player data will be lost")
        st.write("• **This action cannot be undone**")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ CONFIRM DELETE", type="primary"):
                result = st.session_state.api_client.delete_game(st.session_state.delete_game_id)
                if result.get("success", True):
                    st.success(f"✅ {st.session_state.delete_game_name} deleted successfully")
                else:
                    st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
                del st.session_state.delete_game_id
                del st.session_state.delete_game_name
                time.sleep(2)
                st.rerun()
        
        with col2:
            if st.button("❌ Cancel"):
                del st.session_state.delete_game_id
                del st.session_state.delete_game_name
                st.rerun()
    
    # Handle game details view
    if 'view_game_id' in st.session_state:
        game_to_view = next((g for g in games if g.get('_id') == st.session_state.view_game_id), None)
        
        if game_to_view:
            st.subheader(f"📋 Game Details: {game_to_view.get('_id', 'N/A')}")
            
            # Basic game info
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Game Information:**")
                st.write(f"• **ID:** `{game_to_view.get('_id', 'N/A')}`")
                st.write(f"• **Type:** {game_to_view.get('type', 'N/A')}")
                st.write(f"• **Location:** {game_to_view.get('location', 'N/A')}")
                st.write(f"• **User Game ID:** {game_to_view.get('userGameID', 'N/A')}")
                st.write(f"• **Status:** {'Resolved' if game_to_view.get('resolved', False) else 'Unresolved'}")
                st.write(f"• **Total Cash:** ${game_to_view.get('totalCashOnTable', 0):,.2f}")
                
                if game_to_view.get('gameUserNote'):
                    st.write(f"• **Notes:** {game_to_view.get('gameUserNote')}")
            
            with col2:
                st.write("**Actions Available:**")
                
                # Resolve/Unresolve game
                if not game_to_view.get('resolved', False):
                    if st.button("✅ Resolve Game", key="resolve_game_detail"):
                        result = st.session_state.api_client.resolve_game(
                            game_to_view.get('_id'), "Game resolved by admin"
                        )
                        if result.get("success", True):
                            st.success("✅ Game resolved!")
                            del st.session_state.view_game_id
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error(f"❌ Error: {result.get('error', 'Unknown error')}")
                else:
                    st.info("✅ Game is already resolved")
            
            # Players details
            players = game_to_view.get('players', []) or game_to_view.get('gamePlayers', [])
            if players:
                st.write("**Players:**")
                for i, player in enumerate(players):
                    with st.expander(f"Player {i+1}: {player.get('playerName', 'Unknown')}"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Name:** {player.get('playerName', 'N/A')}")
                            # Handle both 'profit' and 'profitLoss' fields
                            profit = player.get('profit', 0) or player.get('profitLoss', 0)
                            profit_color = format_profit_loss(profit)
                            st.markdown(f"**Profit/Loss:** {profit_color}", unsafe_allow_html=True)
                        
                        with col2:
                            # Show any other player data
                            for key, value in player.items():
                                if key not in ['playerName', 'profit', 'profitLoss']:
                                    st.write(f"**{key}:** {value}")
            
            # Show raw JSON for debugging
            with st.expander("🔧 Raw Game Data (Debug)"):
                st.json(game_to_view)
            
            if st.button("❌ Close Details"):
                del st.session_state.view_game_id
                st.rerun()
    
    # Create new game section
    st.divider()
    st.subheader("➕ Create New Game")
    
    with st.expander("Create Game Form"):
        with st.form("create_game_form"):
            game_id = st.text_input("Game ID", placeholder="Enter unique game ID")
            user_game_id = st.number_input("User Game ID", min_value=1, value=1)
            game_type = st.selectbox("Game Type", ["Texas Hold'em", "Omaha", "Seven Card Stud", "Other"])
            location = st.text_input("Location", placeholder="Enter game location")
            notes = st.text_area("Notes", placeholder="Any additional notes")
            
            if st.form_submit_button("➕ Create Game", type="primary"):
                if game_id and location:
                    game_data = {
                        "_id": game_id,
                        "userGameID": user_game_id,
                        "type": game_type,
                        "location": location,
                        "gameUserNote": notes
                    }
                    
                    response = st.session_state.api_client.create_game(game_data)
                    
                    if response.get("success", True):
                        st.success("✅ Game created successfully!")
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error(f"❌ Failed to create game: {response.get('error', 'Unknown error')}")
                else:
                    st.error("❌ Please fill in Game ID and Location")

def show_user_games_page():
    """Show user's own games page"""
    st.title("🎮 My Games")
    
    # Initialize tab selection in session state
    if 'games_tab' not in st.session_state:
        st.session_state.games_tab = "view"
    
    # Create tab buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📋 View My Games", use_container_width=True, 
                    type="primary" if st.session_state.games_tab == "view" else "secondary"):
            st.session_state.games_tab = "view"
            st.rerun()
    
    with col2:
        if st.button("➕ Create New Game", use_container_width=True,
                    type="primary" if st.session_state.games_tab == "create" else "secondary"):
            st.session_state.games_tab = "create"
            st.rerun()
    
    st.markdown("---")
    
    # Show content based on selected tab
    if st.session_state.games_tab == "view":
        show_user_games_list()
    else:
        show_create_game_form()

def show_user_games_list():
    """Show the list of user's games with filtering"""
    # Get the current user's ID from session state
    user_data = st.session_state.user_data
    user_id = user_data.get('_id')
    
    if not user_id:
        st.error("User ID not found. Please log in again.")
        return
    
    # Add filtering controls
    st.subheader("🔍 Filter Games")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        search_user_game_id = st.text_input("🎯 Search by Game ID", placeholder="Enter Game ID")
    
    with col2:
        resolution_filter = st.selectbox("🎯 Resolution Status", 
                                       ["All games", "Resolved games only", "Unresolved games only"])
    
    with col3:
        date_filter = st.selectbox("📅 Time Filter", 
                                 ["All Time", "Last 7 days", "Last 30 days", "Last 90 days", "Last Year"])
    
    # Call the user-specific games endpoint
    response = st.session_state.api_client.get_games_by_user(user_id)
    
    # Parse the response - check multiple possible formats
    games = []
    if response.get("success", True):
        if "games" in response:  # New format: { message: "...", games: [...] }
            games = response["games"]
        elif "data" in response:  # Old format: { success: true, data: [...] }
            games = response["data"]
        elif isinstance(response, list):  # Direct array format
            games = response
    
    if not games:
        st.info("No games found for your account")
        return
    
    # Apply filters
    filtered_games = games.copy()
    
    # Filter by User Game ID
    if search_user_game_id.strip():
        try:
            search_id = int(search_user_game_id.strip())
            filtered_games = [g for g in filtered_games if g.get('userGameID') == search_id]
        except ValueError:
            st.warning("User Game ID must be a number")
            filtered_games = []
    
    # Filter by resolved status
    if resolution_filter == "Resolved games only":
        filtered_games = [g for g in filtered_games if g.get('resolved', False)]
    elif resolution_filter == "Unresolved games only":
        filtered_games = [g for g in filtered_games if not g.get('resolved', False)]
    # If "All games" is selected, no filtering needed
    
    # Filter by time
    if date_filter != "All Time":
        now = datetime.now()
        if date_filter == "Last 7 days":
            cutoff = now - timedelta(days=7)
        elif date_filter == "Last 30 days":
            cutoff = now - timedelta(days=30)
        elif date_filter == "Last 90 days":
            cutoff = now - timedelta(days=90)
        elif date_filter == "Last Year":
            cutoff = now - timedelta(days=365)
        
        def parse_game_date(game):
            try:
                # Try to parse programRunTime or created_at field
                date_str = game.get('programRunTime') or game.get('created_at')
                if date_str:
                    # Handle various date formats
                    if 'T' in date_str:
                        return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                    else:
                        return datetime.strptime(date_str, '%Y-%m-%d')
                return None
            except:
                return None
        
        filtered_games = [g for g in filtered_games if parse_game_date(g) and parse_game_date(g) >= cutoff]
    
    # Display results
    if not filtered_games:
        st.warning("No games match your filter criteria")
        st.info(f"Total games available: {len(games)}")
        return
    
    # Check if any filters are applied (not default values)
    filters_applied = (
        search_user_game_id.strip() != "" or 
        resolution_filter != "All games" or 
        date_filter != "All Time"
    )
    
    if filters_applied:
        st.success(f"Found {len(filtered_games)} games matching your criteria")
        if len(filtered_games) != len(games):
            st.info(f"(Filtered from {len(games)} total games)")
    else:
        st.success(f"Here are your {len(filtered_games)} games")
    
    # Sort games by date (newest first)
    try:
        def get_sort_date(game):
            date_str = game.get('programRunTime') or game.get('created_at')
            if date_str:
                try:
                    if 'T' in date_str:
                        return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                    else:
                        return datetime.strptime(date_str, '%Y-%m-%d')
                except:
                    pass
            return datetime.min
        
        filtered_games.sort(key=get_sort_date, reverse=True)
    except:
        pass  # If sorting fails, just show in original order
    
    # Display games
    for i, game in enumerate(filtered_games):
        # Create expander title with key info
        game_id = game.get('_id', 'Unknown')
        game_type = game.get('type', 'Unknown Type')
        user_game_id = game.get('userGameID', 'N/A')
        resolved_status = "✅" if game.get('resolved', False) else "❌"
        
        with st.expander(f"{resolved_status} Game {user_game_id}: {game_type}"):
            # Game basic info
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📋 Game Details")
                st.write(f"**Game ID:** {game.get('_id', 'N/A')}")
                st.write(f"**User Game ID:** {game.get('userGameID', 'N/A')}")
                st.write(f"**Type:** {game.get('type', 'N/A')}")
                st.write(f"**Location:** {game.get('location', 'N/A')}")
                st.write(f"**Resolved:** {'✅ Yes' if game.get('resolved', False) else '❌ No'}")
                st.write(f"**Total Cash on Table:** ${game.get('totalCashOnTable', 0)}")
                
                # Show date if available
                date_str = game.get('programRunTime') or game.get('created_at')
                if date_str:
                    st.write(f"**Date:** {date_str.split('T')[0] if 'T' in date_str else date_str}")
                
                if game.get('gameUserNote'):
                    st.write(f"**Notes:** {game.get('gameUserNote')}")
                
                if game.get('resolvedString'):
                    st.write(f"**Resolution:** {game.get('resolvedString')}")
            
            with col2:
                # Show players in this game
                players = game.get('gamePlayers', game.get('players', []))
                if players:
                    st.subheader("👥 Players")
                    
                    # Create player display with profile pictures
                    user_profit = 0
                    username = user_data.get('username')
                    
                    for i, player in enumerate(players):
                        profit = player.get('profitLoss', player.get('profit', 0))
                        player_name = player.get('playerName', 'Unknown')
                        
                        # Create row for each player
                        player_col1, player_col2, player_col3 = st.columns([1, 3, 2])
                        
                        with player_col1:
                            # Show small profile picture
                            player_profile = st.session_state.api_client.get_user_by_username(player_name)
                            if player_profile and player_profile.get('profilePicture'):
                                st.image(player_profile['profilePicture'], width=40, caption="")
                            else:
                                st.write("👤")
                        
                        with player_col2:
                            st.write(f"**{player_name}**")
                            # Use smaller text and better formatting
                            buyin = player.get('buyIn', 0)
                            cashout = player.get('cashOut', 0)
                            st.caption(f"Buy In: ${buyin}")
                            st.caption(f"Cash Out: ${cashout}")
                        
                        with player_col3:
                            st.markdown(format_profit_loss(profit), unsafe_allow_html=True)
                        
                        # Track current user's profit
                        if player_name == username:
                            user_profit = profit
                        
                        # Add separator between players
                        if i < len(players) - 1:
                            st.divider()
                        
                        # Highlight user's performance
                        if user_profit != 0:
                            if user_profit > 0:
                                st.success(f"🎉 You won ${user_profit} in this game!")
                            else:
                                st.error(f"💸 You lost ${abs(user_profit)} in this game")
                        else:
                            st.info("🤝 You broke even in this game")
                
                # Show debts if any
                debts = game.get('gameDebts', game.get('debts', []))
                if debts:
                    st.subheader("💳 Game Debts")
                    for debt in debts:
                        payment_type = debt.get('paymentType', 'default')
                        st.write(f"💰 {debt.get('debtor', 'Unknown')} owes {debt.get('creditor', 'Unknown')}: ${debt.get('amount', 0)} ({payment_type})")
            
            # Game Actions Section (outside of the col2 to avoid nesting)
            st.markdown("---")
            st.subheader("🔧 Game Actions")
            
            # Create action buttons in a single row without nesting
            action_col1, action_col2, action_col3 = st.columns(3)
            
            # Initialize confirmation state for this game
            confirm_key = f"confirm_delete_{game.get('_id')}"
            if confirm_key not in st.session_state:
                st.session_state[confirm_key] = False
            
            with action_col1:
                if not st.session_state[confirm_key]:
                    if st.button("🗑️ Delete Game", 
                                key=f"delete_game_{game.get('_id')}",
                                use_container_width=True,
                                help="Permanently delete this game"):
                        st.session_state[confirm_key] = True
                        st.rerun()
                else:
                    st.warning("⚠️ Confirm deletion?")
            
            with action_col2:
                if st.session_state[confirm_key]:
                    if st.button("✅ Yes, Delete", 
                                key=f"yes_delete_{game.get('_id')}",
                                use_container_width=True,
                                type="primary"):
                        with st.spinner("Deleting game..."):
                            delete_response = st.session_state.api_client.delete_game(game.get('_id'))
                        
                        if delete_response.get("success", True):
                            st.success(f"✅ Game {user_game_id} deleted successfully!")
                            # Reset confirmation state
                            st.session_state[confirm_key] = False
                            st.rerun()
                        else:
                            st.error(f"❌ Failed to delete game: {delete_response.get('error', 'Unknown error')}")
                            st.session_state[confirm_key] = False
                elif not game.get('resolved', False):
                    if st.button("✅ Mark Resolved", 
                                key=f"resolve_game_{game.get('_id')}",
                                use_container_width=True,
                                help="Mark this game as resolved"):
                        resolve_string = f"Game resolved by {user_data.get('username')} on {datetime.now().strftime('%Y-%m-%d')}"
                        with st.spinner("Resolving game..."):
                            resolve_response = st.session_state.api_client.resolve_game(game.get('_id'), resolve_string)
                        
                        if resolve_response.get("success", True):
                            st.success(f"✅ Game {user_game_id} marked as resolved!")
                            st.rerun()
                        else:
                            st.error(f"❌ Failed to resolve game: {resolve_response.get('error', 'Unknown error')}")
                else:
                    st.info("✅ Game is resolved")
            
            with action_col3:
                if st.session_state[confirm_key]:
                    if st.button("❌ Cancel", 
                                key=f"no_delete_{game.get('_id')}",
                                use_container_width=True):
                        st.session_state[confirm_key] = False
                        st.rerun()
                else:
                    st.write("")  # Empty space
    
    # Show summary statistics
    if len(filtered_games) > 1:
        st.subheader("📊 Summary Statistics")
        col1, col2, col3, col4 = st.columns(4)
        
        total_games = len(filtered_games)
        resolved_games = len([g for g in filtered_games if g.get('resolved', False)])
        total_cash = sum(g.get('totalCashOnTable', 0) for g in filtered_games)
        
        # Calculate user's total profit from filtered games
        total_user_profit = 0
        total_user_buyins = 0
        total_user_cashouts = 0
        username = user_data.get('username')
        
        for game in filtered_games:
            players = game.get('gamePlayers', game.get('players', []))
            for player in players:
                if player.get('playerName') == username:
                    buyin = player.get('buyIn', 0)
                    cashout = player.get('cashOut', 0)
                    profit = player.get('profitLoss', player.get('profit', cashout - buyin))
                    
                    total_user_buyins += buyin
                    total_user_cashouts += cashout
                    total_user_profit += profit
                    break
        
        # Verify P/L calculation (should be cashouts - buyins)
        calculated_profit = total_user_cashouts - total_user_buyins

        with col1:
            st.metric("Total Games", total_games)
        with col2:
            st.metric("Resolved Games", resolved_games)
        with col3:
            # Color code buy-ins (neutral)
            st.metric("Total Buy-ins", f"${total_user_buyins:.2f}")
        with col4:
            # Color code cash-outs (green if positive)
            if total_user_cashouts > 0:
                st.markdown(f"**Total Cash-outs**")
                st.markdown(f"<h3 style='color: green; margin: 0;'>${total_user_cashouts:.2f}</h3>", unsafe_allow_html=True)
            else:
                st.metric("Total Cash-outs", f"${total_user_cashouts:.2f}")
        
        # Second row for P/L
        col5, col6 = st.columns(2)
        with col5:
            st.metric("Total Cash Played", f"${total_cash:.2f}")
        with col6:
            # Color code P/L using our utility function
            st.markdown("**Your Total P/L**")
            st.markdown(f"<h3 style='margin: 0;'>{format_profit_loss(calculated_profit)}</h3>", unsafe_allow_html=True)

def show_global_page():
    """Show global statistics page (admin only)"""
    st.title("📊 Global Statistics")
    
    # Get global stats
    response = st.session_state.api_client.get_global_stats()
    
    if response.get("success", True) and "data" in response:
        global_data = response["data"]
        
        # Display current stats
        st.subheader("Current Statistics")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Games Recorded", global_data.get("totalGamesRecorded", 0))
        with col2:
            st.metric("Problems Solved", global_data.get("totalProblemsSolved", 0))
        with col3:
            st.metric("Total Users", global_data.get("totalUsers", 0))
        
        # Management actions
        st.subheader("Management Actions")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Manual Updates:**")
            
            with st.form("update_global_form"):
                new_games = st.number_input("Total Games", value=global_data.get("totalGamesRecorded", 0), min_value=0)
                new_problems = st.number_input("Problems Solved", value=global_data.get("totalProblemsSolved", 0), min_value=0)
                new_users = st.number_input("Total Users", value=global_data.get("totalUsers", 0), min_value=0)
                
                if st.form_submit_button("Update Statistics"):
                    update_data = {
                        "totalGamesRecorded": new_games,
                        "totalProblemsSolved": new_problems,
                        "totalUsers": new_users
                    }
                    
                    update_response = st.session_state.api_client.update_global_stats(update_data)
                    
                    if update_response.get("success", True):
                        st.success("Statistics updated!")
                        st.rerun()
                    else:
                        st.error(f"Update failed: {update_response.get('error', 'Unknown error')}")
        
        with col2:
            st.write("**Quick Actions:**")
            
            # Increment/Decrement buttons
            if st.button("Reset All Statistics"):
                reset_response = st.session_state.api_client.reset_global_stats()
                if reset_response.get("success", True):
                    st.success("Statistics reset!")
                    st.rerun()
                else:
                    st.error(f"Reset failed: {reset_response.get('error', 'Unknown error')}")
            
            # Increment individual stats
            st.write("**Increment Stats:**")
            
            col_inc1, col_inc2, col_inc3 = st.columns(3)
            
            with col_inc1:
                if st.button("+1 Games"):
                    st.session_state.api_client.increment_global_stat("totalGamesRecorded", 1)
                    st.rerun()
            
            with col_inc2:
                if st.button("+1 Problems"):
                    st.session_state.api_client.increment_global_stat("totalProblemsSolved", 1)
                    st.rerun()
            
            with col_inc3:
                if st.button("+1 Users"):
                    st.session_state.api_client.increment_global_stat("totalUsers", 1)
                    st.rerun()
    else:
        st.error(f"Failed to load global statistics: {response.get('error', 'Unknown error')}")

def show_create_game_form():
    """Show form to create new game with players and debts management"""
    st.subheader("🎮 Create New Game")
    
    user_data = st.session_state.user_data
    user_id = user_data.get('_id')
    
    # Game creation form
    with st.form("create_game_form"):
        st.markdown("### 📋 Game Details")
        col1, col2 = st.columns(2)
        
        with col1:
            game_id = st.text_input("Game ID*", placeholder="Enter unique game ID")
            user_game_id = st.number_input("User Game ID*", min_value=1, value=1)
            game_type = st.selectbox("Game Type*", ["Texas Hold'em", "Omaha", "Seven Card Stud", "Mixed Games", "Other"])
        
        with col2:
            location = st.text_input("Location*", placeholder="Enter game location")
            notes = st.text_area("Notes", placeholder="Any additional notes about the game")
        
        st.markdown("### 👥 Players")
        st.write("Add players to your game:")
        
        # Initialize session state for players if not exists
        if 'game_players' not in st.session_state:
            st.session_state.game_players = []
        
        # Player input section
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            player_name = st.text_input("Player Name", key="player_name_input")
        with col2:
            buy_in = st.number_input("Buy In ($)", min_value=0.0, value=0.0, step=0.01, key="buy_in_input")
        with col3:
            cash_out = st.number_input("Cash Out ($)", min_value=0.0, value=0.0, step=0.01, key="cash_out_input")
        with col4:
            if st.form_submit_button("Add Player", type="secondary"):
                if player_name.strip():
                    profit_loss = cash_out - buy_in
                    new_player = {
                        "playerName": player_name.strip(),
                        "buyIn": buy_in,
                        "cashOut": cash_out,
                        "profitLoss": profit_loss
                    }
                    st.session_state.game_players.append(new_player)
                    st.success(f"Added {player_name}")
                else:
                    st.error("Player name is required")
        
        # Display current players
        if st.session_state.game_players:
            st.markdown("**Current Players:**")
            players_df = pd.DataFrame(st.session_state.game_players)
            st.dataframe(players_df, use_container_width=True)
            
            # Remove player functionality
            if st.session_state.game_players:
                player_to_remove = st.selectbox("Remove Player", 
                                               [""] + [p["playerName"] for p in st.session_state.game_players])
                if st.form_submit_button("Remove Selected Player", type="secondary") and player_to_remove:
                    st.session_state.game_players = [p for p in st.session_state.game_players 
                                                   if p["playerName"] != player_to_remove]
                    st.success(f"Removed {player_to_remove}")
        
        st.markdown("### 💳 Debts")
        st.write("Add debts between players:")
        
        # Initialize session state for debts
        if 'game_debts' not in st.session_state:
            st.session_state.game_debts = []
        
        # Debt input section
        if len(st.session_state.game_players) >= 2:
            player_names = [p["playerName"] for p in st.session_state.game_players]
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                debtor = st.selectbox("Debtor", [""] + player_names, key="debtor_select")
            with col2:
                creditor = st.selectbox("Creditor", [""] + player_names, key="creditor_select")
            with col3:
                debt_amount = st.number_input("Amount ($)", min_value=0.0, value=0.0, step=0.01, key="debt_amount_input")
            with col4:
                payment_type = st.selectbox("Payment Type", ["Cash", "BIT", "Bank Transfer", "Other"], key="payment_type_select")
            
            if st.form_submit_button("Add Debt", type="secondary"):
                if debtor and creditor and debt_amount > 0 and debtor != creditor:
                    new_debt = {
                        "debtor": debtor,
                        "creditor": creditor,
                        "amount": debt_amount,
                        "paymentType": payment_type
                    }
                    st.session_state.game_debts.append(new_debt)
                    st.success(f"Added debt: {debtor} owes {creditor} ${debt_amount}")
                else:
                    st.error("Please fill in valid debt information (debtor ≠ creditor)")
        else:
            st.info("Add at least 2 players to create debts between them")
        
        # Display current debts
        if st.session_state.game_debts:
            st.markdown("**Current Debts:**")
            debts_df = pd.DataFrame(st.session_state.game_debts)
            st.dataframe(debts_df, use_container_width=True)
            
            # Remove debt functionality
            debt_options = [f"{d['debtor']} → {d['creditor']} (${d['amount']})" 
                          for d in st.session_state.game_debts]
            debt_to_remove = st.selectbox("Remove Debt", [""] + debt_options)
            if st.form_submit_button("Remove Selected Debt", type="secondary") and debt_to_remove:
                debt_index = debt_options.index(debt_to_remove)
                removed_debt = st.session_state.game_debts.pop(debt_index)
                st.success(f"Removed debt: {removed_debt['debtor']} → {removed_debt['creditor']}")
        
        # Create game button
        if st.form_submit_button("🎮 Create Game", type="primary"):
            if game_id and location and st.session_state.game_players:
                # Calculate total cash on table
                total_cash = sum(p["buyIn"] for p in st.session_state.game_players)
                
                game_data = {
                    "_id": game_id,
                    "userGameID": user_game_id,
                    "type": game_type,
                    "location": location,
                    "gameUserNote": notes,
                    "totalCashOnTable": total_cash,
                    "gamePlayers": st.session_state.game_players,
                    "gameDebts": st.session_state.game_debts
                }
                
                response = st.session_state.api_client.create_game(game_data)
                
                if response.get("success", True):
                    st.success("🎉 Game created successfully! Switching to view games...")
                    # Clear the session state
                    st.session_state.game_players = []
                    st.session_state.game_debts = []
                    # Switch to view tab
                    st.session_state.games_tab = "view"
                    st.rerun()
                else:
                    st.error(f"Failed to create game: {response.get('error', 'Unknown error')}")
            else:
                st.error("Please fill in Game ID, Location, and add at least one player")
    
    # Clear all button outside form
    if st.button("🗑️ Clear All Data"):
        st.session_state.game_players = []
        st.session_state.game_debts = []
        st.success("All data cleared!")
        st.rerun()

def main():
    """Main application entry point"""
    st.set_page_config(
        page_title="Poker Game Management",
        page_icon="🎯",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    init_session_state()
    
    # Check if user is logged in
    if not st.session_state.logged_in:
        login_page()
    else:
        main_app()

if __name__ == "__main__":
    main()
