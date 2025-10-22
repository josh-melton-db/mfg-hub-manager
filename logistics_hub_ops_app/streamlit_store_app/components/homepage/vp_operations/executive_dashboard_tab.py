"""Executive Dashboard tab for VP of Retail Operations."""

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit_shadcn_ui as ui
from streamlit_echarts import st_echarts
from streamlit_card import card
from datetime import datetime, timedelta
import time


def show_executive_dashboard_tab():
    """Display the executive dashboard with KPIs, alerts, and regional performance."""
    # Time frame selector
    col1, col2 = st.columns([4, 1])  # Adjust column widths for alignment
    with col1:
        st.markdown("### Executive KPI Dashboard")
    with col2:
        time_frame = st.segmented_control(
            label="",
            options=["Weekly", "Monthly", "Yearly"],
            key="exec_time_frame",
            default="Weekly"  # Set default to 'Weekly'
        )

    # Define new KPIs based on selected time frame
    if time_frame == "Weekly":
        total_package_volume = 2.1  # Million packages
        package_volume_change = 4.2
        on_time_delivery = 97.8  # %
        on_time_delivery_change = -0.8  # Showing we're behind target
        cost_per_package = 3.45  # $
        cost_per_package_change = -2.1  # Negative is good (cost reduction)
        network_utilization = 87.5  # %
        network_utilization_change = 3.2
        customer_satisfaction = 4.6  # out of 5
        customer_satisfaction_change = 0.1
    elif time_frame == "Monthly":
        total_package_volume = 9.0  # Million
        package_volume_change = 6.5
        on_time_delivery = 97.5  # %
        on_time_delivery_change = -0.5
        cost_per_package = 3.52  # $
        cost_per_package_change = -1.8
        network_utilization = 86.0  # %
        network_utilization_change = 2.8
        customer_satisfaction = 4.7  # out of 5
        customer_satisfaction_change = 0.2
    else:  # Yearly
        total_package_volume = 108.0  # Million
        package_volume_change = 12.5
        on_time_delivery = 97.2  # %
        on_time_delivery_change = -0.3
        cost_per_package = 3.48  # $
        cost_per_package_change = -2.5
        network_utilization = 85.5  # %
        network_utilization_change = 2.5
        customer_satisfaction = 4.8  # out of 5
        customer_satisfaction_change = 0.3

    # Secondary KPI variables based on time frame
    if time_frame == "Weekly":
        sales_per_employee = 125  # K
        employee_productivity = 4.2
        inventory_turns = 8.5
        inventory_improvement = 0.8
        customer_traffic = 2.1  # M
        traffic_growth = 3.5
        omnichannel_mix = 42.0
        digital_growth = 12.3
    elif time_frame == "Monthly":
        sales_per_employee = 130  # K
        employee_productivity = 5.1
        inventory_turns = 8.8
        inventory_improvement = 1.2
        customer_traffic = 8.4  # M
        traffic_growth = 4.2
        omnichannel_mix = 45.0
        digital_growth = 15.8
    else:  # Yearly
        sales_per_employee = 135  # K
        employee_productivity = 6.7
        inventory_turns = 9.2
        inventory_improvement = 1.8
        customer_traffic = 98.2  # M
        traffic_growth = 8.9
        omnichannel_mix = 48.0
        digital_growth = 18.5

    # Display new KPIs using custom HTML styling for consistency
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">{total_package_volume:.1f}M</div>
                    <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">↑ {package_volume_change:.1f}%</div>
                </div>
                <div class="metric-label">Package Volume</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    with col2:
        with st.container():
            otd_color = "#dcfce7" if on_time_delivery_change >= 0 else "#fee2e2"
            otd_text_color = "#16a34a" if on_time_delivery_change >= 0 else "#dc2626"
            otd_arrow = "↑" if on_time_delivery_change >= 0 else "↓"
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">{on_time_delivery:.1f}%</div>
                    <div class="metric-badge" style="background: {otd_color}; color: {otd_text_color};">{otd_arrow} {abs(on_time_delivery_change):.1f}%</div>
                </div>
                <div class="metric-label">On-Time Delivery</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    with col3:
        with st.container():
            cost_color = "#dcfce7" if cost_per_package_change < 0 else "#fee2e2"
            cost_text_color = "#16a34a" if cost_per_package_change < 0 else "#dc2626"
            cost_arrow = "↓" if cost_per_package_change < 0 else "↑"
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">${cost_per_package:.2f}</div>
                    <div class="metric-badge" style="background: {cost_color}; color: {cost_text_color};">{cost_arrow} {abs(cost_per_package_change):.1f}%</div>
                </div>
                <div class="metric-label">Cost Per Package</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    with col4:
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">{network_utilization:.1f}%</div>
                    <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">↑ {network_utilization_change:.1f}%</div>
                </div>
                <div class="metric-label">Network Utilization</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    with col5:
        with st.container():
            csat_arrow = "↑" if customer_satisfaction_change >= 0 else "↓"
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">{customer_satisfaction:.1f}</div>
                    <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">{csat_arrow} {abs(customer_satisfaction_change):.1f}</div>
                </div>
                <div class="metric-label">Customer Satisfaction</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

    # Display revenue target and gauge in the same row



    st.markdown("---")

    # Show metrics and animation directly
    # render_combined_metrics_animation(time_frame)
    performance_data = get_performance_data(time_frame)
    target_achievement_progress_metrics(performance_data)
    render_progress_bar(performance_data)
    st.markdown("---")
    

    # Enhanced Revenue Trajectory Section with dynamic context
    # Ensure 'today' is defined before use
    today = pd.to_datetime("today").normalize()
    
    col1, col2 = st.columns([3, 1])
    with col1:
        # Show current period context
        if time_frame == "Weekly":
            context_text = f"Week of {(today - pd.Timedelta(days=today.weekday())).strftime('%b %d')} • Day {performance_data['days_passed']} of {performance_data['total_days']}"
        elif time_frame == "Monthly":
            context_text = f"{today.strftime('%B %Y')} • Day {performance_data['days_passed']} of {performance_data['total_days']}"
        else:
            context_text = f"Fiscal Year {today.year} • Day {performance_data['days_passed']} of {performance_data['total_days']}"
            
        st.markdown(f"### 📈 Revenue Trajectory Analysis")
        st.markdown(f"<div style='color: #64748b; font-size: 14px; margin-top: -10px;'>{context_text}</div>", unsafe_allow_html=True)
    with col2:
        trend_status = "📈 Trending Above Target" if performance_data['revenue_achieved'] > performance_data['revenue_cumulative_target'] else "📉 Below Target Pace"
        trend_color = "#059669" if performance_data['revenue_achieved'] > performance_data['revenue_cumulative_target'] else "#dc2626"
        st.markdown(f"<div style='text-align: right; color: {trend_color}; font-weight: 700; font-size: 14px;'>{trend_status}</div>", unsafe_allow_html=True)

    # Set a fixed seed for reproducibility
    np.random.seed(42)

    # Generate revenue trajectory data ALIGNED WITH TARGET ACHIEVEMENT PROGRESS
    performance_data = get_performance_data(time_frame)
    
    if time_frame == "Weekly":
        # Show 4 weeks total: 2 weeks prior + current week + 1 week future
        dates = pd.date_range(start=today - pd.Timedelta(days=20), periods=28, freq="D")  # 4 weeks = 28 days
        
        # Find where we are in the timeline (day 21 of 28, representing "today")
        today_index = 20  # Day 21 (0-indexed = 20)
        current_week_start = today_index - (performance_data['days_passed'] - 1)  # Start of current week
        
        # Daily target and achieved amounts (ensure proper units - millions)
        daily_target = performance_data['revenue_target'] / 7  # $3.5M / 7 = $0.5M per day
        daily_achieved = performance_data['revenue_achieved'] / performance_data['days_passed']  # $1.8M / 2 days = $0.9M per day
        
        # Create weekly patterns for entire 4-week period
        weekly_pattern = np.tile([0.8, 1.0, 1.1, 1.2, 1.3, 1.0, 0.6], 4)  # 4 weeks of pattern
        target_sales = weekly_pattern * daily_target
        
        # Actual sales - show FULL HISTORICAL DATA for past weeks + current progress
        current_sales = np.full(28, np.nan)
        
        # Past 2 weeks (days 0-13) - show completed historical data
        for i in range(14):
            # Use slightly varied historical performance around the current daily achieved rate
            historical_multiplier = np.random.uniform(0.85, 1.15)  # ±15% variance
            current_sales[i] = daily_achieved * historical_multiplier * weekly_pattern[i]
        
        # Past week (days 14-20) - show completed week leading to today
        for i in range(14, today_index):
            current_sales[i] = daily_achieved * np.random.uniform(0.9, 1.1) * weekly_pattern[i]
            
        # Current week progress (days we've completed)
        for i in range(performance_data['days_passed']):
            current_sales[current_week_start + i] = daily_achieved * weekly_pattern[current_week_start + i]
        
        # Forecast for future days (rest of current week + future weeks)
        forecasted_sales = np.full(28, np.nan)
        forecast_start = current_week_start + performance_data['days_passed']
        
        # Start forecast from today (ensure continuity)
        if performance_data['days_passed'] > 0:
            # Get today's actual value for continuity
            today_actual_index = current_week_start + performance_data['days_passed'] - 1
            today_actual_value = current_sales[today_actual_index] if today_actual_index < 28 else daily_achieved
            
            # Forecast starts from today and continues forward
            for i in range(today_actual_index, 28):
                if i == today_actual_index:
                    # Start forecast from today's actual value
                    forecasted_sales[i] = today_actual_value
                elif i < current_week_start + 7:
                    # Rest of current week with slight improvement
                    forecasted_sales[i] = daily_achieved * 1.05 * weekly_pattern[i]
                else:
                    # Future weeks with gradual improvement
                    forecasted_sales[i] = daily_achieved * 1.08 * weekly_pattern[i]
        
        period_label = "Daily Revenue (4-Week View)"
        
    elif time_frame == "Monthly":
        # Show 6 months total: 3 months prior + current month + 2 months future
        dates = pd.date_range(start=today - pd.DateOffset(months=3), periods=6, freq="M") 
        
        # Find current month position (month 4 of 6, 0-indexed = 3)
        current_month_index = 3
        
        # Monthly target and achieved amounts (ensure proper units - millions)
        monthly_target = performance_data['revenue_target']  # $15.0M per month
        # Scale current partial month to full month equivalent
        days_in_month = 30
        monthly_achieved = performance_data['revenue_achieved'] * (days_in_month / performance_data['days_passed'])  # Scale up from partial month
        
        # Create seasonal pattern for 6 months
        month_nums = np.arange(6)
        seasonal_pattern = 1 + 0.2 * np.sin((month_nums * 2 * np.pi / 12))  # Gentle seasonal variation
        target_sales = seasonal_pattern * monthly_target
        
        # Actual sales - show FULL HISTORICAL DATA for past months + current progress
        current_sales = np.full(6, np.nan)
        
        # Past 3 months (months 0-2) - show completed historical data
        for i in range(3):
            # Use varied historical performance around current monthly rate
            historical_multiplier = np.random.uniform(0.8, 1.2)  # ±20% variance
            current_sales[i] = monthly_achieved * historical_multiplier * seasonal_pattern[i]
        
        # Current month (partial) - scale to show actual achievement so far
        current_sales[current_month_index] = performance_data['revenue_achieved']  # Show actual $7.8M achieved
        
        # Forecast for future months - start from current month and continue
        forecasted_sales = np.full(6, np.nan)
        
        # Start forecast from current month (today) and continue forward
        for i in range(current_month_index, 6):
            if i == current_month_index:
                # Current month - project to full month based on current pace
                forecasted_sales[i] = monthly_achieved * seasonal_pattern[i]
            else:
                # Future months with improvement
                forecasted_sales[i] = monthly_achieved * 1.03 * seasonal_pattern[i]  # 3% improvement
            
        period_label = "Monthly Revenue (6-Month View)"
        
    else:  # Yearly
        # Show 2 years total: previous year + current year
        dates = pd.date_range(start=today - pd.DateOffset(years=1), periods=24, freq="M")
        
        # Find current position
        months_into_year = int(performance_data['days_passed'] / 30.44)  # Convert days to months
        current_year_start = 12  # Start of current year
        current_month_index = current_year_start + months_into_year - 1
        
        # Annual amounts (ensure proper units - millions)
        annual_target = performance_data['revenue_target']  # $150.0M per year  
        monthly_target = annual_target / 12  # $12.5M per month
        months_passed = max(1, months_into_year)
        monthly_achieved = performance_data['revenue_achieved'] / months_passed  # Actual monthly rate
        
        # Create seasonal pattern for 2 years
        month_nums = np.arange(24) 
        seasonal_pattern = 1 + 0.3 * np.sin((month_nums * 2 * np.pi / 12) - np.pi/2)  # Holiday seasonality
        target_sales = seasonal_pattern * monthly_target
        
        # Actual sales - show FULL HISTORICAL DATA for previous year + current year progress
        current_sales = np.full(24, np.nan)
        
        # Previous year (months 0-11) - show completed historical data
        for i in range(12):
            # Use varied historical performance
            historical_multiplier = np.random.uniform(0.85, 1.15)  # ±15% variance
            current_sales[i] = monthly_achieved * historical_multiplier * seasonal_pattern[i]
        
        # Current year completed months
        for i in range(months_passed):
            current_sales[current_year_start + i] = monthly_achieved * seasonal_pattern[current_year_start + i]
        
        # Forecast for remaining months - start from current month and continue
        forecasted_sales = np.full(24, np.nan) 
        
        # Start forecast from current month (today) and continue forward
        for i in range(current_month_index, 24):
            if i == current_month_index:
                # Current month - use actual achieved rate
                forecasted_sales[i] = monthly_achieved * seasonal_pattern[i]
            else:
                # Future months with improvement
                forecasted_sales[i] = monthly_achieved * 1.05 * seasonal_pattern[i]  # 5% improvement
            
        period_label = "Monthly Revenue (2-Year View)"

    sales_data = pd.DataFrame({
        "Date": dates,
        "Actual Sales": current_sales,
        "Target Sales": target_sales,
        "Forecasted Sales": forecasted_sales
    })

    # Create professional, modern line chart
    fig_sales = go.Figure()
    
    # Add target line (baseline reference)
    fig_sales.add_trace(
        go.Scatter(
            x=sales_data["Date"],
            y=sales_data["Target Sales"],
            mode="lines",
            name="Target",
            line=dict(color="#64748b", width=2, dash="dash"),
            opacity=0.7,
            hovertemplate="<b>Target</b><br>Date: %{x}<br>Amount: $%{y:,.0f}<extra></extra>"
        )
    )
    
    # Add actual sales (primary line)
    actual_color = "#3b82f6"
    fig_sales.add_trace(
        go.Scatter(
            x=sales_data["Date"],
            y=sales_data["Actual Sales"],
            mode="lines+markers",
            name="Actual Sales",
            line=dict(color=actual_color, width=4),
            marker=dict(size=6, color=actual_color, line=dict(width=2, color="white")),
            fill='tonexty',
            fillcolor=f"rgba(59, 130, 246, 0.1)",
            hovertemplate="<b>Actual Sales</b><br>Date: %{x}<br>Amount: $%{y:,.0f}<extra></extra>"
        )
    )
    
    # Add forecast line (future projection)
    # Use forecasted sales data directly (which already includes continuity from today)
    forecast_mask = ~pd.isna(sales_data["Forecasted Sales"])
    if forecast_mask.any():
        fig_sales.add_trace(
            go.Scatter(
                x=sales_data[forecast_mask]["Date"],
                y=sales_data[forecast_mask]["Forecasted Sales"],
                mode="lines",
                name="AI Forecast",
                line=dict(color="#10b981", width=3, dash="dot"),
                opacity=0.8,
                hovertemplate="<b>AI Forecast</b><br>Date: %{x}<br>Projected: $%{y:,.0f}<extra></extra>"
            )
        )

    # Add today's marker - position varies by time frame
    if time_frame == "Weekly":
        today_marker_date = dates[today_index]  # Day 21 of 28-day period
    elif time_frame == "Monthly": 
        today_marker_date = dates[current_month_index]  # Month 4 of 6-month period
    else:  # Yearly
        today_marker_date = dates[current_year_start + months_passed - 1] if months_passed > 0 else dates[current_year_start]
        
    fig_sales.add_vline(
        x=today_marker_date,
        line=dict(color="#ef4444", width=2, dash="solid"),
        opacity=0.6
    )
    
    # Add "Today" annotation
    fig_sales.add_annotation(
        x=today_marker_date,
        y=max(sales_data["Target Sales"]) * 1.1,
        text="Today",
        showarrow=True,
        arrowhead=2,
        arrowcolor="#ef4444",
        bgcolor="#fef2f2",
        bordercolor="#ef4444",
        borderwidth=1,
        font=dict(size=12, color="#ef4444", family="Arial Black")
    )

    # Calculate key insights for annotations - ALIGNED WITH TARGET ACHIEVEMENT PROGRESS  
    actual_values = sales_data["Actual Sales"].dropna()
    target_values = sales_data["Target Sales"][:len(actual_values)]
    
    # Use the performance data that matches target achievement progress
    avg_performance = performance_data['percent_of_target_achieved']
    trend = "ahead of target" if performance_data['performance_ratio'] > 1.0 else "behind target" if performance_data['performance_ratio'] < 0.95 else "on track"
    
    # Performance insight annotation using consistent data
    if performance_data['performance_ratio'] >= 1.05:
        insight_color = "#059669"
        insight_icon = "📈"
    elif performance_data['performance_ratio'] >= 0.95:
        insight_color = "#3b82f6" 
        insight_icon = "🎯"
    else:
        insight_color = "#dc2626"
        insight_icon = "⚠️"
        
    insight_text = f"{insight_icon} Performance: {avg_performance:.1f}% of target<br>Status: {trend.title()}<br>Variance: {performance_data['variance_percentage']:+.1f}%"

    fig_sales.add_annotation(
        x=dates[len(dates)//4],  # Position at 25% of timeline
        y=max(sales_data["Target Sales"]) * 0.9,
        text=insight_text,
        showarrow=False,
        bgcolor="white",
        bordercolor=insight_color,
        borderwidth=2,
        font=dict(size=11, color=insight_color, family="Arial"),
        align="left"
    )

    # Enhanced professional styling
    fig_sales.update_layout(
        height=400,
        title=dict(
            text=f"<b>{period_label}</b>",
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
            title="",
            showgrid=True,
            gridcolor="#f1f5f9",
            gridwidth=1,
            showline=True,
            linecolor="#e2e8f0",
            linewidth=1,
            tickfont=dict(size=11, color="#64748b"),
            tickformat="%b %d" if time_frame != "Yearly" else "%b %Y"
        ),
        yaxis=dict(
            title="Revenue ($)",
            showgrid=True,
            gridcolor="#f1f5f9", 
            gridwidth=1,
            showline=True,
            linecolor="#e2e8f0",
            linewidth=1,
            tickfont=dict(size=11, color="#64748b"),
            tickformat="$,.0f",
            rangemode="tozero"
        ),
        plot_bgcolor="rgba(248, 250, 252, 0.8)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#1f2937", family="Arial"),
        hovermode="x unified"
    )

    # Add subtle drop shadow effect
    fig_sales.update_traces(
        line=dict(width=4),
        selector=dict(name="Actual Sales")
    )

    st.plotly_chart(fig_sales, use_container_width=True, key="enhanced_sales_trajectory")
    
    # Executive Insights Panel
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Use performance data for consistent calculations
        if len(actual_values) > 0:
            # Calculate trend from the performance trajectory  
            recent_trend = performance_data['variance_percentage'] if performance_data['variance_percentage'] != 0 else 0
            trend_icon = "📈" if recent_trend > 0 else "📉" if recent_trend < 0 else "📊"
            trend_color = "#059669" if recent_trend > 0 else "#dc2626" if recent_trend < 0 else "#64748b"
        else:
            recent_trend = 0
            trend_icon = "📊"
            trend_color = "#64748b"
        
        # Dynamic badge color based on trend
        trend_badge_bg = "#dcfce7" if recent_trend > 0 else "#fee2e2" if recent_trend < 0 else "#f1f5f9"
        trend_badge_color = "#16a34a" if recent_trend > 0 else "#dc2626" if recent_trend < 0 else "#64748b"
        trend_direction = "↑" if recent_trend > 0 else "↓" if recent_trend < 0 else "→"
            
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">{trend_icon} {recent_trend:+.1f}%</div>
                    <div class="metric-badge" style="background: {trend_badge_bg}; color: {trend_badge_color};">{trend_direction} vs previous period</div>
                </div>
                <div class="metric-label">Recent Trend</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
    
    with col2:
        # Use consistent performance data for variance calculation
        variance_from_target = performance_data['variance_percentage'] 
        variance_icon = "🎯" if abs(variance_from_target) < 5 else "⚠️" if variance_from_target < 0 else "🚀"
        variance_color = "#059669" if variance_from_target > 0 else "#dc2626" if variance_from_target < -5 else "#f59e0b"
        
        # Dynamic badge color based on variance
        variance_badge_bg = "#dcfce7" if variance_from_target > 0 else "#fee2e2" if variance_from_target < -5 else "#fef3c7"
        variance_badge_color = "#16a34a" if variance_from_target > 0 else "#dc2626" if variance_from_target < -5 else "#f59e0b"
        variance_direction = "↑" if variance_from_target > 0 else "↓" if variance_from_target < 0 else "→"
        
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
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
        if time_frame == "Weekly":
            forecast_period = "next 7 days"
        elif time_frame == "Monthly":
            forecast_period = "next 30 days"
        else:
            forecast_period = "next quarter"
            
        forecast_confidence = 85 + np.random.randint(-10, 10)  # Simulated confidence
        confidence_color = "#059669" if forecast_confidence > 80 else "#f59e0b" if forecast_confidence > 60 else "#dc2626"
        
        # Dynamic badge color based on confidence
        confidence_badge_bg = "#dcfce7" if forecast_confidence > 80 else "#fef3c7" if forecast_confidence > 60 else "#fee2e2"
        confidence_badge_color = "#16a34a" if forecast_confidence > 80 else "#f59e0b" if forecast_confidence > 60 else "#dc2626"
        confidence_status = "High confidence" if forecast_confidence > 80 else "Moderate confidence" if forecast_confidence > 60 else "Lower confidence"
        
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">🤖 {forecast_confidence}%</div>
                    <div class="metric-badge" style="background: {confidence_badge_bg}; color: {confidence_badge_color};">{confidence_status}</div>
                </div>
                <div class="metric-label">AI Forecast ({forecast_period})</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
    st.markdown("---")
    render_performance_summary_metrics(performance_data)
    st.markdown("---")
    render_performance_summary_cards(performance_data)

    st.markdown("---")
    # Network Hub Performance Overview - Executive Summary
    st.markdown("### Network Hub Performance Summary")

    # Hub performance data - ALIGNED WITH LOGISTICS NETWORK
    regions_data = pd.DataFrame(
        {
            "Hub": [
                "West Coast (LA)",
                "Pacific Northwest (Seattle)", 
                "Southwest (Phoenix)",
                "Midwest (Chicago)",
                "Northeast (Newark)",
            ],
            "Package_Volume_M": [2.4, 1.8, 2.2, 3.7, 2.7],  # Annual package volumes in millions
            "On_Time_Rate": [89.2, 97.2, 98.1, 96.4, 98.1],  # West Coast underperforming on on-time delivery
            "Capacity_Util": [86, 78, 82, 94, 88],  # Capacity utilization percentage
            "Avg_Performance": [91.8, 107.2, 108.1, 99.4, 106.1],  # West Coast now underperforming consistently
        }
    )

    col1, col2 = st.columns([3, 2])

    with col1:
        # Executive-friendly hub performance chart
        fig_regional = go.Figure()
        
        # Add performance bars with conditional coloring
        colors = ["#059669" if perf >= 100 else "#f59e0b" if perf >= 95 else "#dc2626" 
                 for perf in regions_data["Avg_Performance"]]
        
        fig_regional.add_trace(go.Bar(
            x=regions_data["Hub"],
            y=regions_data["Package_Volume_M"],
            marker_color=colors,
            text=[f"{vol:.1f}M<br>{otd:.1f}%" for vol, otd in 
                  zip(regions_data["Package_Volume_M"], regions_data["On_Time_Rate"])],
            textposition="auto",
            textfont=dict(color="white", size=11, family="Arial Black"),
            hovertemplate="<b>%{x}</b><br>Volume: %{y:.1f}M packages<br>On-Time: %{customdata:.1f}%<extra></extra>",
            customdata=regions_data["On_Time_Rate"]
        ))
        
        fig_regional.update_layout(
            title=dict(
                text="<b>Hub Package Volume & On-Time Performance</b>",
                font=dict(size=16, color="#1f2937", family="Arial Black"),
                x=0.02
            ),
            height=350,
            margin=dict(l=20, r=20, t=40, b=20),
            plot_bgcolor="rgba(248, 250, 252, 0.8)",
            paper_bgcolor="rgba(0,0,0,0)",
            xaxis=dict(
                title="",
                showgrid=False,
                tickfont=dict(size=11, color="#64748b")
            ),
            yaxis=dict(
                title="Package Volume (Millions)",
                showgrid=True,
                gridcolor="#f1f5f9",
                tickfont=dict(size=11, color="#64748b")
            )
        )

        st.plotly_chart(fig_regional, use_container_width=True, key="executive_hub_summary")

    with col2:
        st.markdown("**Executive Insights**")
        
        # Calculate key insights
        top_hub = regions_data.loc[regions_data["On_Time_Rate"].idxmax()]
        underperformer = regions_data.loc[regions_data["On_Time_Rate"].idxmin()]
        highest_volume = regions_data.loc[regions_data["Package_Volume_M"].idxmax()]
        total_volume = regions_data["Package_Volume_M"].sum()
        
        # Top performer insight
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">🏆 {top_hub["Hub"]}</div>
                    <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">↑ {top_hub["On_Time_Rate"]:.1f}% on-time</div>
                </div>
                <div class="metric-label">Top Performer • {top_hub["Package_Volume_M"]:.1f}M packages</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
            
        # Attention needed insight
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">⚠️ {underperformer["Hub"]}</div>
                    <div class="metric-badge" style="background: #fee2e2; color: #dc2626;">↓ {underperformer["On_Time_Rate"]:.1f}% on-time</div>
                </div>
                <div class="metric-label">Needs Attention • {underperformer["Package_Volume_M"]:.1f}M packages</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

        # Highest volume hub insight
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">🚀 {highest_volume["Hub"]}</div>
                    <div class="metric-badge" style="background: #dbeafe; color: #3b82f6;">↗️ {highest_volume["Package_Volume_M"]:.1f}M volume</div>
                </div>
                <div class="metric-label">Volume Leader • {highest_volume["Capacity_Util"]}% capacity</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

        # Network summary
        avg_on_time = regions_data["On_Time_Rate"].mean()
        performance_color = "#059669" if avg_on_time >= 98 else "#f59e0b" if avg_on_time >= 95 else "#dc2626"
        performance_bg = "#dcfce7" if avg_on_time >= 98 else "#fef3c7" if avg_on_time >= 95 else "#fee2e2"
        
        with st.container():
            st.markdown(
                f"""
            <div class="metric-container">
                <div class="metric-header">
                    <!-- Icon removed -->
                </div>
                <div class="metric-value-container">
                    <div class="metric-value">📊 {total_volume:.1f}M Total</div>
                    <div class="metric-badge" style="background: {performance_bg}; color: {performance_color};">Network Avg: {avg_on_time:.1f}%</div>
                </div>
                <div class="metric-label">Network Performance (5 major hubs)</div>
            </div>
            """,
                unsafe_allow_html=True,
            )
    st.markdown("---")
    # Executive Action Items
    st.markdown("### Priority Actions & Opportunities")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**🚨 Immediate Actions Required**")

        # Critical actions using metric-container style - ALIGNED WITH DATA
        critical_actions = [
            {
                "title": "West Coast Hub Review", 
                "urgency": "HIGH",
                "impact": "$750K at risk",
                "description": "On-time rate 8.8% below target - requires immediate intervention"
            },
            {
                "title": "Route Optimization",
                "urgency": "MEDIUM", 
                "impact": "$400K potential savings",
                "description": "AI models identify 12% delivery efficiency improvement opportunity"
            }
        ]
        
        for action in critical_actions:
            urgency_color = "#dc2626" if action["urgency"] == "HIGH" else "#f59e0b"
            urgency_bg = "#fee2e2" if action["urgency"] == "HIGH" else "#fef3c7"
            
            with st.container():
                st.markdown(
                    f"""
                <div class="metric-container" style="border-left: 4px solid {urgency_color};">
                    <div class="metric-header">
                        <!-- Icon removed -->
                    </div>
                    <div class="metric-value-container">
                        <div class="metric-value">{action["title"]}</div>
                        <div class="metric-badge" style="background: {urgency_bg}; color: {urgency_color};">{action["urgency"]} PRIORITY</div>
                    </div>
                    <div class="metric-label">{action["impact"]} • {action["description"]}</div>
                </div>
                """,
                    unsafe_allow_html=True,
                )

    with col2:
        st.markdown("**💰 Growth Opportunities**")

        # Growth opportunities using metric-container style - ALIGNED WITH UNDERPERFORMING HUB
        opportunities = [
            {
                "title": "West Coast Hub Recovery",
                "potential": "$1.2M annual upside",
                "probability": "HIGH",
                "description": "SLA improvement plan for underperforming hub"
            },
            {
                "title": "AI-Powered Routing",
                "potential": "5% cost reduction", 
                "probability": "MEDIUM",
                "description": "Dynamic route optimization enhancement initiative"
            }
        ]
        
        for opp in opportunities:
            prob_color = "#059669" if opp["probability"] == "HIGH" else "#3b82f6"
            prob_bg = "#dcfce7" if opp["probability"] == "HIGH" else "#dbeafe"
            
            with st.container():
                st.markdown(
                    f"""
                <div class="metric-container" style="border-left: 4px solid {prob_color};">
                    <div class="metric-header">
                        <!-- Icon removed -->
                    </div>
                    <div class="metric-value-container">
                        <div class="metric-value">{opp["title"]}</div>
                        <div class="metric-badge" style="background: {prob_bg}; color: {prob_color};">{opp["probability"]} CONFIDENCE</div>
                    </div>
                    <div class="metric-label">{opp["potential"]} • {opp["description"]}</div>
                </div>
                """,
                    unsafe_allow_html=True,
                )

    # Executive Action Center
    st.markdown("### Executive Actions")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container():
            if st.button("📋 Generate Executive Summary", use_container_width=True, type="primary"):
                st.success("✅ Comprehensive executive report generated and delivered to your inbox!")
                
    with col2:
        with st.container():
            if st.button("📞 Schedule Regional Reviews", use_container_width=True, type="secondary"):
                st.success("✅ Strategic review meetings scheduled with underperforming region leaders!")
                
    with col3:
        with st.container():
            if st.button("🚀 Approve Growth Initiatives", use_container_width=True, type="secondary"):
                st.success("✅ High-priority growth initiatives approved and resources allocated!")


