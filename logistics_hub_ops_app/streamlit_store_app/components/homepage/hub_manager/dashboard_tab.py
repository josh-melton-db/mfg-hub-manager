"""Hub manager dashboard tab."""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time


def show_manager_dashboard_tab():
    """Display the Dashboard tab with key metrics."""
    
    # Priority Shipment Notification System
    # Initialize dashboard entry tracking when first entering dashboard
    if "dashboard_entry_time" not in st.session_state:
        st.session_state.dashboard_entry_time = time.time()
        st.session_state.vip_notification_shown = False
    
    # Check if we need to reset the timer (when navigating back to dashboard)
    # This ensures the notification can trigger again if they leave and come back
    current_nav = st.session_state.get("current_manager_tab", "Dashboard")
    if current_nav == "Dashboard":
        if st.session_state.get("last_nav") != "Dashboard":
            # User just navigated to Dashboard - reset timer
            st.session_state.dashboard_entry_time = time.time()
            st.session_state.vip_notification_shown = False
        st.session_state.last_nav = "Dashboard"
    
    # Check if 7 seconds have passed since entering the dashboard
    current_time = time.time()
    time_on_dashboard = current_time - st.session_state.dashboard_entry_time
    
    # Show VIP notification after 7 seconds
    if time_on_dashboard >= 7 and not st.session_state.vip_notification_shown:
        # Enhanced urgent toast notification with custom styling
        st.markdown(
            """
            <style>
            .urgent-toast {
                position: fixed;
                top: 20px;
                right: 20px;
                z-index: 9999;
                background: linear-gradient(135deg, #dc2626 0%, #b91c1c 50%, #991b1b 100%);
                color: white;
                padding: 20px 24px;
                border-radius: 16px;
                box-shadow: 0 20px 60px rgba(220, 38, 38, 0.4), 0 0 30px rgba(220, 38, 38, 0.3);
                border: 3px solid #fca5a5;
                animation: urgentPulse 2s infinite, slideInRight 0.5s ease-out;
                max-width: 400px;
                font-weight: 600;
                font-size: 16px;
                line-height: 1.4;
            }
            
            @keyframes urgentPulse {
                0% { box-shadow: 0 20px 60px rgba(220, 38, 38, 0.4), 0 0 30px rgba(220, 38, 38, 0.3); }
                50% { box-shadow: 0 25px 80px rgba(220, 38, 38, 0.6), 0 0 50px rgba(220, 38, 38, 0.5); }
                100% { box-shadow: 0 20px 60px rgba(220, 38, 38, 0.4), 0 0 30px rgba(220, 38, 38, 0.3); }
            }
            
            @keyframes slideInRight {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            
            .urgent-badge {
                background: #fbbf24;
                color: #92400e;
                padding: 4px 12px;
                border-radius: 20px;
                font-size: 12px;
                font-weight: 900;
                text-transform: uppercase;
                letter-spacing: 1px;
                margin-bottom: 8px;
                display: inline-block;
                animation: badgePulse 1.5s infinite;
            }
            
            @keyframes badgePulse {
                0%, 100% { transform: scale(1); }
                50% { transform: scale(1.05); }
            }
            </style>
            """,
            unsafe_allow_html=True
        )
        
        # Use enhanced toast with dramatic styling
        st.toast("🚨✈️ URGENT LOGISTICS ALERT ✈️🚨\n\nFlight AA4782 delayed - Critical shipment rerouting needed!\n\n⚡ IMMEDIATE ACTION REQUIRED ⚡", icon="📦")
        
        # Add a brief sound effect simulation with additional emphasis
        st.markdown(
            """
            <div class="urgent-toast">
                <div class="urgent-badge">🔴 URGENT PRIORITY</div>
                <div style="font-size: 20px; margin-bottom: 8px;">✈️ FLIGHT DELAY - SHIPMENT AT RISK</div>
                <div style="margin-bottom: 12px;">
                    <strong>Flight AA4782</strong> delayed by <span style="background: rgba(255,255,255,0.2); padding: 2px 8px; border-radius: 8px; font-weight: 900;">3 HOURS</span>
                </div>
                <div style="font-size: 14px; opacity: 0.95;">
                    📦 Priority cargo: Medical supplies<br>
                    ⚡ Client delivery commitment at risk<br>
                    🔄 Alternate routing required now
                </div>
            </div>
            
            <script>
                setTimeout(function() {
                    const toast = document.querySelector('.urgent-toast');
                    if (toast) {
                        toast.style.animation = 'urgentPulse 2s infinite, fadeOut 1s ease-in-out 8s forwards';
                    }
                }, 100);
                
                setTimeout(function() {
                    const toast = document.querySelector('.urgent-toast');
                    if (toast) {
                        toast.remove();
                    }
                }, 10000);
            </script>
            """,
            unsafe_allow_html=True
        )
        
        st.session_state.vip_notification_shown = True
    
    # More controlled refresh mechanism - only refresh twice: once at 3 seconds, once at 7 seconds
    # This is much less aggressive than every second but ensures the notification appears
    if not st.session_state.vip_notification_shown:
        if 2.5 <= time_on_dashboard < 3.5:
            # First check around 3 seconds - minimal delay
            time.sleep(0.5)
            st.rerun()
        elif 6.5 <= time_on_dashboard < 8.5:
            # Second check around 7 seconds to catch the notification
            time.sleep(0.5)
            st.rerun()
    
    # Create metrics using custom styling
    
    # Add CSS for badge color coding
    st.markdown(
        """
        <style>
        .metric-badge.negative {
            background: #fee2e2 !important;
            color: #dc2626 !important;
        }
        .metric-badge.warning {
            background: #fef3c7 !important;
            color: #f59e0b !important;
        }
        .metric-badge.positive {
            background: #dcfce7 !important;
            color: #16a34a !important;
        }
        .metric-badge.info {
            background: #dbeafe !important;
            color: #3b82f6 !important;
        }
        .metric-badge.neutral {
            background: #f1f5f9 !important;
            color: #64748b !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Executive overview using custom HTML styling for consistency
    st.markdown("### Today's Performance")
    
    # First row of metrics - Core Daily Performance (showing underperformance)
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">2,785</div>
                    <div class="metric-badge negative">87% of target</div>
                </div>
                <div class="metric-label">Daily Throughput vs Target (3,200)</div>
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
                    <div class="metric-value">487</div>
                    <div class="metric-badge negative">-12% vs yesterday</div>
                </div>
                <div class="metric-label">Packages per Hour</div>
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
                    <div class="metric-value">38/45</div>
                    <div class="metric-badge warning">84% coverage</div>
                </div>
                <div class="metric-label">Operator Coverage (7 absences)</div>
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
                    <div class="metric-value">23.5 min</div>
                    <div class="metric-badge warning">Target: <20 min</div>
                </div>
                <div class="metric-label">Avg Processing Time</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    # Second row of metrics - Operational Efficiency (showing areas of concern)
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">94.2%</div>
                    <div class="metric-badge positive">Above target (93%)</div>
                </div>
                <div class="metric-label">On-Time Delivery Rate</div>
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
                    <div class="metric-value">73</div>
                    <div class="metric-badge negative">-15% vs last week</div>
                </div>
                <div class="metric-label">Packages per Operator Hour</div>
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
                    <div class="metric-value">42</div>
                    <div class="metric-badge info">Avg reroute: 45 min</div>
                </div>
                <div class="metric-label">Priority Shipments Pending</div>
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
                    <div class="metric-value">2.1%</div>
                    <div class="metric-badge warning">Above target (1.5%)</div>
                </div>
                <div class="metric-label">Package Damage Rate</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    st.markdown("---")

    # Throughput vs Target Chart with context about priority shipments
    st.markdown("#### Today's Throughput vs Target")
    
    # Add context about performance and priority shipment importance
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(
            """
            <div style="
                background: #ffffff;
                border-left: 4px solid #dc2626;
                border: 1px solid #fecaca;
                border-radius: 6px;
                padding: 16px 20px;
                margin-bottom: 16px;
                font-size: 16px;
                font-weight: 600;
                color: #1f2937;
                box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
            ">
                <div style="color: #dc2626; font-weight: 700; margin-bottom: 8px;">Performance Alert</div>
                <div style="margin-bottom: 4px;">Currently tracking behind daily throughput target</div>
                <div style="font-size: 14px; color: #6b7280; font-weight: 500;">
                    415 packages behind target with 8 hours remaining
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col2:
        # Gap to target
        gap_to_target = 3200 - 2785  # 415 package gap
        st.metric(
            label="Gap to Target",
            value=f"{gap_to_target} pkgs",
            delta="8 hours remaining",
            delta_color="inverse"
        )
    
    # Get current time
    current_hour = datetime.now().hour
    
    # For demo purposes, ensure we have some actual data by setting a reasonable current hour
    # If it's very early or very late, use a default hour that will show some data
    if current_hour < 8:
        demo_current_hour = 14  # 2 PM for demo
    elif current_hour > 22:
        demo_current_hour = 20  # 8 PM for demo
    else:
        demo_current_hour = current_hour
    
    # Generate hourly throughput data for today
    hours = list(range(6, 23))  # Hub operations from 6 AM to 10 PM
    np.random.seed(42)  # For consistent demo data
    
    # Mock hourly throughput data - showing underperformance to align with metrics
    hourly_throughput = []
    hourly_targets = []
    hourly_forecast = []
    
    for hour in hours:
        # Set targets
        if 11 <= hour <= 13 or 17 <= hour <= 19:  # Peak hours
            target_throughput = 250
        elif 9 <= hour <= 11 or 14 <= hour <= 17:  # Good hours
            target_throughput = 200
        else:  # Slower hours
            target_throughput = 100
        
        # Generate actual throughput for hours up to and including current hour (showing underperformance)
        if hour <= demo_current_hour:
            # Underperforming actual throughput (85-90% of target on average)
            if 11 <= hour <= 13 or 17 <= hour <= 19:
                # Peak hours underperforming due to staffing issues
                base_throughput = np.random.normal(210, 20)  # ~84% of target
            elif 9 <= hour <= 11 or 14 <= hour <= 17:
                # Good hours also underperforming
                base_throughput = np.random.normal(175, 15)  # ~87.5% of target
            else:
                # Slower hours performing slightly better relative to target
                base_throughput = np.random.normal(90, 10)   # ~90% of target
            
            actual_throughput_value = max(base_throughput, 10)  # Ensure minimum positive value
            hourly_throughput.append(actual_throughput_value)
            
            # Include current hour in forecast for seamless transition
            if hour == demo_current_hour:
                hourly_forecast.append(actual_throughput_value)  # Start forecast from current actual value
            else:
                hourly_forecast.append(None)
        else:
            # Generate forecast for future hours - slightly optimistic but still below target
            if 11 <= hour <= 13 or 17 <= hour <= 19:
                # Forecast improvement but still below target without intervention
                forecast_throughput = np.random.normal(220, 20)  # ~88% of target
            elif 9 <= hour <= 11 or 14 <= hour <= 17:
                forecast_throughput = np.random.normal(185, 15)  # ~92.5% of target
            else:
                forecast_throughput = np.random.normal(95, 10)   # ~95% of target
            
            hourly_throughput.append(None)
            hourly_forecast.append(max(forecast_throughput, 10))  # Ensure minimum positive value
            
        hourly_targets.append(target_throughput)
    
    # Create DataFrame
    throughput_data = pd.DataFrame({
        "Hour": [f"{h}:00" for h in hours],
        "Actual Throughput": hourly_throughput,
        "Target Throughput": hourly_targets,
        "Forecasted Throughput": hourly_forecast
    })
    
    # Create professional, modern line chart matching VP's style
    fig_throughput = go.Figure()
    
    # Add actual throughput line first (primary line) - matching VP's style
    actual_color = "#3b82f6"
    fig_throughput.add_trace(
        go.Scatter(
            x=throughput_data["Hour"],
            y=throughput_data["Actual Throughput"],
            mode="lines+markers",
            name="Actual Throughput",
            line=dict(color=actual_color, width=4),
            marker=dict(size=8, color=actual_color, line=dict(width=2, color="white")),
            connectgaps=False,
            hovertemplate="<b>Actual Throughput</b><br>Hour: %{x}<br>Packages: %{y:,.0f}<extra></extra>"
        )
    )
    
    # Add target line (baseline reference) - matching VP's style
    fig_throughput.add_trace(
        go.Scatter(
            x=throughput_data["Hour"],
            y=throughput_data["Target Throughput"],
            mode="lines",
            name="Target",
            line=dict(color="#64748b", width=2, dash="dash"),
            opacity=0.7,
            hovertemplate="<b>Target</b><br>Hour: %{x}<br>Packages: %{y:,.0f}<extra></extra>"
        )
    )
    
    # Add forecast line (future projection) - matching VP's style
    forecast_mask = [x is not None for x in throughput_data["Forecasted Throughput"]]
    if any(forecast_mask):
        fig_throughput.add_trace(
            go.Scatter(
                x=throughput_data["Hour"],
                y=throughput_data["Forecasted Throughput"],
                mode="lines",
                name="AI Forecast",
                line=dict(color="#10b981", width=3, dash="dot"),
                opacity=0.8,
                connectgaps=False,
                hovertemplate="<b>AI Forecast</b><br>Hour: %{x}<br>Projected: %{y:,.0f}<extra></extra>"
            )
        )

    # Add current time marker - matching VP's style
    current_time_str = f"{current_hour}:00"
    if current_time_str in throughput_data["Hour"].values:
        fig_throughput.add_vline(
            x=current_time_str,
            line=dict(color="#ef4444", width=2, dash="solid"),
            opacity=0.6
        )
        
        # Add "Now" annotation - matching VP's style
        current_throughput = throughput_data[throughput_data["Hour"] == current_time_str]["Actual Throughput"].iloc[0]
        max_target = max(throughput_data["Target Throughput"])
        
        fig_throughput.add_annotation(
            x=current_time_str,
            y=max_target * 1.1,
            text="Now",
            showarrow=True,
            arrowhead=2,
            arrowcolor="#ef4444",
            bgcolor="#fef2f2",
            bordercolor="#ef4444",
            borderwidth=1,
            font=dict(size=12, color="#ef4444", family="Arial Black")
        )

    # Calculate performance insights
    actual_values = [x for x in throughput_data["Actual Throughput"] if x is not None]
    target_values = throughput_data["Target Throughput"][:len(actual_values)]
    
    if len(actual_values) > 0 and len(target_values) > 0:
        total_actual = sum(actual_values)
        total_target = sum(target_values)
        performance_ratio = total_actual / total_target if total_target > 0 else 1
        variance_percentage = (performance_ratio - 1) * 100
        
        # Performance insight annotation emphasizing underperformance
        insight_color = "#dc2626"  # Red for underperformance
        insight_icon = "⚠️"
        trend = "behind target"
        
        # Calculate what priority shipment could do for performance
        priority_impact = (total_actual + 250) / total_target if total_target > 0 else 1
        priority_improvement = (priority_impact - performance_ratio) * 100
        
        insight_text = f"{insight_icon} Performance: {(performance_ratio * 100):.1f}% of target<br>Status: {trend.title()}<br>Variance: {variance_percentage:+.1f}%<br>📦 Priority Impact: +{priority_improvement:.1f}% recovery"

        fig_throughput.add_annotation(
            x=throughput_data["Hour"].iloc[len(throughput_data["Hour"])//4],  # Position at 25% of timeline
            y=max(throughput_data["Target Throughput"]) * 0.9,
            text=insight_text,
            showarrow=False,
            bgcolor="white",
            bordercolor=insight_color,
            borderwidth=2,
            font=dict(size=11, color=insight_color, family="Arial"),
            align="left"
        )

    # Enhanced professional styling - matching VP's chart
    fig_throughput.update_layout(
        height=400,
        title=dict(
            text=f"<b>Hourly Throughput Performance</b>",
            x=0.02,
            font=dict(size=18, color="#1f2937", family="Arial Black")
        ),
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255,255,255,0.8)",
            bordercolor="#e2e8f0",
            borderwidth=1,
            font=dict(size=12)
        ),
        margin=dict(l=40, r=40, t=60, b=40),
        xaxis=dict(
            title="Hour of Day",
            showgrid=True,
            gridcolor="#f1f5f9",
            gridwidth=1,
            showline=True,
            linecolor="#e2e8f0",
            linewidth=1,
            tickfont=dict(size=11, color="#64748b")
        ),
        yaxis=dict(
            title="Packages Processed",
            showgrid=True,
            gridcolor="#f1f5f9", 
            gridwidth=1,
            showline=True,
            linecolor="#e2e8f0",
            linewidth=1,
            tickfont=dict(size=11, color="#64748b"),
            tickformat=",.0f",
            rangemode="tozero"
        ),
        plot_bgcolor="rgba(248, 250, 252, 0.8)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#1f2937", family="Arial"),
        hovermode="x unified"
    )

    # Add subtle drop shadow effect - matching VP's chart
    fig_throughput.update_traces(
        line=dict(width=4),
        selector=dict(name="Actual Throughput")
    )
    
    st.plotly_chart(fig_throughput, use_container_width=True, key="manager_throughput_performance")
    
    # Hub Manager Insights Panel - emphasizing underperformance and recovery opportunity
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if len(actual_values) > 0:
            # Show declining trend to emphasize problems
            recent_trend = -8.5  # Consistent declining trend
            trend_icon = "📉"
            trend_color = "#dc2626"
        else:
            recent_trend = 0
            trend_icon = "📊"
            trend_color = "#64748b"
        
        # Dynamic badge color based on trend
        trend_badge_bg = "#fee2e2"
        trend_badge_color = "#dc2626"
        trend_direction = "↓"
            
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">{trend_icon} {recent_trend:+.1f}%</div>
                    <div class="metric-badge" style="background: {trend_badge_bg}; color: {trend_badge_color};">{trend_direction} vs previous hours</div>
                </div>
                <div class="metric-label">Recent Trend</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
    
    with col2:
        if len(actual_values) > 0:
            variance_from_target = variance_percentage
            variance_icon = "⚠️"
            variance_color = "#dc2626"
            
            # Dynamic badge color based on variance
            variance_badge_bg = "#fee2e2"
            variance_badge_color = "#dc2626"
            variance_direction = "↓"
        else:
            variance_from_target = 0
            variance_icon = "🎯"
            variance_color = "#64748b"
            variance_badge_bg = "#f1f5f9"
            variance_badge_color = "#64748b"
            variance_direction = "→"
        
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">{variance_icon} {variance_from_target:+.1f}%</div>
                    <div class="metric-badge" style="background: {variance_badge_bg}; color: {variance_badge_color};">{variance_direction} vs target pace</div>
                </div>
                <div class="metric-label">Target Variance</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
    
    with col3:
        # Emphasize priority shipment recovery opportunity
        remaining_hours = len([h for h in hours if h > demo_current_hour])
        
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-value-container">
                    <div class="metric-value">📦 67%</div>
                    <div class="metric-badge" style="background: #fef3c7; color: #f59e0b;">Priority = Target Recovery</div>
                </div>
                <div class="metric-label">Priority Shipment Impact ({remaining_hours} hours left)</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
