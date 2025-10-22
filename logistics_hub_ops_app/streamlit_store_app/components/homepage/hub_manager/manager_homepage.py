"""Main hub manager homepage coordinator."""

import streamlit as st
from datetime import datetime

from .alerts_tab import show_manager_alerts_tab
from .analytics_tab import show_manager_analytics_tab
from .dashboard_tab import show_manager_dashboard_tab
from .inventory_tab import show_manager_inventory_tab
from .operations_tab import show_manager_operations_tab
from .team_tab import show_manager_team_tab


def show_hub_management_header():
    """Display logistics hub management context information for managers."""
    # Logistics hub management information
    hub_info = {
        "name": "San Francisco Distribution Hub",
        "address": "789 Market St, San Francisco, CA 94102",
        "phone": "(415) 555-9876",
        "hours": "24/7 Operations",
        "weather": "72°F ☀️",
        "regional_manager": "Michael Torres",
        "hub_code": "SFO-HUB-001",
        "team_size": "45 operators",
        "zones": "8 operational zones",
        "daily_target": "3,200 packages",
        "current_throughput": "2,850 packages",
        "performance": "89.1%"
    }
    
    # Calculate time and shift info
    now = datetime.now()
    current_time = now.strftime("%I:%M %p")
    
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: white;
            padding: 24px 28px;
            border-radius: 12px;
            margin-bottom: 20px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
            border: 1px solid #334155;
        ">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px;">
                <div>
                    <h3 style="margin: 0; font-size: 22px; font-weight: 700; color: white;">
                        📦 {hub_info['name']} - Operations Center
                    </h3>
                    <p style="margin: 6px 0 0 0; color: #cbd5e1; font-size: 15px;">
                        📍 {hub_info['address']} • Hub Code: {hub_info['hub_code']}
                    </p>
                </div>
                <div style="text-align: right;">
                    <div style="
                        background: rgba(34, 197, 94, 0.2);
                        border: 1px solid #22c55e;
                        padding: 10px 16px;
                        border-radius: 10px;
                    ">
                        <div style="font-size: 18px; font-weight: 700; margin-bottom: 2px; color: #22c55e;">
                            {hub_info['performance']} Target
                        </div>
                        <div style="font-size: 12px; opacity: 0.9; color: #cbd5e1;">
                            {current_time} • {hub_info['weather']}
                        </div>
                    </div>
                </div>
            </div>
            <div style="display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 20px; padding-top: 16px; border-top: 1px solid rgba(255, 255, 255, 0.2);">
                <div>
                    <div style="font-size: 12px; color: #94a3b8; text-transform: uppercase; font-weight: 600; margin-bottom: 6px;">Regional Manager</div>
                    <div style="font-size: 15px; font-weight: 600;">{hub_info['regional_manager']}</div>
                </div>
                <div>
                    <div style="font-size: 12px; color: #94a3b8; text-transform: uppercase; font-weight: 600; margin-bottom: 6px;">Operations Team</div>
                    <div style="font-size: 15px; font-weight: 600;">{hub_info['team_size']}</div>
                </div>
                <div>
                    <div style="font-size: 12px; color: #94a3b8; text-transform: uppercase; font-weight: 600; margin-bottom: 6px;">Today's Throughput</div>
                    <div style="font-size: 15px; font-weight: 600; color: #22c55e;">{hub_info['current_throughput']}</div>
                </div>
                <div>
                    <div style="font-size: 12px; color: #94a3b8; text-transform: uppercase; font-weight: 600; margin-bottom: 6px;">Operations</div>
                    <div style="font-size: 15px; font-weight: 600;">{hub_info['hours']}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_manager_homepage(selected_nav: str = "Dashboard"):
    """Display homepage content for hub managers based on navigation selection."""
    
    # Store current navigation in session state for notification tracking
    st.session_state.current_manager_tab = selected_nav
    
    # Map navigation selection to content
    if selected_nav == "Dashboard":
        show_manager_dashboard_tab()
    elif selected_nav == "Team Management":
        show_manager_team_tab()
    elif selected_nav == "Inventory":
        show_manager_inventory_tab()
    elif selected_nav == "Logistics Analytics":
        show_manager_analytics_tab()
    elif selected_nav == "Operations":
        show_manager_operations_tab()
    elif selected_nav == "Alerts":
        # Alerts tab now directly mapped
        show_manager_alerts_tab()
    else:
        # Default to Dashboard for any other selection
        show_manager_dashboard_tab()