def get_executive_data():
    # Implementation of get_executive_data function
    pass

# Define the function before using it
def render_combined_metrics_animation(time_frame):
    # Get performance data
    performance_data = get_performance_data(time_frame)
    
    # Render components in sequence
    target_achievement_progress_metrics(performance_data)
    render_progress_bar(performance_data)
    render_executive_performance_card(performance_data, time_frame)
    render_performance_summary_metrics(performance_data)
    render_enhanced_progress_tracker(performance_data)
    render_performance_summary_cards(performance_data)

def get_performance_data(time_frame):
    """Calculate all performance metrics based on time frame."""
    if time_frame == "Weekly":
        revenue_achieved = 1.8
        revenue_target = 3.5
        days_passed = 2
        total_days = 7
        period_label = "Week"
    elif time_frame == "Monthly":
        revenue_achieved = 7.8
        revenue_target = 15.0
        days_passed = 10
        total_days = 30
        period_label = "Month"
    else:  # Yearly
        revenue_achieved = 85.0
        revenue_target = 150.0
        days_passed = 200
        total_days = 365
        period_label = "Year"

    # Calculate derived metrics
    revenue_cumulative_target = (days_passed / total_days) * revenue_target
    percent_of_target_achieved = (revenue_achieved / revenue_target) * 100
    percent_expected_by_now = (revenue_cumulative_target / revenue_target) * 100
    status_delta = revenue_achieved - revenue_cumulative_target
    days_remaining = total_days - days_passed
    
    # Calculate performance metrics
    variance_amount = status_delta
    variance_percentage = (variance_amount / revenue_cumulative_target * 100) if revenue_cumulative_target > 0 else 0
    performance_ratio = (revenue_achieved / revenue_cumulative_target) if revenue_cumulative_target > 0 else 1
    
    # Determine performance classification
    if performance_ratio >= 1.1:  # 10% above forecast
        performance_class = "EXCEEDING"
        performance_color = "#059669"
        performance_bg = "linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%)"
        performance_icon = "🚀"
        performance_trend = "↗️"
    elif performance_ratio >= 1.05:  # 5% above forecast
        performance_class = "OUTPERFORMING" 
        performance_color = "#16a34a"
        performance_bg = "linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%)"
        performance_icon = "📈"
        performance_trend = "↗️"
    elif performance_ratio >= 0.95:  # Within 5% of forecast
        performance_class = "ON TARGET"
        performance_color = "#3b82f6"
        performance_bg = "linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%)"
        performance_icon = "🎯"
        performance_trend = "→"
    elif performance_ratio >= 0.9:  # 5-10% below forecast
        performance_class = "MONITORING"
        performance_color = "#f59e0b"
        performance_bg = "linear-gradient(135deg, #fef3c7 0%, #fde68a 100%)"
        performance_icon = "⚠️"
        performance_trend = "↘️"
    else:  # >10% below forecast
        performance_class = "UNDERPERFORMING"
        performance_color = "#dc2626"
        performance_bg = "linear-gradient(135deg, #fee2e2 0%, #fecaca 100%)"
        performance_icon = "📉"
        performance_trend = "↘️"
    
    return {
        'revenue_achieved': revenue_achieved,
        'revenue_target': revenue_target,
        'revenue_cumulative_target': revenue_cumulative_target,
        'days_passed': days_passed,
        'total_days': total_days,
        'days_remaining': days_remaining,
        'period_label': period_label,
        'percent_of_target_achieved': percent_of_target_achieved,
        'percent_expected_by_now': percent_expected_by_now,
        'status_delta': status_delta,
        'variance_amount': variance_amount,
        'variance_percentage': variance_percentage,
        'performance_ratio': performance_ratio,
        'performance_class': performance_class,
        'performance_color': performance_color,
        'performance_bg': performance_bg,
        'performance_icon': performance_icon,
        'performance_trend': performance_trend
    }

