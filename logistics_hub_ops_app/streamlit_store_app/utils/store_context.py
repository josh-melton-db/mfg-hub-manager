"""Hub context management utilities."""

from datetime import datetime

import streamlit as st

# Fallback hub data for Memphis Distribution Center
MEMPHIS_FALLBACK = {
    "id": 83,
    "name": "Memphis Distribution Center", 
    "address": "2040 Airways Blvd",
    "city": "Memphis",
    "state": "TN",
    "zip_code": "38114",
    "phone": "(901) 555-4567",
    "email": "memphis.hub@logistics.com",
    "size_sqft": 125000,
    "rating": 4.6,
    "type": "regional-hub",
    "is_24_hour_operation": True,
    "latitude": 35.0456,
    "longitude": -89.9767,
    "region_id": "6",
    "hours": {
        "monday": {"open": "00:00", "close": "23:59"},
        "tuesday": {"open": "00:00", "close": "23:59"},
        "wednesday": {"open": "00:00", "close": "23:59"},
        "thursday": {"open": "00:00", "close": "23:59"},
        "friday": {"open": "00:00", "close": "23:59"},
        "saturday": {"open": "00:00", "close": "23:59"},
        "sunday": {"open": "00:00", "close": "23:59"},
    },
}


def _initialize_session_state():
    """Initialize session state variables with defaults."""
    defaults = {
        "store_id": None,
        "store_name": None,
        "user_role": None,
        "show_context_switcher": True,
        "store_details": None,
    }

    for key, default_value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default_value


def _set_fallback_hub():
    """Set the fallback hub context."""
    st.session_state.store_id = MEMPHIS_FALLBACK["id"]
    st.session_state.store_name = MEMPHIS_FALLBACK["name"]
    st.session_state.store_details = MEMPHIS_FALLBACK.copy()


def init_store_context():
    """Initialize hub context in session state."""
    # Initialize session state variables
    _initialize_session_state()

    # Auto-set hub to Memphis Distribution Center if not already set
    if not st.session_state.store_id:
        # Directly set to Memphis hub (hub_id '083')
        _set_fallback_hub()

    # Auto-set default role to vp_logistics_operations if not already set
    if not st.session_state.user_role:
        st.session_state.user_role = "vp_logistics_operations"


def toggle_context_switcher():
    """Toggle the visibility of the context switcher."""
    st.session_state.show_context_switcher = not st.session_state.show_context_switcher


def check_permission(permission: str) -> bool:
    """Check if current user role has a specific permission."""
    if not st.session_state.user_role:
        return False
    return st.session_state.config["roles"][st.session_state.user_role].get(
        permission, False
    )


def format_store_details(store_details: dict) -> str:
    """Format hub details for display."""
    # Get employee name from config
    employee_name = st.session_state.config["employees"][st.session_state.user_role][
        "name"
    ]
    role_title = st.session_state.user_role.replace("_", " ").title()

    # Handle 24/7 operations
    if store_details.get("is_24_hour_operation", False):
        hours_display = "24/7"
    else:
        current_day = datetime.now().strftime("%A").lower()
        hours = store_details["hours"][current_day]
        hours_display = f"{hours['open']} - {hours['close']}"

    # Clean hub name for display
    clean_hub_name = store_details["name"].strip()

    return (
        f"**Working as:** {employee_name} ({role_title})\n\n"
        f"**Hub:** {clean_hub_name}\n"
        f"**Type:** {store_details['type'].title()}\n"
        f"**Address:** {store_details['address']}\n"
        f"**Location:** {store_details['city']}, {store_details['state']} {store_details['zip_code']}\n"
        f"**Hours Today:** {hours_display}\n"
        f"**Size:** {store_details['size_sqft']:,} sq ft\n"
        f"**Rating:** {'⭐' * int(store_details['rating'])}"
    )


def show_context_selector():
    """Display the hub context selector."""
    if not st.session_state.show_context_switcher:
        return

    with st.sidebar:
        st.markdown("### Hub Context")

        # Fixed hub context - Memphis Distribution Center
        st.info("📦 **Fixed Hub Context**\nMemphis Distribution Center")

        # Role selection
        roles = list(st.session_state.config["roles"].keys())

        # Find current role index
        current_role_index = 0  # Default to first role (store_manager)
        if st.session_state.get("user_role") and st.session_state.user_role in roles:
            current_role_index = roles.index(st.session_state.user_role)

        def on_role_change():
            """Callback function when role changes."""
            selected_role = st.session_state.role_selector
            if selected_role != st.session_state.user_role:
                st.session_state.user_role = selected_role

        st.selectbox(
            "Select Role:",
            options=roles,
            index=current_role_index,
            format_func=lambda x: x.replace("_", " ").title(),
            key="role_selector",
            on_change=on_role_change,
        )

        # Show current role status
        if st.session_state.user_role:
            role_display = st.session_state.user_role.replace("_", " ").title()
            st.success(f"✅ Current Role: {role_display}")

        # Add demo controls for hub managers
        if st.session_state.user_role == "hub_manager":
            st.markdown("---")
            st.markdown("### 🎬 Demo Controls")
            
            # Import demo controls here to avoid circular imports
            try:
                from components.homepage.hub_manager.demo_alerts import show_demo_alert_controls
                show_demo_alert_controls()
            except ImportError:
                st.error("Demo system not available")

    # Show current context
    if st.session_state.store_name and st.session_state.user_role:
        st.sidebar.success(format_store_details(st.session_state.store_details))
    else:
        st.sidebar.warning("Please select a role to continue")


# COMMENTED OUT: Hub selection functionality (preserved for future use)
"""
def show_hub_selector():
    # Get hubs from database
    try:
        hubs_df = get_hubs()
        if hubs_df.empty:
            st.error("No hubs available. Please check your database connection.")
            return
        
        # Convert DataFrame to list of dicts for easier handling
        hubs = hubs_df.to_dict('records')
        
        # Create display names with format "City, State - Hub Name"
        hub_display_options = []
        hub_display_to_hub = {}
        
        for hub in hubs:
            # Clean hub name
            clean_name = hub["name"].strip()
            display_name = f"{hub['city']}, {hub['state']} - {clean_name}"
            hub_display_options.append(display_name)
            hub_display_to_hub[display_name] = hub
        
        # Find current selection index
        current_selection_index = None
        if st.session_state.get("store_name"):
            current_hub_name = st.session_state.store_name
            for i, (display_name, hub) in enumerate(hub_display_to_hub.items()):
                if hub["name"] == current_hub_name:
                    current_selection_index = i
                    break
        
        # Hub selection
        selected_hub_display = st.selectbox(
            "Select Hub:",
            options=hub_display_options,
            index=current_selection_index,
            placeholder="Choose a hub..."
        )
    except Exception as e:
        st.error(f"Error loading hubs: {str(e)}")
        st.info("Please check your database configuration.")
"""
