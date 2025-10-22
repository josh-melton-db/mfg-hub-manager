"""Coordinator package type lookup and shipment info tab."""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta


def show_product_lookup_tab():
    """Display the Package Lookup tab with tools coordinators need for shipment processing."""
    
    # Header section with search
    st.markdown("### 🔍 Package Lookup & Shipment Info")
    
    # Quick search bar
    search_col1, search_col2, search_col3 = st.columns([3, 1, 1])
    
    with search_col1:
        search_query = st.text_input("🔍 Search packages (tracking #, destination, or scan barcode)", placeholder="e.g. 'TRACK-12345' or 'Memphis'")
    
    with search_col2:
        if st.button("🔍 Search", type="primary", use_container_width=True):
            if search_query:
                st.success(f"Searching for: {search_query}")
            else:
                st.warning("Please enter a search term")
    
    with search_col3:
        if st.button("📷 Scan Package", use_container_width=True):
            st.info("Opening barcode scanner...")

    st.markdown("---")

    # Main content area
    col_main, col_side = st.columns([2, 1])
    
    with col_main:
        # Quick stats for coordinators
        st.markdown("#### 📊 Your Zone Status")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(
                """
                <div style="background: #f8fafc; border-radius: 12px; padding: 16px; border-left: 4px solid #3b82f6; margin-bottom: 16px;">
                    <div style="font-size: 24px; font-weight: 700; color: #1e293b; margin-bottom: 4px;">342</div>
                    <div style="font-size: 12px; color: #64748b; text-transform: uppercase; font-weight: 600;">Packages in Zone</div>
                    <div style="font-size: 11px; color: #10b981; font-weight: 600;">Zone A - Outbound</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        with col2:
            st.markdown(
                """
                <div style="background: #f8fafc; border-radius: 12px; padding: 16px; border-left: 4px solid #f59e0b; margin-bottom: 16px;">
                    <div style="font-size: 24px; font-weight: 700; color: #1e293b; margin-bottom: 4px;">7</div>
                    <div style="font-size: 12px; color: #64748b; text-transform: uppercase; font-weight: 600;">Need Processing</div>
                    <div style="font-size: 11px; color: #f59e0b; font-weight: 600;">Your Tasks</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        with col3:
            st.markdown(
                """
                <div style="background: #f8fafc; border-radius: 12px; padding: 16px; border-left: 4px solid #10b981; margin-bottom: 16px;">
                    <div style="font-size: 24px; font-weight: 700; color: #1e293b; margin-bottom: 4px;">15</div>
                    <div style="font-size: 12px; color: #64748b; text-transform: uppercase; font-weight: 600;">Recipient Inquiries</div>
                    <div style="font-size: 11px; color: #10b981; font-weight: 600;">Today</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        with col4:
            st.markdown(
                """
                <div style="background: #f8fafc; border-radius: 12px; padding: 16px; border-left: 4px solid #8b5cf6; margin-bottom: 16px;">
                    <div style="font-size: 24px; font-weight: 700; color: #1e293b; margin-bottom: 4px;">23</div>
                    <div style="font-size: 12px; color: #64748b; text-transform: uppercase; font-weight: 600;">Inbound Shipments</div>
                    <div style="font-size: 11px; color: #8b5cf6; font-weight: 600;">This Week</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # High Volume Package Types
        st.markdown("#### 🔥 High Volume Package Types (Know These!)")
        
        trending_items = [
            {
                "name": "Priority Express Overnight",
                "sku": "PKG-EXP-001",
                "price": "High Priority",
                "location": "Zone A-15 (Express Bay)",
                "sizes": "Weight: up to 50 lbs",
                "colors": "Carriers: FedEx, UPS",
                "notes": "Must be processed before 6 PM - next-day delivery guarantee"
            },
            {
                "name": "Standard Ground Packages",
                "sku": "PKG-GRD-002", 
                "price": "Standard",
                "location": "Zone B-08 (Main Floor)",
                "sizes": "Weight: up to 70 lbs",
                "colors": "Carriers: All major carriers",
                "notes": "Bulk processing - verify destination zone before routing"
            },
            {
                "name": "Fragile Medical Supplies",
                "sku": "PKG-MED-003",
                "price": "High Priority",
                "location": "Zone C-12 (Climate Controlled)",
                "sizes": "Weight: Variable",
                "colors": "Carriers: Specialized medical",
                "notes": "Handle with care - temperature sensitive, special packaging required"
            }
        ]
        
        for item in trending_items:
            st.markdown(
                f"""
                <div style="background: #f8fafc; border-radius: 12px; padding: 20px; border-left: 4px solid #10b981; margin-bottom: 16px;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                        <div>
                            <div style="font-size: 18px; font-weight: 700; color: #1e293b; margin-bottom: 4px;">{item['name']}</div>
                            <div style="font-size: 14px; color: #64748b;">SKU: {item['sku']} • {item['price']}</div>
                        </div>
                        <div style="background: #10b981; color: white; padding: 6px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;">
                            🔥 TRENDING
                        </div>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 12px;">
                        <div>
                            <div style="font-size: 12px; color: #64748b; font-weight: 600; margin-bottom: 2px;">LOCATION</div>
                            <div style="font-size: 14px; color: #1e293b; font-weight: 600;">{item['location']}</div>
                        </div>
                        <div>
                            <div style="font-size: 12px; color: #64748b; font-weight: 600; margin-bottom: 2px;">SIZES</div>
                            <div style="font-size: 14px; color: #1e293b;">{item['sizes']}</div>
                        </div>
                    </div>
                    <div style="margin-bottom: 8px;">
                        <div style="font-size: 12px; color: #64748b; font-weight: 600; margin-bottom: 2px;">COLORS AVAILABLE</div>
                        <div style="font-size: 14px; color: #1e293b;">{item['colors']}</div>
                    </div>
                    <div style="background: #e0f2fe; padding: 8px; border-radius: 6px; border-left: 3px solid #0369a1;">
                        <div style="font-size: 12px; color: #64748b; font-weight: 600; margin-bottom: 2px;">💡 SALES TIP</div>
                        <div style="font-size: 13px; color: #0369a1; font-style: italic;">{item['notes']}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Quick Capacity Check Tool
        st.markdown("#### 📦 Quick Zone Capacity Check")
        
        stock_items = [
            {"item": "Zone A - Express Processing", "location": "A-Section", "stock": "3 slots left", "status": "low"},
            {"item": "Zone B - Standard Outbound", "location": "B-Section", "stock": "12 slots available", "status": "good"},
            {"item": "Zone C - Climate Controlled", "location": "C-Section", "stock": "At capacity", "status": "out"},
            {"item": "Zone D - Bulk Processing", "location": "D-Section", "stock": "8 slots available", "status": "good"},
        ]
        
        for item in stock_items:
            if item["status"] == "out":
                border_color = "#ef4444"
                bg_color = "#fee2e2"
                status_badge = "❌ OUT"
                badge_color = "#dc2626"
            elif item["status"] == "low":
                border_color = "#f59e0b"
                bg_color = "#fef3c7"
                status_badge = "⚠️ LOW"
                badge_color = "#d97706"
            else:
                border_color = "#10b981"
                bg_color = "#ecfdf5"
                status_badge = "✅ GOOD"
                badge_color = "#059669"
            
            st.markdown(
                f"""
                <div style="border-left: 4px solid {border_color}; background: {bg_color}; padding: 12px; border-radius: 8px; margin-bottom: 8px;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div style="flex: 1;">
                            <div style="font-weight: 600; color: #1e293b; margin-bottom: 4px;">{item['item']}</div>
                            <div style="font-size: 14px; color: #64748b;">📍 {item['location']} • Stock: {item['stock']}</div>
                        </div>
                        <div style="background: {badge_color}; color: white; padding: 4px 8px; border-radius: 12px; font-size: 11px; font-weight: 700;">
                            {status_badge}
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    with col_side:
        # Quick Actions Panel
        st.markdown("#### ⚡ Quick Actions")
        
        if st.button("📦 Track Package", use_container_width=True):
            st.info("Open package tracking or enter tracking number")
        
        if st.button("📋 Check Route Guide", use_container_width=True):
            st.info("Opening carrier route reference")
        
        if st.button("🔄 Report Capacity Issue", use_container_width=True):
            show_stock_report_form()
        
        if st.button("📞 Call Dispatch", use_container_width=True):
            st.info("Calling dispatch center extension 2255")
        
        if st.button("🚚 Check Carrier Schedule", use_container_width=True):
            st.info("Next pickup: 3:30 PM • Last pickup: 8:00 PM")

        st.markdown("---")
        
        # Your Processing Tasks
        st.markdown("#### 📦 Your Processing Tasks")
        
        restock_tasks = [
            {"item": "Priority Express Batch", "location": "Zone A-16", "priority": "high", "time": "Due 2:00 PM"},
            {"item": "Medical Supplies Route", "location": "Zone C-08", "priority": "medium", "time": "Due 4:00 PM"},
            {"item": "Bulk Standard Shipment", "location": "Zone D-22", "priority": "low", "time": "Due tomorrow"}
        ]
        
        for task in restock_tasks:
            if task["priority"] == "high":
                priority_color = "#dc2626"
                bg_color = "#fef2f2"
            elif task["priority"] == "medium":
                priority_color = "#d97706"
                bg_color = "#fffbeb"
            else:
                priority_color = "#059669"
                bg_color = "#f0fdf4"
            
            st.markdown(
                f"""
                <div style="background: {bg_color}; border-radius: 8px; padding: 12px; margin-bottom: 8px; border-left: 3px solid {priority_color};">
                    <div style="font-weight: 600; color: #1e293b; font-size: 14px; margin-bottom: 4px;">{task['item']}</div>
                    <div style="font-size: 12px; color: #64748b; margin-bottom: 4px;">📍 {task['location']}</div>
                    <div style="font-size: 11px; color: {priority_color}; font-weight: 600; text-transform: uppercase;">{task['time']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("---")
        
        # Carrier Service Quick Reference
        st.markdown("#### 📞 Quick Reference")
        
        quick_refs = [
            {"title": "Express Cutoff", "info": "6:00 PM daily"},
            {"title": "Pickup Schedule", "info": "Every 2 hours"},
            {"title": "Weight Limits", "info": "150 lbs max"},
            {"title": "Hazmat Handling", "info": "Zone E only"},
            {"title": "Claims Process", "info": "24hr window"}
        ]
        
        for ref in quick_refs:
            st.markdown(
                f"""
                <div style="display: flex; justify-content: space-between; padding: 6px 0; border-bottom: 1px solid #e5e7eb;">
                    <span style="font-size: 12px; font-weight: 600; color: #1e293b;">{ref['title']}</span>
                    <span style="font-size: 12px; color: #64748b;">{ref['info']}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("---")
        
        # Daily Goals
        st.markdown("#### 🎯 Today's Goals")
        
        st.markdown(
            """
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 16px; border-radius: 12px; text-align: center; margin-bottom: 16px;">
                <div style="font-size: 18px; font-weight: 700; margin-bottom: 8px;">Package Processing</div>
                <div style="font-size: 14px; opacity: 0.9;">Process 250+ packages today</div>
                <div style="font-size: 12px; opacity: 0.8; margin-top: 4px;">Progress: 187/250 ✨</div>
            </div>
            """,
            unsafe_allow_html=True
        )


def show_stock_report_form():
    """Show capacity reporting form for coordinators."""
    with st.form("coordinator_capacity_report"):
        st.markdown("**🔄 Report Capacity Issue**")
        
        issue_type = st.selectbox("Issue Type", 
            ["Zone at capacity", "Low capacity (< 5 slots)", "Equipment malfunction", "Routing issues", "Label printer down"])
        
        item_location = st.text_input("Zone Location", placeholder="e.g. Zone A-15, Express Bay")
        
        item_description = st.text_area("Issue Description", placeholder="Be specific: zone, carrier, package types affected, etc.")
        
        urgency = st.radio("Priority Level", 
            ["🔴 Urgent - Operations impacted", 
             "🟡 Medium - Needs attention today", 
             "🟢 Low - Can wait until tomorrow"])
        
        if st.form_submit_button("📤 Submit Report", type="primary"):
            st.success("✅ Capacity report sent to operations team!")
            st.info("📱 You'll receive an update within 30 minutes")
            st.balloons()