def target_achievement_progress_metrics(data):
    """Render the header metrics section."""
    # Determine status and styling based on performance
    if data['performance_ratio'] >= 1.1:
        status_text = "EXCEEDING TARGET"
        progress_color = "#059669"
        status_color = "#16a34a"
    elif data['performance_ratio'] >= 1.05:
        status_text = "AHEAD OF TARGET"
        progress_color = "#16a34a"
        status_color = "#22c55e"
    elif data['performance_ratio'] >= 0.95:
        status_text = "ON TARGET"
        progress_color = "#3b82f6"
        status_color = "#3b82f6"
    elif data['performance_ratio'] >= 0.85:
        status_text = "BEHIND TARGET"
        progress_color = "#f59e0b"
        status_color = "#f59e0b"
    else:
        status_text = "CRITICAL"
        progress_color = "#dc2626"
        status_color = "#dc2626"
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 24px 32px;
            margin: 20px 0;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        ">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div style="display: flex; align-items: center; gap: 16px;">
                    <div style="
                        width: 4px;
                        height: 32px;
                        background: {status_color};
                        border-radius: 2px;
                    "></div>
                    <div>
                        <h3 style="margin: 0; color: #111827; font-size: 20px; font-weight: 600; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;">
                            Target Achievement Progress
                        </h3>
                        <p style="margin: 4px 0 0 0; color: #6b7280; font-size: 14px; font-weight: 400;">
                            {data['period_label']}ly performance • {data['days_passed']} of {data['total_days']} days elapsed
                        </p>
                    </div>
                </div>
                <div style="
                    background: {status_color};
                    color: white;
                    padding: 10px 20px;
                    border-radius: 6px;
                    font-weight: 600;
                    font-size: 13px;
                    text-transform: uppercase;
                    letter-spacing: 0.5px;
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                ">
                    {status_text}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    inner_col1, inner_col2, inner_col3, inner_col4 = st.columns(4)
    
    with inner_col1:
        st.metric(
            label="Current Sales", 
            value=f"${data['revenue_achieved']:.1f}M",
            delta=f"{data['percent_of_target_achieved']:.1f}% of target"
        )
    
    with inner_col2:
        # Calculate variance from expected (current vs what should be achieved by now)
        variance_amount = data['revenue_achieved'] - data['revenue_cumulative_target']
        variance_percentage = (variance_amount / data['revenue_cumulative_target'] * 100) if data['revenue_cumulative_target'] > 0 else 0
        
        # Format the variance display
        if variance_amount >= 0:
            variance_display = f"+${variance_amount:.1f}M"
            variance_delta = f"{variance_percentage:+.1f}% ahead"
            delta_color = "normal"
        else:
            variance_display = f"-${abs(variance_amount):.1f}M"
            variance_delta = f"{variance_percentage:.1f}% behind"
            delta_color = "inverse"
        
        st.metric(
            label="vs Expected",
            value=variance_display,
            delta=variance_delta,
            delta_color=delta_color
        )
    
    with inner_col3:
        st.metric(
            label=f"{data['period_label']}ly Target",
            value=f"${data['revenue_target']:.1f}M",
            delta=None
        )
    
    with inner_col4:
        st.metric(
            label="Time Remaining",
            value=f"{data['days_remaining']} days",
            delta=f"{(data['days_passed']/data['total_days']*100):.0f}% elapsed"
        )

