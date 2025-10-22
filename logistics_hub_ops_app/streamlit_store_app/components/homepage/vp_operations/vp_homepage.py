"""VP Logistics Operations homepage coordinator."""

import streamlit as st
from datetime import datetime

from .ai_insights_tab import show_ai_insights_tab
from .executive_dashboard_tab import show_executive_dashboard_tab
from .geographical_analysis_tab import show_geographical_analysis_tab
from .performance_metrics_tab import show_performance_metrics_tab
from .strategic_insights_tab import show_strategic_insights_tab


def show_executive_operations_header():
    """Display executive operations context information for VPs."""
    # Executive operations information
    executive_info = {
        "title": "Vice President, Logistics Operations",
        "region": "United States Operations",
        "coverage": "North American Distribution Network",
        "total_hubs": "47 facilities",
        "regions": "12 major regions",
        "employees": "18,500+ logistics staff",
        "quarterly_packages": "127M packages",
        "annual_target": "520M packages",
        "quarterly_progress": "91.2%",
        "network_capacity": "93.5%",
        "ceo": "Jennifer Williams",
        "board_meeting": "Next: Oct 15, 2024"
    }
    
    # Calculate time and performance metrics
    now = datetime.now()
    current_time = now.strftime("%I:%M %p %Z")
    
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #0c0a09 0%, #1c1917 50%, #292524 100%);
            color: white;
            padding: 28px 32px;
            border-radius: 16px;
            margin-bottom: 24px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
            border: 2px solid #44403c;
            position: relative;
            overflow: hidden;
        ">
            <div style="
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                height: 4px;
                background: linear-gradient(90deg, #f59e0b 0%, #eab308 50%, #facc15 100%);
            "></div>
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
                <div>
                    <div style="
                        background: rgba(245, 158, 11, 0.2);
                        color: #fbbf24;
                        padding: 6px 12px;
                        border-radius: 20px;
                        font-size: 12px;
                        font-weight: 700;
                        text-transform: uppercase;
                        letter-spacing: 0.5px;
                        margin-bottom: 8px;
                        display: inline-block;
                        border: 1px solid #f59e0b;
                    ">Executive Leadership</div>
                    <h2 style="margin: 0; font-size: 26px; font-weight: 800; color: white; line-height: 1.2;">
                        🚚 BrickMart Logistics - {executive_info['title']}
                    </h2>
                    <p style="margin: 8px 0 0 0; color: #d6d3d1; font-size: 16px; font-weight: 500;">
                        📦 {executive_info['region']} • {executive_info['total_hubs']} • {executive_info['employees']}
                    </p>
                </div>
                <div style="text-align: right;">
                    <div style="
                        background: rgba(34, 197, 94, 0.15);
                        border: 2px solid #22c55e;
                        padding: 14px 20px;
                        border-radius: 12px;
                        backdrop-filter: blur(10px);
                    ">
                        <div style="font-size: 22px; font-weight: 800; margin-bottom: 4px; color: #22c55e;">
                            {executive_info['quarterly_progress']}
                        </div>
                        <div style="font-size: 13px; color: #cbd5e1; font-weight: 600;">
                            Q3 Target Progress
                        </div>
                        <div style="font-size: 11px; opacity: 0.8; color: #a8a29e; margin-top: 4px;">
                            {current_time}
                        </div>
                    </div>
                </div>
            </div>
            <div style="display: grid; grid-template-columns: 1fr 1fr 1fr 1fr 1fr; gap: 24px; padding-top: 20px; border-top: 2px solid rgba(255, 255, 255, 0.1);">
                <div>
                    <div style="font-size: 11px; color: #a8a29e; text-transform: uppercase; font-weight: 700; margin-bottom: 8px; letter-spacing: 0.5px;">CEO</div>
                    <div style="font-size: 16px; font-weight: 700; color: #fbbf24;">{executive_info['ceo']}</div>
                </div>
                <div>
                    <div style="font-size: 11px; color: #a8a29e; text-transform: uppercase; font-weight: 700; margin-bottom: 8px; letter-spacing: 0.5px;">Quarterly Packages</div>
                    <div style="font-size: 16px; font-weight: 700; color: #22c55e;">{executive_info['quarterly_packages']}</div>
                </div>
                <div>
                    <div style="font-size: 11px; color: #a8a29e; text-transform: uppercase; font-weight: 700; margin-bottom: 8px; letter-spacing: 0.5px;">Network Capacity</div>
                    <div style="font-size: 16px; font-weight: 700; color: #3b82f6;">{executive_info['network_capacity']}</div>
                </div>
                <div>
                    <div style="font-size: 11px; color: #a8a29e; text-transform: uppercase; font-weight: 700; margin-bottom: 8px; letter-spacing: 0.5px;">Regions</div>
                    <div style="font-size: 16px; font-weight: 700;">{executive_info['regions']}</div>
                </div>
                <div>
                    <div style="font-size: 11px; color: #a8a29e; text-transform: uppercase; font-weight: 700; margin-bottom: 8px; letter-spacing: 0.5px;">Annual Target</div>
                    <div style="font-size: 16px; font-weight: 700; color: #f59e0b;">{executive_info['annual_target']}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_vp_homepage(selected_nav: str = "Executive Dashboard"):
    """Display homepage content for VP of Logistics Operations based on navigation selection."""
    
    # Map navigation selection to content
    if selected_nav == "Executive Dashboard":
        show_executive_dashboard_tab()
    elif selected_nav == "Regional Analytics":
        show_geographical_analysis_tab()
    elif selected_nav == "Hub Performance":
        show_performance_metrics_tab()
    elif selected_nav == "Strategic Planning":
        show_strategic_insights_tab()
    elif selected_nav == "Reports":
        show_ai_insights_tab()
    else:
        # Default to Executive Dashboard for any other selection
        show_executive_dashboard_tab()
