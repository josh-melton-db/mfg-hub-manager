"""Line team lead my tasks tab."""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta


def show_my_tasks_tab():
    """Display the My Tasks tab with realistic logistics tasks organized for maximum efficiency."""
    
    # Get current time for dynamic time calculations
    now = datetime.now()
    
    # Calculate priority shipment processing time - next closest convenient hour
    current_minute = now.minute
    
    if current_minute < 30:
        # If before X:30, schedule for (X+1):30
        priority_processing_time = now + timedelta(hours=1)
        priority_processing_time = priority_processing_time.replace(minute=30, second=0, microsecond=0)
    else:
        # If X:30 or later, schedule for (X+2):00
        priority_processing_time = now + timedelta(hours=2)
        priority_processing_time = priority_processing_time.replace(minute=0, second=0, microsecond=0)
    
    # Calculate time until processing
    time_until_processing = priority_processing_time - now
    minutes_until = int(time_until_processing.total_seconds() // 60)
    
    # Other dynamic times remain the same
    inspection_due_time = now - timedelta(hours=2, minutes=30)  # Overdue by 2.5 hours
    pickup_time = now + timedelta(hours=2, minutes=5)
    
    # Format times for display
    priority_processing_str = priority_processing_time.strftime("%I:%M %p")
    inspection_due_str = inspection_due_time.strftime("%I:%M %p")
    pickup_time_str = pickup_time.strftime("%I:%M %p")
    
    # Calculate relative time strings
    priority_relative = f"{minutes_until} min"
    inspection_overdue_hours = int((now - inspection_due_time).total_seconds() // 3600)
    inspection_overdue_minutes = int(((now - inspection_due_time).total_seconds() % 3600) // 60)
    pickup_relative = "2h 5min"
    
    # Calculate upcoming task times
    upcoming_times = {
        "receiving": now + timedelta(hours=3),
        "sorting": now + timedelta(hours=3, minutes=30), 
        "loading": now + timedelta(hours=4),
        "dispatch": now + timedelta(hours=5, minutes=30)
    }
    
    # Initialize session state for modals
    if 'show_shipment_modal' not in st.session_state:
        st.session_state.show_shipment_modal = False
    if 'show_inspection_modal' not in st.session_state:
        st.session_state.show_inspection_modal = False
    if 'show_pickup_modal' not in st.session_state:
        st.session_state.show_pickup_modal = False
    if 'show_reroute_modal' not in st.session_state:
        st.session_state.show_reroute_modal = False
    if 'selected_task' not in st.session_state:
        st.session_state.selected_task = None
    
    # Modal functions
    @st.dialog("Priority Shipment Processing", width="large")
    def show_priority_shipment_modal():
        st.markdown(
            """
        <style>
        /* Modal styling */
        div[data-testid="stDialog"] {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            right: 0 !important;
            bottom: 0 !important;
            display: flex !important;
            align-items: flex-start !important;
            justify-content: center !important;
            z-index: 1000 !important;
            background: rgba(0, 0, 0, 0.5) !important;
            width: 100vw !important;
            height: 100vh !important;
            padding-top: 2rem !important;
            overflow-y: auto !important;
        }
        div[data-testid="stDialog"] > div {
            max-width: 1000px !important;
            width: 90vw !important;
            position: relative !important;
            background: white !important;
            border-radius: 12px !important;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2) !important;
            margin: 0 auto !important;
            max-height: calc(100vh - 4rem) !important;
            overflow-y: auto !important;
        }
        </style>
        """,
            unsafe_allow_html=True,
        )

        # Clean Header
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #f8fafc 0%, #ffffff 100%);
                border-bottom: 2px solid #e2e8f0;
                padding: 24px 32px;
                margin: -16px -16px 24px -16px;
            ">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <div style="
                            background: #fef3c7;
                            color: #92400e;
                            padding: 6px 12px;
                            border-radius: 6px;
                            font-size: 12px;
                            font-weight: 700;
                            text-transform: uppercase;
                            letter-spacing: 0.5px;
                            margin-bottom: 8px;
                            display: inline-block;
                        ">Express Lane Processing</div>
                        <h2 style="
                            margin: 0;
                            font-size: 24px;
                            font-weight: 700;
                            color: #111827;
                            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
                        ">Amazon Prime - Priority Batch</h2>
                        <p style="
                            margin: 4px 0 0 0;
                            color: #6b7280;
                            font-size: 14px;
                        ">Priority Client • Processing due in {priority_relative}</p>
                    </div>
                    <div style="
                        background: #3b82f6;
                        color: white;
                        padding: 12px 20px;
                        border-radius: 8px;
                        font-weight: 600;
                        text-align: center;
                    ">
                        <div style="font-size: 20px; margin-bottom: 2px;">{priority_processing_str}</div>
                        <div style="font-size: 12px; opacity: 0.9;">45 minutes</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Main content in two columns
        col1, col2 = st.columns([1.2, 1])

        with col1:
            # Shipment Information
            st.markdown("### 📦 Shipment Details")
            
            st.markdown(
                """
                <div style="
                    background: #f9fafb;
                    border: 1px solid #e5e7eb;
                    border-radius: 8px;
                    padding: 20px;
                    margin-bottom: 20px;
                ">
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">
                        <div>
                            <div style="font-size: 12px; color: #6b7280; text-transform: uppercase; font-weight: 600; margin-bottom: 4px;">Client Tier</div>
                            <div style="font-size: 16px; font-weight: 600; color: #111827;">Premium (Amazon Prime)</div>
                        </div>
                        <div>
                            <div style="font-size: 12px; color: #6b7280; text-transform: uppercase; font-weight: 600; margin-bottom: 4px;">Package Count</div>
                            <div style="font-size: 16px; font-weight: 600; color: #111827;">87 packages</div>
                        </div>
                        <div>
                            <div style="font-size: 12px; color: #6b7280; text-transform: uppercase; font-weight: 600; margin-bottom: 4px;">Priority Level</div>
                            <div style="font-size: 16px; font-weight: 600; color: #111827;">Express (Same-Day)</div>
                        </div>
                        <div>
                            <div style="font-size: 12px; color: #6b7280; text-transform: uppercase; font-weight: 600; margin-bottom: 4px;">Delivery Window</div>
                            <div style="font-size: 16px; font-weight: 600; color: #111827;">By 8:00 PM Today</div>
                        </div>
                    </div>
                    <div style="margin-top: 16px; padding-top: 16px; border-top: 1px solid #e5e7eb;">
                        <div style="font-size: 12px; color: #6b7280; text-transform: uppercase; font-weight: 600; margin-bottom: 4px;">Special Instructions</div>
                        <div style="font-size: 14px; color: #374151;">Temperature-controlled items • Fragile handling • Priority route assignment</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Processing Requirements
            st.markdown("### 🎯 Processing Requirements")
            requirements = [
                "Scan all 87 packages into express lane system",
                "Verify temperature-controlled items (24 packages)",
                "Apply fragile handling labels to designated packages",
                "Route to Bay 3 for priority dispatch truck"
            ]
            
            for req in requirements:
                st.markdown(f"• {req}")

            # Key Notes
            st.markdown("### 📝 Important Notes")
            st.info("""
            **Client Requirements:**
            • All packages must meet same-day delivery commitment
            • Temperature items require immediate processing (max 30 min)
            • Real-time tracking updates required every 15 minutes
            • Direct coordination with dispatch team for route optimization
            """)

        with col2:
            # Package Breakdown
            st.markdown("### 📦 Package Breakdown")
            
            # Package categories
            st.markdown("**By Category**")
            package_categories = [
                {"category": "Standard", "count": "45 packages", "zone": "Bay 3-A"},
                {"category": "Temperature-Controlled", "count": "24 packages", "zone": "Cold Bay 1"},
                {"category": "Fragile", "count": "12 packages", "zone": "Bay 3-B"},
                {"category": "Oversized", "count": "6 packages", "zone": "Bay 3-C"}
            ]
            
            for cat in package_categories:
                st.markdown(
                    f"""
                    <div style="
                        background: white;
                        border: 1px solid #e5e7eb;
                        border-radius: 6px;
                        padding: 12px;
                        margin-bottom: 8px;
                    ">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <div>
                                <div style="font-weight: 600; color: #111827; font-size: 14px;">{cat['category']}</div>
                                <div style="color: #6b7280; font-size: 12px;">{cat['zone']}</div>
                            </div>
                            <div style="font-weight: 700; color: #059669;">{cat['count']}</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.markdown("---")
            
            # Processing Tips
            st.markdown("**Processing Tips**")
            st.markdown(
                """
                <div style="
                    background: #eff6ff;
                    border-left: 4px solid #3b82f6;
                    padding: 12px;
                    border-radius: 4px;
                ">
                    <div style="font-size: 14px; color: #1e40af; font-weight: 600; margin-bottom: 8px;">Pro Tips:</div>
                    <div style="font-size: 13px; color: #374151; line-height: 1.4;">
                        • Process temperature items first - 30 min max<br>
                        • Use express lane scanners for faster throughput<br>
                        • Coordinate with loading team for immediate staging<br>
                        • Update tracking system in real-time
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Preparation Checklist
        st.markdown("---")
        st.markdown("### ✅ Processing Checklist")
        
        col1_prep, col2_prep = st.columns(2)
        
        with col1_prep:
            prep_tasks = [
                "Clear express lane processing area",
                "Verify scanner functionality",
                "Coordinate with temperature-controlled storage",
                "Reserve Bay 3 staging area"
            ]
            
            for task in prep_tasks:
                st.markdown(f"☐ {task}")
        
        with col2_prep:
            setup_tasks = [
                "Alert dispatch team for priority pickup",
                "Have fragile labels ready", 
                "Prepare routing documentation",
                "Set up real-time tracking updates"
            ]
            
            for task in setup_tasks:
                st.markdown(f"☐ {task}")

        # Action Buttons
        st.markdown("---")
        col1_action, col2_action, col3_action, col4_action = st.columns(4)

        with col1_action:
            if st.button("✅ Start Processing", type="primary", use_container_width=True):
                st.success("✅ Express lane processing initiated!")
                st.balloons()
                st.session_state.show_shipment_modal = False
                st.rerun()

        with col2_action:
            if st.button("📱 Call Dispatch", use_container_width=True):
                st.info("📱 Calling dispatch coordinator...")

        with col3_action:
            if st.button("📋 Print Labels", use_container_width=True):
                st.success("Printing priority routing labels...")

        with col4_action:
            if st.button("❌ Close", use_container_width=True):
                st.session_state.show_shipment_modal = False
                st.rerun()

    @st.dialog("Damage Inspection Details", width="large")
    def show_inspection_modal():
        task = st.session_state.selected_task
        
        # Calculate how long overdue
        overdue_str = f"{inspection_overdue_hours}h {inspection_overdue_minutes}m"
        
        st.markdown(
            f"""
        <div style="
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 50%, #b91c1c 100%);
            color: white;
            padding: 32px;
            border-radius: 20px;
            margin-bottom: 32px;
            position: relative;
            overflow: hidden;
            border: 3px solid #fca5a5;
            box-shadow: 0 0 30px rgba(239, 68, 68, 0.4);
        ">
            <div style="position: relative; z-index: 2;">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px;">
                    <div style="display: flex; align-items: center; gap: 16px;">
                        <div style="
                            background: rgba(255, 255, 255, 0.2);
                            padding: 16px;
                            border-radius: 20px;
                            backdrop-filter: blur(10px);
                        ">
                            <span style="font-size: 32px;">⚠️</span>
                        </div>
                        <div>
                            <div style="
                                background: #fee2e2;
                                color: #991b1b;
                                padding: 8px 16px;
                                border-radius: 25px;
                                font-size: 14px;
                                font-weight: 900;
                                text-transform: uppercase;
                                letter-spacing: 1px;
                                margin-bottom: 8px;
                                border: 2px solid #fca5a5;
                            ">OVERDUE - QUALITY INSPECTION</div>
                            <h1 style="
                                margin: 0;
                                font-size: 28px;
                                font-weight: 900;
                                letter-spacing: -0.02em;
                            ">IMMEDIATE INSPECTION REQUIRED</h1>
                        </div>
                    </div>
                    <div style="text-align: right;">
                        <div style="
                            background: rgba(255, 255, 255, 0.2);
                            padding: 12px 20px;
                            border-radius: 15px;
                            backdrop-filter: blur(10px);
                            border: 1px solid rgba(255, 255, 255, 0.3);
                        ">
                            <div style="
                                font-size: 24px;
                                font-weight: 900;
                                margin-bottom: 4px;
                            ">OVERDUE</div>
                            <div style="
                                font-size: 12px;
                                opacity: 0.9;
                                text-transform: uppercase;
                                letter-spacing: 1px;
                            ">By {overdue_str}</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        # Inspection Information
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 📋 Inspection Details")
            st.markdown(f"""
            **Client:** {task['details']['customer']}
            **Incident ID:** {task['details']['order_number']}
            **Affected Packages:** {task['details']['total']}
            **Inspection Status:** {task['details']['payment_status']}
            **Inspection Location:** {task['details']['location']}
            **Due Time:** {inspection_due_str} (overdue by {overdue_str})
            """)

        with col2:
            st.markdown("### 📦 Packages to Inspect")
            for item in task['details']['items']:
                st.markdown(f"• {item}")

        st.markdown("---")

        st.warning("""
        **PRIORITY ACTIONS REQUIRED:**
        
        • Sortation system jam caused potential damage
        • Inspect all packages for shipping viability
        • Document any damage with photos
        • Reroute damaged packages to claims processing
        """)

        # Inspection Process
        st.markdown("### ✅ Inspection Process")
        inspection_steps = [
            "Retrieve all 5 packages from quality control holding",
            "Visual inspection for external damage", 
            "Scan packages to check contents integrity",
            "Document findings in quality control system",
            "Route viable packages back to sortation",
            "Send damaged packages to claims department"
        ]

        for i, step in enumerate(inspection_steps, 1):
            st.markdown(f"{i}. {step}")

        # Action Buttons
        st.markdown("---")
        col1_action, col2_action, col3_action = st.columns(3)

        with col1_action:
            if st.button("✅ Start Inspection", type="primary", use_container_width=True):
                st.success("✅ Quality inspection initiated!")
                st.balloons()
                st.session_state.show_inspection_modal = False
                st.rerun()

        with col2_action:
            if st.button("📱 Call Supervisor", use_container_width=True):
                st.info("📱 Calling quality control supervisor...")

        with col3_action:
            if st.button("❌ Close", use_container_width=True):
                st.session_state.show_inspection_modal = False
                st.rerun()

    @st.dialog("Client Will-Call Pickup", width="large")
    def show_pickup_modal():
        task = st.session_state.selected_task
        
        st.markdown(
            f"""
        <div style="
            background: linear-gradient(135deg, #3b82f6 0%, #2563eb 50%, #1d4ed8 100%);
            color: white;
            padding: 32px;
            border-radius: 20px;
            margin-bottom: 32px;
            position: relative;
            overflow: hidden;
            border: 3px solid #93c5fd;
            box-shadow: 0 0 30px rgba(59, 130, 246, 0.4);
        ">
            <div style="position: relative; z-index: 2;">
                <div style="display: flex; align-items: center; gap: 16px; margin-bottom: 20px;">
                    <div style="
                        background: rgba(255, 255, 255, 0.2);
                        padding: 16px;
                        border-radius: 20px;
                        backdrop-filter: blur(10px);
                    ">
                        <span style="font-size: 32px;">🚚</span>
                    </div>
                    <div>
                        <div style="
                            background: #dbeafe;
                            color: #1e40af;
                            padding: 8px 16px;
                            border-radius: 25px;
                            font-size: 14px;
                            font-weight: 900;
                            text-transform: uppercase;
                            letter-spacing: 1px;
                            margin-bottom: 8px;
                            border: 2px solid #93c5fd;
                        ">WILL-CALL PICKUP</div>
                        <h1 style="
                            margin: 0;
                            font-size: 28px;
                            font-weight: 900;
                            letter-spacing: -0.02em;
                        ">ENTERPRISE CLIENT PICKUP</h1>
                        <div style="
                            font-size: 16px;
                            opacity: 0.9;
                            margin-top: 8px;
                        ">Scheduled for {pickup_time_str}</div>
                    </div>
                </div>
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        # Pickup Information
        st.markdown("### 📝 Pickup Details")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            **Client:** {task['details']['customer']}
            **Pickup Type:** {task['details']['return_reason']}
            **Package Count:** {task['details']['return_value']}
            **Pickup Location:** {task['details']['return_method']}
            **Scheduled Time:** {pickup_time_str}
            """)
            
        with col2:
            st.markdown("### 📦 Packages Ready")
            for item in task['details']['items']:
                st.markdown(f"• {item}")

        st.markdown("---")

        # Pickup Process Steps
        st.markdown("### 🚚 Pickup Process Steps")
        pickup_steps = [
            "Verify client representative ID and pickup authorization",
            "Retrieve all 15 packages from will-call staging area", 
            "Scan packages for pickup confirmation",
            "Load packages onto client vehicle",
            "Update tracking system with pickup completion",
            "Provide pickup confirmation documentation"
        ]

        for i, step in enumerate(pickup_steps, 1):
            st.markdown(f"{i}. {step}")

        # Action Buttons
        st.markdown("---")
        col1_action, col2_action, col3_action = st.columns(3)

        with col1_action:
            if st.button("✅ Process Pickup", type="primary", use_container_width=True):
                st.success("✅ Will-call pickup processed successfully!")
                st.balloons()
                st.session_state.show_pickup_modal = False
                st.rerun()

        with col2_action:
            if st.button("📋 Print Documentation", use_container_width=True):
                st.success("Printing pickup confirmation...")

        with col3_action:
            if st.button("❌ Close", use_container_width=True):
                st.session_state.show_pickup_modal = False
                st.rerun()

    @st.dialog("Emergency Shipment Reroute", width="large")
    def show_reroute_modal():
        task = st.session_state.selected_task
        
        st.markdown(
            f"""
        <div style="
            background: linear-gradient(135deg, #f59e0b 0%, #d97706 50%, #b45309 100%);
            color: white;
            padding: 32px;
            border-radius: 20px;
            margin-bottom: 32px;
            position: relative;
            overflow: hidden;
            border: 3px solid #fbbf24;
            box-shadow: 0 0 30px rgba(245, 158, 11, 0.4);
        ">
            <div style="position: relative; z-index: 2;">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px;">
                    <div style="display: flex; align-items: center; gap: 16px;">
                        <div style="
                            background: rgba(255, 255, 255, 0.2);
                            padding: 16px;
                            border-radius: 20px;
                            backdrop-filter: blur(10px);
                        ">
                            <span style="font-size: 32px;">✈️</span>
                        </div>
                        <div>
                            <div style="
                                background: #fef3c7;
                                color: #92400e;
                                padding: 8px 16px;
                                border-radius: 25px;
                                font-size: 14px;
                                font-weight: 900;
                                text-transform: uppercase;
                                letter-spacing: 1px;
                                margin-bottom: 8px;
                                border: 2px solid #fbbf24;
                            ">WEATHER EMERGENCY</div>
                            <h1 style="
                                margin: 0;
                                font-size: 28px;
                                font-weight: 900;
                                letter-spacing: -0.02em;
                            ">{task['title']}</h1>
                            <div style="
                                font-size: 16px;
                                opacity: 0.9;
                                margin-top: 8px;
                            ">{task['subtitle']}</div>
                        </div>
                    </div>
                    <div style="
                        background: rgba(255, 255, 255, 0.2);
                        padding: 12px 20px;
                        border-radius: 15px;
                        backdrop-filter: blur(10px);
                        border: 1px solid rgba(255, 255, 255, 0.3);
                        text-align: center;
                    ">
                        <div style="
                            font-size: 24px;
                            font-weight: 900;
                            margin-bottom: 4px;
                        ">{task['duration']}</div>
                        <div style="
                            font-size: 12px;
                            opacity: 0.9;
                            text-transform: uppercase;
                            letter-spacing: 1px;
                        ">Time Remaining</div>
                    </div>
                </div>
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

        # Emergency Information
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### ⚠️ Emergency Details")
            st.markdown(f"""
            **Operation:** {task['details']['operation']}
            **Priority Level:** {task['details']['priority_level']}
            **Affected Route:** {task['details']['affected_route']}
            **Reroute Destination:** {task['details']['reroute_destination']}
            **Package Count:** {task['details']['package_count']}
            **Time-Critical Packages:** {task['details']['time_critical']}
            """)

        with col2:
            st.markdown("### 📦 Package Information")
            st.markdown(f"""
            **Total Packages:** {task['details']['package_count']}
            
            **Breakdown by Client:**
            """)
            for client in task['details']['client_breakdown']:
                st.markdown(f"• {client}")
            
            st.markdown(f"""
            
            **Staging Location:** {task['details']['staging_location']}
            **Departure Deadline:** {task['details']['departure_deadline']}
            """)

        st.markdown("---")

        # Weather Alert
        st.error(f"""
        **🌩️ WEATHER ALERT:**
        
        {task['details']['weather_alert']}
        
        **Action Required:** All packages must be rerouted immediately to avoid delays.
        """)

        st.markdown("---")

        # Reroute Process
        st.markdown("### ✈️ Reroute Process Steps")
        reroute_steps = [
            "Scan all 42 package barcodes into system",
            "Print new Louisville routing labels for all packages", 
            "Apply reroute labels and mark as PRIORITY",
            "Stage packages at Bay 7 for transfer vehicle",
            "Coordinate with Louisville hub to confirm receiving capacity",
            "Update tracking system with new route and ETA",
            "Load packages and ensure time-critical items are flagged"
        ]

        for i, step in enumerate(reroute_steps, 1):
            st.markdown(f"{i}. {step}")

        # Action Buttons
        st.markdown("---")
        col1_action, col2_action, col3_action = st.columns(3)

        with col1_action:
            if st.button("✅ Start Reroute Process", type="primary", use_container_width=True):
                st.success("✅ Reroute process initiated! Labels printing...")
                st.balloons()
                st.session_state.show_reroute_modal = False
                st.rerun()

        with col2_action:
            if st.button("📞 Contact Louisville Hub", use_container_width=True):
                st.info("📞 Connecting to Louisville logistics coordinator...")

        with col3_action:
            if st.button("❌ Close", use_container_width=True):
                st.session_state.show_reroute_modal = False
                st.rerun()

    # Show modals if flags are set
    if st.session_state.show_shipment_modal:
        show_priority_shipment_modal()
        
    if st.session_state.show_inspection_modal:
        show_inspection_modal()
        
    if st.session_state.show_pickup_modal:
        show_pickup_modal()
        
    if st.session_state.show_reroute_modal:
        show_reroute_modal()
    
    # Task Overview Section
    st.markdown("### Task Overview")
    
    # Task summary metrics using consistent styling
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">3</div>
                    <div class="metric-badge negative">Due within 30 min</div>
                </div>
                <div class="metric-label"><span style="color: #dc2626; font-weight: 700;">URGENT</span> Tasks</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
    
    with col2:
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">5</div>
                    <div class="metric-badge info">3 Processing, 2 Pickups</div>
                </div>
                <div class="metric-label">Active Shipments</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
    
    with col3:
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">2</div>
                    <div class="metric-badge neutral">Next: {priority_processing_str}</div>
                </div>
                <div class="metric-label">Priority Processing</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
    
    with col4:
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">6</div>
                    <div class="metric-badge positive">+2 from yesterday</div>
                </div>
                <div class="metric-label">Completed Today</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    st.markdown("---")

    # Main task sections
    col_main, col_side = st.columns([2.5, 1])
    
    with col_main:
        # Priority Tasks Section
        st.markdown("#### PRIORITY TASKS <span style='color: #64748b; font-weight: 400; font-size: 14px;'>(Next 2 Hours)</span>", unsafe_allow_html=True)
        
        priority_tasks = [
            {
                "id": 1,
                "title": "Louisville Transfer - Weather Reroute",
                "subtitle": "42 packages need immediate processing (Walmart, Nike)",
                "time": f"{priority_processing_str} ({priority_relative})",
                "duration": "25 minutes",
                "type": "reroute",
                "priority": "urgent",
                "details": {
                    "operation": "Storm Bypass Reroute - Flight Diversion",
                    "priority_level": "Priority 1 - Weather Emergency",
                    "affected_route": "Memphis Hub → Dallas (Original)",
                    "reroute_destination": "Louisville Hub → Dallas (New Route)",
                    "package_count": "42 packages",
                    "time_critical": "16 packages (time-sensitive delivery)",
                    "client_breakdown": [
                        "Walmart: 28 packages (retail inventory)",
                        "Nike: 14 packages (athletic footwear)"
                    ],
                    "staging_location": "Bay 7 (Transfer Zone)",
                    "departure_deadline": "22 minutes remaining",
                    "weather_alert": "Severe thunderstorm system over Memphis causing flight groundings. Original air route unavailable. Ground transfer to Louisville hub required for connecting flight to Dallas."
                },
                "prep_items": [
                    "Scan all 42 package barcodes",
                    "Print Louisville routing labels",
                    "Stage packages at Bay 7 for transfer",
                    "Coordinate with Louisville hub for receiving"
                ]
            },
            {
                "id": 2,
                "title": "Damage Inspection - Zone 3",
                "subtitle": "5 packages flagged after sortation jam (Nike)",
                "time": f"Overdue (due {inspection_due_str})",
                "duration": "30 minutes",
                "type": "inspection",
                "priority": "overdue",
                "details": {
                    "customer": "Nike Quality Control",
                    "order_number": "QC-2024-0156",
                    "items": ["3 Priority packages (Nike footwear)", "2 Standard packages (Nike apparel)", "All require inspection"],
                    "total": "5 packages",
                    "payment_status": "Inspection Required",
                    "location": "QC Station 2"
                }
            },
            {
                "id": 3,
                "title": "Will-Call Pickup - Enterprise Customer",
                "subtitle": "Chewy.com - 15 packages ready",
                "time": f"{pickup_time_str} ({pickup_relative})",
                "duration": "20 minutes",
                "type": "pickup",
                "priority": "normal",
                "details": {
                    "customer": "Chewy.com",
                    "return_reason": "Scheduled pickup",
                    "items": ["15 packages staged", "Pet supplies time-sensitive"],
                    "return_value": "Enterprise contract",
                    "return_method": "Will-call desk pickup"
                }
            }
        ]
        
        for task in priority_tasks:
            # Task card with priority styling
            if task["priority"] == "urgent":
                border_color = "#f59e0b"
                bg_color = "#fef3c7"
                priority_label = "URGENT"
                priority_color = "#dc2626"
            elif task["priority"] == "overdue":
                border_color = "#ef4444"
                bg_color = "#fee2e2"
                priority_label = "OVERDUE"
                priority_color = "#dc2626"
            else:
                border_color = "#3b82f6"
                bg_color = "#dbeafe"
                priority_label = "NORMAL"
                priority_color = "#3b82f6"
            
            st.markdown(
                f"""
                <div style="
                    border-left: 4px solid {border_color};
                    background: {bg_color};
                    padding: 16px;
                    border-radius: 8px;
                    margin-bottom: 12px;
                ">
                    <div style="display: flex; justify-content: between; align-items: center; margin-bottom: 8px;">
                        <div style="flex: 1;">
                            <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 6px;">
                                <span style="
                                    background: {priority_color}; 
                                    color: white; 
                                    padding: 2px 8px; 
                                    border-radius: 4px; 
                                    font-size: 11px; 
                                    font-weight: 700;
                                    text-transform: uppercase;
                                ">{priority_label}</span>
                                <div style="font-weight: 700; font-size: 16px; color: #1e293b;">
                                    {task['title']}
                                </div>
                            </div>
                            <div style="color: #64748b; font-size: 14px; margin: 4px 0;">
                                {task['subtitle']}
                            </div>
                            <div style="color: #1e293b; font-weight: 600; font-size: 14px;">
                                <strong>Time:</strong> {task['time']} • <strong>Duration:</strong> {task['duration']}
                            </div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # Action buttons for each task
            col_btn1, col_btn2, col_btn3, col_btn4 = st.columns(4)
            
            with col_btn1:
                if st.button(f"Details", key=f"details_{task['id']}", use_container_width=True):
                    st.session_state.selected_task = task
                    if task["type"] == "shipment":
                        st.session_state.show_shipment_modal = True
                    elif task["type"] == "inspection":
                        st.session_state.show_inspection_modal = True
                    elif task["type"] == "pickup":
                        st.session_state.show_pickup_modal = True
                    elif task["type"] == "reroute":
                        st.session_state.show_reroute_modal = True
                    st.rerun()

            with col_btn2:
                if task["type"] == "shipment":
                    if st.button(f"Processing Checklist", key=f"prep_{task['id']}", use_container_width=True):
                        st.info("Opening processing checklist...")
                elif task["type"] == "inspection":
                    if st.button(f"Locate Packages", key=f"locate_{task['id']}", use_container_width=True):
                        st.info(f"Package location: {task['details']['location']}")
                elif task["type"] == "reroute":
                    if st.button(f"Print Labels", key=f"labels_{task['id']}", use_container_width=True):
                        st.success(f"Printing {task['details']['package_count']} routing labels to Bay 7 printer...")
                else:
                    if st.button(f"Review Packages", key=f"review_{task['id']}", use_container_width=True):
                        st.info("Opening package details...")
            
            with col_btn3:
                if st.button(f"Start Task", key=f"start_{task['id']}", use_container_width=True, type="primary"):
                    st.success(f"Started: {task['title']}")
                    st.balloons()
            
            with col_btn4:
                if st.button(f"Snooze 15min", key=f"snooze_{task['id']}", use_container_width=True):
                    st.info("Task snoozed for 15 minutes")
            
            st.markdown("<br>", unsafe_allow_html=True)

        # Upcoming Tasks Section with dynamic times
        st.markdown("#### UPCOMING TASKS <span style='color: #64748b; font-weight: 400; font-size: 14px;'>(Later Today)</span>", unsafe_allow_html=True)
        
        upcoming_tasks = [
            {"task": "Inbound Receiving - Amazon Shipment", "time": upcoming_times["receiving"].strftime("%I:%M %p"), "type": "receiving"},
            {"task": "Package Sorting - Zone 4 Operations", "time": upcoming_times["sorting"].strftime("%I:%M %p"), "type": "sorting"},
            {"task": "Loading Operations - Evening Dispatch", "time": upcoming_times["loading"].strftime("%I:%M %p"), "type": "loading"},
            {"task": "Route Coordination - Next Day Delivery", "time": upcoming_times["dispatch"].strftime("%I:%M %p"), "type": "dispatch"}
        ]
        
        for i, task in enumerate(upcoming_tasks):
            st.markdown(
                f"""
                <div style="
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    padding: 12px;
                    background: #f8fafc;
                    border-radius: 6px;
                    margin-bottom: 6px;
                    border: 1px solid #e2e8f0;
                ">
                    <div>
                        <span style="font-weight: 600; color: #1e293b;">▶ {task['task']}</span>
                    </div>
                    <div style="color: #64748b; font-size: 14px; font-weight: 600;">
                        {task['time']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    with col_side:
        # Quick Actions Panel
        st.markdown("#### QUICK ACTIONS")
        
        if st.button("Check Inbound Shipments", use_container_width=True):
            st.info("Checking for new inbound shipments...")
        
        if st.button("Report Package Issue", use_container_width=True):
            st.info("Opening issue reporting form...")
        
        if st.button("Request Team Assistance", use_container_width=True):
            st.success("Assistance request sent to operations manager")
        
        if st.button("Equipment Maintenance Alert", use_container_width=True):
            st.info("Alert sent: Equipment needs maintenance")
        
        if st.button("Take Break", use_container_width=True):
            st.success("Break started - coverage requested")

        st.markdown("---")
        
        # Current Focus Section
        st.markdown("#### CURRENT ASSIGNMENT")
        
        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 16px;
                border-radius: 12px;
                text-align: center;
                margin-bottom: 16px;
                border: 1px solid #e2e8f0;
            ">
                <div style="font-size: 18px; font-weight: 700; margin-bottom: 8px;">
                    Zone 3 - Processing
                </div>
                <div style="font-size: 14px; opacity: 0.9;">
                    Express Lane • Lead Operator
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Performance Today
        st.markdown("#### TODAY'S PERFORMANCE")
        
        performance_metrics = [
            {"label": "Tasks Completed", "value": "6/8", "color": "#10b981"},
            {"label": "Packages Processed", "value": "487", "color": "#3b82f6"},
            {"label": "Processing Rate", "value": "62/hr", "color": "#f59e0b"},
            {"label": "Quality Score", "value": "98.5%", "color": "#8b5cf6"}
        ]
        
        for metric in performance_metrics:
            st.markdown(
                f"""
                <div style="
                    display: flex;
                    justify-content: space-between;
                    padding: 8px 0;
                    border-bottom: 1px solid #e5e7eb;
                ">
                    <span style="color: #64748b; font-size: 14px;">• {metric['label']}</span>
                    <span style="color: {metric['color']}; font-weight: 700;">{metric['value']}</span>
                </div>
                """,
                unsafe_allow_html=True
            )