def render_progress_bar(data):
    """Render executive-friendly progress bar with enhanced styling."""
    
    # Determine status and styling based on performance
    if data['performance_ratio'] >= 1.1:
        status_text = "EXCEEDING TARGET"
        progress_color = "#059669"
        status_color = "#16a34a"
    elif data['performance_ratio'] >= 1.05:
        status_text = "AHEAD OF TARGET"
        progress_color = "#16a34a"
        status_color = "#22c55e"
    elif data['performance_ratio'] >= 0.95:
        status_text = "ON TARGET"
        progress_color = "#3b82f6"
        status_color = "#3b82f6"
    elif data['performance_ratio'] >= 0.85:
        status_text = "BEHIND TARGET"
        progress_color = "#f59e0b"
        status_color = "#f59e0b"
    else:
        status_text = "CRITICAL"
        progress_color = "#dc2626"
        status_color = "#dc2626"
    
    fig_progress = go.Figure()
    
    # Background bar (full target) with improved styling
    fig_progress.add_trace(go.Bar(
        x=[100],
        y=['Progress'],
        orientation='h',
        marker=dict(
            color='#f1f5f9',
            line=dict(color='#e2e8f0', width=1)
        ),
        name='Target',
        showlegend=False,
        text=f'Full Target: ${data["revenue_target"]:.1f}M',
        textposition='inside',
        textfont=dict(size=14, color='#64748b', family='Arial')
    ))
    
    # Actual progress bar with dynamic color and enhanced styling
    fig_progress.add_trace(go.Bar(
        x=[data['percent_of_target_achieved']],
        y=['Progress'],
        orientation='h',
        marker=dict(
            color=progress_color,
            line=dict(color=progress_color, width=2)
        ),
        name='Achieved',
        showlegend=False,
        text=f'${data["revenue_achieved"]:.1f}M ({data["percent_of_target_achieved"]:.1f}%)',
        textposition='inside',
        textfont=dict(color='white', size=16, family='Arial Black')
    ))
    
    # Enhanced expected progress line with better annotation
    fig_progress.add_vline(
        x=data['percent_expected_by_now'],
        line=dict(color="#f59e0b", width=4, dash="dash"),
        opacity=0.8,
        annotation=dict(
            text=f"Expected by Day {data['days_passed']}: {data['percent_expected_by_now']:.1f}%<br>${data['revenue_cumulative_target']:.1f}M",
            showarrow=True,
            arrowhead=2,
            arrowcolor="#f59e0b",
            bgcolor="#fffbeb",
            bordercolor="#f59e0b",
            borderwidth=2,
            font=dict(size=12, color='#92400e', family="Arial"),
            align="center",
            yshift=10
        )
    )
    
    # Add variance annotation
    variance_text = f"Variance: {data['variance_percentage']:+.1f}%<br>${data['variance_amount']:+.1f}M vs Expected"
    variance_color = "#059669" if data['variance_amount'] >= 0 else "#dc2626"
    variance_bg = "#ecfdf5" if data['variance_amount'] >= 0 else "#fef2f2"
    
    fig_progress.add_annotation(
        x=85,
        y=0.3,
        text=variance_text,
        showarrow=False,
        bgcolor=variance_bg,
        bordercolor=variance_color,
        borderwidth=2,
        font=dict(size=12, color=variance_color, family="Arial"),
        align="center"
    )
    
    # Enhanced layout with professional styling
    fig_progress.update_layout(
        height=180,
        margin=dict(l=20, r=20, t=40, b=20),
        title=dict(
            text=f"<b>Progress to {data['period_label']}ly Target</b> • {data['days_passed']} of {data['total_days']} days elapsed",
            x=0.02,
            font=dict(size=16, color="#1f2937", family="Arial"),
            pad=dict(b=20)
        ),
        xaxis=dict(
            range=[0, 105],
            title="Percentage of Target Achievement",
            title_font=dict(size=14, color="#374151", family="Arial"),
            showgrid=True,
            gridcolor="#f1f5f9",
            gridwidth=1,
            showline=True,
            linecolor="#e2e8f0",
            linewidth=2,
            tickfont=dict(size=12, color="#64748b"),
            tickformat=".0f",
            ticksuffix="%"
        ),
        yaxis=dict(
            showticklabels=False,
            showgrid=False,
            fixedrange=True
        ),
        plot_bgcolor='rgba(248, 250, 252, 0.5)',
        paper_bgcolor='rgba(0,0,0,0)',
        barmode='overlay',
        font=dict(family="Arial", color="#1f2937")
    )
    
    st.plotly_chart(fig_progress, use_container_width=True, key="executive_progress_bar")
    
    # Executive insight summary
    if data['performance_ratio'] >= 1.05:
        insight_text = f"📈 Outstanding performance! Sales are {data['variance_percentage']:+.1f}% ahead of schedule."
        insight_color = "#059669"
        insight_bg = "#ecfdf5"
    elif data['performance_ratio'] >= 0.95:
        insight_text = f"🎯 Performance is on track with {data['variance_percentage']:+.1f}% variance from expected pace."
        insight_color = "#3b82f6"
        insight_bg = "#eff6ff"
    else:
        insight_text = f"⚠️ Attention needed. Sales are {abs(data['variance_percentage']):.1f}% behind schedule."
        insight_color = "#dc2626"
        insight_bg = "#fef2f2"
    
    st.markdown(
        f"""
        <div style="
            background: {insight_bg};
            border: 1px solid {insight_color}30;
            border-radius: 8px;
            padding: 16px;
            margin-top: 16px;
        ">
            <div style="color: {insight_color}; font-weight: 600; font-size: 14px;">
                💡 Executive Insight: {insight_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

def render_executive_performance_card(data, time_frame):
    """Render the executive performance card using streamlit-card."""
    # Executive Performance Card using streamlit-card
    performance_card = card(
        title=f"{data['performance_icon']} {data['performance_class']}",
        text=[
            f"**Performance vs Forecast**",
            f"",
            f"**Variance:** {data['performance_trend']} {data['variance_percentage']:+.1f}% (${abs(data['variance_amount']):.1f}M)",
            f"**Performance Ratio:** {data['performance_ratio']:.2f}x",
            f"",
            f"*Current performance vs forecast expectations*"
        ],
        image=None,
        styles={
            "card": {
                "width": "100%",
                "height": "200px",
                "border-radius": "12px",
                "box-shadow": "0 4px 12px rgba(0,0,0,0.1)",
                "border": f"2px solid {data['performance_color']}30",
                "border-left": f"6px solid {data['performance_color']}",
                "background": f"linear-gradient(135deg, {data['performance_color']}15, {data['performance_color']}25)"
            },
            "title": {
                "font-size": "24px",
                "font-weight": "bold",
                "color": data['performance_color'],
                "text-align": "center"
            },
            "text": {
                "font-family": "Arial, sans-serif",
                "text-align": "center",
                "color": "#1f2937"
            }
        },
        key=f"performance_card_{time_frame}"
    )

def render_performance_summary_metrics(data):
    """Render the performance summary metrics section."""

    st.markdown("**Forecast Analysis**")
    detail_col1, detail_col2, detail_col3 = st.columns(3)
    
    # Calculate target probability based on current trajectory
    current_pace = data['revenue_achieved'] / data['days_passed'] if data['days_passed'] > 0 else 0
    projected_total = current_pace * data['total_days']
    target_probability = min(95, max(15, (projected_total / data['revenue_target']) * 100))
    
    with detail_col1:
        st.metric(
            label="Forecast (YTD)",
            value=f"${data['revenue_cumulative_target']:.1f}M",
            delta=f"{data['percent_expected_by_now']:.1f}% expected"
        )
    
    with detail_col2:
        prob_delta = "High likelihood" if target_probability >= 80 else "Moderate likelihood" if target_probability >= 60 else "Action needed"
        prob_delta_color = "normal" if target_probability >= 70 else "inverse" if target_probability < 50 else "off"
        st.metric(
            label="Target Probability",
            value=f"{target_probability:.0f}%",
            delta=prob_delta,
            delta_color=prob_delta_color
        )
    
    with detail_col3:
        forecast_variance = abs(1 - data['performance_ratio'])
        forecast_accuracy = max(75, 100 - (forecast_variance * 100))  # Min 75% accuracy
        accuracy_delta = "High confidence" if forecast_accuracy >= 90 else "Moderate confidence" if forecast_accuracy >= 80 else "Lower confidence"
        accuracy_delta_color = "normal" if forecast_accuracy >= 85 else "inverse" if forecast_accuracy < 80 else "off"
        st.metric(
            label="Forecast Accuracy",
            value=f"{forecast_accuracy:.1f}%",
            delta=accuracy_delta,
            delta_color=accuracy_delta_color
        )

def render_enhanced_progress_tracker(data):
    """Render the enhanced progress tracker with multiple data layers."""
    st.markdown("**Achievement Timeline**")
    
    # Create sophisticated progress bar with multiple data layers
    fig_executive = go.Figure()
    
    # Base target track (0-100%)
    fig_executive.add_trace(go.Bar(
        x=[100],
        y=['Target Achievement'],
        orientation='h',
        marker=dict(
            color='#f1f5f9',
            line=dict(color='#cbd5e1', width=1)
        ),
        name='Total Target',
        showlegend=False,
        hovertemplate='Total Target: 100%<extra></extra>'
    ))
    
    # Expected progress zone (what should be achieved by now)
    fig_executive.add_trace(go.Bar(
        x=[data['percent_expected_by_now']],
        y=['Target Achievement'], 
        orientation='h',
        marker=dict(
            color='#fbbf24',
            opacity=0.6,
            line=dict(color='#f59e0b', width=1)
        ),
        name='Expected Progress',
        showlegend=False,
        hovertemplate=f'Expected by now: {data["percent_expected_by_now"]}%.<extra></extra>'
    ))
    
    # Actual achievement bar with dynamic color based on performance
    achievement_color = data['performance_color']
    fig_executive.add_trace(go.Bar(
        x=[data['percent_of_target_achieved']],
        y=['Target Achievement'],
        orientation='h',
        marker=dict(
            color=achievement_color,
            line=dict(color=achievement_color, width=2)
        ),
        name='Actual Achievement',
        showlegend=False,
        text=f'{data["percent_of_target_achieved"]}%.',
        textposition='inside',
        textfont=dict(color='white', size=16, family='Arial Black'),
        hovertemplate=f'Current Achievement: {data["percent_of_target_achieved"]}%<br>Revenue: ${data["revenue_achieved"]}M<extra></extra>'
    ))
    
    # Add milestone markers
    milestones = [25, 50, 75, 100]
    for milestone in milestones:
        fig_executive.add_vline(
            x=milestone,
            line=dict(color='#94a3b8', width=1, dash='dot'),
            opacity=0.5
        )
        fig_executive.add_annotation(
            x=milestone,
            y=0.5,
            text=f"{milestone}%",
            showarrow=False,
            font=dict(size=10, color='#64748b'),
            yshift=20
        )
    
    # Expected progress indicator line
    fig_executive.add_vline(
        x=data['percent_expected_by_now'],
        line=dict(color='#f59e0b', width=4),
        annotation=dict(
            text=f"Expected: {data['percent_expected_by_now']:.1f}%",
            showarrow=True,
            arrowhead=2,
            arrowcolor='#f59e0b',
            bgcolor='#fff7ed',
            bordercolor='#f59e0b',
            borderwidth=1,
            font=dict(size=12, color='#92400e')
        )
    )
    
    fig_executive.update_layout(
        height=80,
        margin=dict(l=0, r=0, t=40, b=0),
        xaxis=dict(
            range=[0, 105],
            showgrid=False,
            showticklabels=True,
            tickmode='array',
            tickvals=[0, 25, 50, 75, 100],
            ticktext=['0%', '25%', '50%', '75%', '100%'],
            tickfont=dict(size=12, color='#64748b')
        ),
        yaxis=dict(
            showticklabels=False,
            showgrid=False,
            fixedrange=True
        ),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        barmode='overlay',
        bargap=0.1
    )
    
    st.plotly_chart(fig_executive, use_container_width=True, key="executive_tracker")

def render_performance_summary_cards(data):
    """Render the performance summary cards section."""
    st.markdown("**Sales Performance**")
    summary_col1, summary_col2, summary_col3 = st.columns(3)
    
    # Calculate required values
    daily_run_rate = data['revenue_achieved'] / data['days_passed'] if data['days_passed'] > 0 else 0
    required_daily_rate = (data['revenue_target'] - data['revenue_achieved']) / data['days_remaining'] if data['days_remaining'] > 0 else 0
    
    # Calculate forecast accuracy (simulated based on performance ratio)
    # Higher accuracy when actual performance is closer to forecast
    forecast_variance = abs(1 - data['performance_ratio'])
    forecast_accuracy = max(75, 100 - (forecast_variance * 100))  # Min 75% accuracy
    
    with summary_col1:
        delta_color = "normal" if data['variance_amount'] >= 0 else "inverse"
        st.metric(
            label="Performance Ratio",
            value=f"{data['performance_ratio']:.2f}x",
            delta=f"{data['variance_percentage']:+.1f}% vs forecast",
            delta_color=delta_color
        )
    
    with summary_col2:
        st.metric(
            label="Current Run Rate",
            value=f"${daily_run_rate:.1f}M",
            delta="per day average"
        )
    
    with summary_col3:
        pace_delta = "On pace" if required_daily_rate <= daily_run_rate else "Needs acceleration"
        pace_delta_color = "normal" if required_daily_rate <= daily_run_rate else "inverse"
        st.metric(
            label="Required Pace",
            value=f"${required_daily_rate:.1f}M",
            delta=pace_delta,
            delta_color=pace_delta_color
        )
