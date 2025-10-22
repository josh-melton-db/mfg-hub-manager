"""Performance Metrics tab for VP of Logistics Operations."""

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


def show_performance_metrics_tab():
    """Display comprehensive performance metrics and benchmarking."""

    st.markdown("#### 📈 Performance Metrics & Benchmarking")

    # Performance metric selector
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_category = st.selectbox(
            "Metric Category:",
            [
                "Network Performance",
                "Operational Efficiency",
                "Carrier & Route Metrics",
                "Workforce Performance",
            ],
            key="perf_metric_category",
        )

    with col2:
        st.selectbox(
            "Comparison Type:",
            [
                "Year-over-Year",
                "Quarter-over-Quarter",
                "Month-over-Month",
                "Peer Benchmark",
            ],
            key="perf_comparison_type",
        )

    with col3:
        st.selectbox(
            "Geographic Scope:",
            ["National", "Regional", "Hub", "Top/Bottom Performers"],
            key="perf_geographic_scope",
        )

    with col4:
        st.selectbox(
            "Time Period:",
            ["Last 30 Days", "Last Quarter", "Last 6 Months", "Last Year"],
            key="perf_time_period",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Display metrics based on selected category
    if metric_category == "Network Performance":
        show_network_performance_metrics()
    elif metric_category == "Operational Efficiency":
        show_operational_efficiency_metrics()
    elif metric_category == "Carrier & Route Metrics":
        show_carrier_route_metrics()
    else:  # Workforce Performance
        show_workforce_performance_metrics()


def show_network_performance_metrics():
    """Display network performance metrics and analysis."""

    st.markdown("### 📦 Network Performance Analysis")

    # Key network metrics
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">42.3M</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+12.3%</div>
            </div>
            <div class="metric-label">Packages Delivered</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">97.2%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+1.8%</div>
            </div>
            <div class="metric-label">On-Time Delivery</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">$3.42</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">-$0.12</div>
            </div>
            <div class="metric-label">Cost Per Package</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col4:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">91.8%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+3.2%</div>
            </div>
            <div class="metric-label">Network Capacity Utilization</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col5:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">2.1 days</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">-0.3</div>
            </div>
            <div class="metric-label">Avg Transit Time</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Network performance breakdown
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 📊 Package Volume by Service Level")

        service_levels = pd.DataFrame(
            {
                "Service": [
                    "Next Day",
                    "2-Day",
                    "Ground",
                    "Freight",
                    "International",
                ],
                "Volume_M": [8.4, 12.7, 18.2, 2.1, 0.9],
                "Growth_Rate": [15.2, 18.5, 8.3, 22.1, 12.8],
            }
        )

        fig_volume = px.bar(
            service_levels,
            x="Service",
            y="Volume_M",
            color="Growth_Rate",
            title="Package Volume by Service Level (M)",
            color_continuous_scale="RdYlGn",
        )
        fig_volume.update_layout(height=350)
        st.plotly_chart(fig_volume, use_container_width=True)

    with col2:
        st.markdown("#### 💹 Delivery Performance Trends")

        # Generate monthly delivery performance data
        months = pd.date_range(start="2023-12-01", periods=12, freq="ME")
        performance_data = pd.DataFrame(
            {
                "Month": months,
                "On_Time_Delivery": np.random.normal(97.2, 1.1, 12),
                "Package_Accuracy": np.random.normal(99.3, 0.5, 12),
                "Service_Quality": np.random.normal(96.5, 1.2, 12),
            }
        )

        fig_performance = go.Figure()
        fig_performance.add_trace(
            go.Scatter(
                x=performance_data["Month"],
                y=performance_data["On_Time_Delivery"],
                mode="lines",
                name="On-Time Delivery",
                line=dict(color="#1f4e79"),
            )
        )
        fig_performance.add_trace(
            go.Scatter(
                x=performance_data["Month"],
                y=performance_data["Package_Accuracy"],
                mode="lines",
                name="Package Accuracy",
                line=dict(color="#28a745"),
            )
        )
        fig_performance.add_trace(
            go.Scatter(
                x=performance_data["Month"],
                y=performance_data["Service_Quality"],
                mode="lines",
                name="Service Quality",
                line=dict(color="#3b82f6"),
            )
        )

        fig_performance.update_layout(
            height=350, title="Delivery Performance Trends (%)", yaxis_title="Performance (%)"
        )
        st.plotly_chart(fig_performance, use_container_width=True)

    # Regional hub performance comparison
    st.markdown("#### 🌎 Regional Hub Performance Comparison")

    regional_hubs = pd.DataFrame(
        {
            "Region": ["West Coast", "East Coast", "Southeast", "Central", "Northeast"],
            "Volume_M": [12.4, 11.8, 8.7, 9.2, 5.7],
            "On_Time_Rate": [94.2, 97.8, 98.1, 96.4, 97.2],
            "Capacity_Util": [92.1, 88.8, 86.3, 94.2, 89.7],
            "Cost_Per_Pkg": [3.75, 3.51, 3.33, 3.94, 4.12],
        }
    )

    # Create hub performance heatmap
    fig_heatmap = px.imshow(
        regional_hubs.set_index("Region")[
            ["Volume_M", "On_Time_Rate", "Capacity_Util", "Cost_Per_Pkg"]
        ].T,
        title="Regional Hub Performance Heatmap",
        color_continuous_scale="RdYlGn",
        aspect="auto",
    )
    fig_heatmap.update_layout(height=300)
    st.plotly_chart(fig_heatmap, use_container_width=True)


def show_operational_efficiency_metrics():
    """Display operational efficiency metrics and analysis."""

    st.markdown("### ⚙️ Operational Efficiency Analysis")

    # Key operational metrics
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">285 pkg/hr</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+22</div>
            </div>
            <div class="metric-label">Sort Throughput</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">92.7%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+3.4%</div>
            </div>
            <div class="metric-label">Hub Utilization</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">94.8%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+2.7%</div>
            </div>
            <div class="metric-label">Labor Efficiency</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col4:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">93.8%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+4.1%</div>
            </div>
            <div class="metric-label">Route Efficiency</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col5:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">$3.23</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">-$0.18</div>
            </div>
            <div class="metric-label">Cost per Package</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    # Operational efficiency breakdown
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 📦 Package Processing Performance")

        processing_metrics = pd.DataFrame(
            {
                "Metric": [
                    "Sort Accuracy",
                    "Throughput Rate",
                    "Misroute Rate",
                    "Damage Rate",
                    "Lost Package Rate",
                ],
                "Current": [99.2, 285, 0.8, 0.3, 0.1],
                "Target": [99.5, 300, 0.5, 0.2, 0.05],
                "Industry_Avg": [98.5, 250, 1.2, 0.5, 0.2],
            }
        )

        fig_processing = go.Figure()
        fig_processing.add_trace(
            go.Bar(
                x=processing_metrics["Metric"],
                y=processing_metrics["Current"],
                name="Current",
                marker_color="#1f4e79",
            )
        )
        fig_processing.add_trace(
            go.Bar(
                x=processing_metrics["Metric"],
                y=processing_metrics["Target"],
                name="Target",
                marker_color="#28a745",
            )
        )
        fig_processing.add_trace(
            go.Bar(
                x=processing_metrics["Metric"],
                y=processing_metrics["Industry_Avg"],
                name="Industry Avg",
                marker_color="#ffc107",
            )
        )

        fig_processing.update_layout(height=350, barmode="group")
        st.plotly_chart(fig_processing, use_container_width=True)

    with col2:
        st.markdown("#### 🕐 Time-Based Efficiency")

        time_metrics = pd.DataFrame(
            {
                "Process": [
                    "Package Sorting",
                    "Load/Unload",
                    "Route Planning",
                    "Hub Transfer",
                    "Last Mile Delivery",
                ],
                "Avg_Time_Minutes": [2.3, 18.2, 5.4, 45.7, 127.4],
                "Efficiency_Score": [96.1, 92.4, 94.7, 88.3, 91.2],
            }
        )

        fig_time = px.scatter(
            time_metrics,
            x="Avg_Time_Minutes",
            y="Efficiency_Score",
            size=[20] * 5,
            hover_name="Process",
            title="Process Time vs Efficiency",
            color="Efficiency_Score",
            color_continuous_scale="RdYlGn",
        )
        fig_time.update_layout(height=350)
        st.plotly_chart(fig_time, use_container_width=True)

    # Hub performance ranking
    st.markdown("#### 🏪 Hub Performance Ranking")

    # Generate mock hub performance data
    hub_performance = pd.DataFrame(
        {
            "Hub_ID": [f"HUB-{str(i).zfill(3)}" for i in range(1, 21)],
            "Location": [f"Hub {i}" for i in range(1, 21)],
            "Efficiency_Score": np.random.uniform(75, 98, 20),
            "Volume_M": np.random.uniform(0.8, 2.4, 20),
            "On_Time_Rate": np.random.uniform(92.2, 99.9, 20),
            "Workforce_Score": np.random.uniform(80, 95, 20),
        }
    ).round(2)

    # Sort by efficiency score
    hub_performance = hub_performance.sort_values(
        "Efficiency_Score", ascending=False
    )

    # Display top 10 performers
    col1, col2 = st.columns([2, 1])

    with col1:
        # Performance scatter plot
        fig_hubs = px.scatter(
            hub_performance,
            x="Volume_M",
            y="Efficiency_Score",
            size="On_Time_Rate",
            color="Workforce_Score",
            hover_name="Location",
            title="Hub Performance: Volume vs Efficiency",
            color_continuous_scale="Viridis",
        )
        fig_hubs.update_layout(height=400)
        st.plotly_chart(fig_hubs, use_container_width=True)

    with col2:
        st.markdown("**Top 10 Performing Hubs**")

        for i, row in hub_performance.head(10).iterrows():
            rank_color = (
                "#28a745"
                if row["Efficiency_Score"] >= 90
                else "#ffc107"
                if row["Efficiency_Score"] >= 85
                else "#dc3545"
            )

            st.markdown(
                f"""
            <div style="
                background-color: #f8f9fa;
                padding: 10px;
                border-radius: 6px;
                margin-bottom: 6px;
                border-left: 3px solid {rank_color};
                font-size: 13px;
            ">
                <div style="font-weight: 600;">{row["Location"]}</div>
                <div style="color: #6c757d;">
                    Efficiency: {row["Efficiency_Score"]:.1f}%<br>
                    Volume: {row["Volume_M"]:.1f}M packages
                </div>
            </div>
            """,
                unsafe_allow_html=True,
            )


def show_carrier_route_metrics():
    """Display carrier and route performance metrics and analysis."""

    st.markdown("### 🚛 Carrier & Route Performance Analysis")

    # Carrier metrics
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">94.7%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+2.3%</div>
            </div>
            <div class="metric-label">Carrier On-Time Rate</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">98.3%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+1.1%</div>
            </div>
            <div class="metric-label">Route Completion Rate</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">$3.45/pkg</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">-$0.12</div>
            </div>
            <div class="metric-label">Average Delivery Cost</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col4:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">142 mi</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+8</div>
            </div>
            <div class="metric-label">Avg Route Distance</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col5:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">92%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+5%</div>
            </div>
            <div class="metric-label">Route Optimization Score</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    # Carrier performance analysis
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 🎯 Carrier Performance Comparison")

        carriers = pd.DataFrame(
            {
                "Carrier": [
                    "Carrier A",
                    "Carrier B",
                    "Carrier C",
                    "Carrier D",
                ],
                "Routes": [847, 1563, 945, 431],
                "Avg_Cost": [3.45, 3.89, 4.12, 3.67],
                "On_Time_Rate": [96.8, 94.7, 92.5, 95.4],
                "Reliability_Score": [95.2, 91.1, 88.4, 93.8],
            }
        )

        fig_carriers = px.scatter(
            carriers,
            x="Routes",
            y="Avg_Cost",
            size="On_Time_Rate",
            color="Reliability_Score",
            hover_name="Carrier",
            title="Carrier Performance: Routes vs Cost",
            color_continuous_scale="Viridis",
        )
        fig_carriers.update_layout(height=350)
        st.plotly_chart(fig_carriers, use_container_width=True)

    with col2:
        st.markdown("#### 📈 Route Efficiency Metrics")

        route_data = pd.DataFrame(
            {
                "Stage": [
                    "Planning",
                    "Dispatch",
                    "In Transit",
                    "Last Mile",
                    "Delivery",
                ],
                "Efficiency_Rate": [98.2, 96.8, 94.5, 91.7, 97.3],
                "Package_Count": [42000, 39800, 38500, 37200, 36800],
                "Avg_Time_Hours": [0.5, 1.3, 4.7, 2.2, 0.8],
            }
        )

        fig_route = go.Figure()
        fig_route.add_trace(
            go.Scatter(
                x=route_data["Stage"],
                y=route_data["Efficiency_Rate"],
                mode="lines+markers",
                name="Efficiency Rate (%)",
                yaxis="y",
                line=dict(color="#1f4e79", width=3),
                marker=dict(size=10),
            )
        )

        fig_route.add_trace(
            go.Bar(
                x=route_data["Stage"],
                y=route_data["Package_Count"],
                name="Package Count",
                yaxis="y2",
                opacity=0.6,
                marker_color="#28a745",
            )
        )

        fig_route.update_layout(
            height=350,
            title="Route Stage Performance",
            yaxis=dict(title="Efficiency Rate (%)", side="left"),
            yaxis2=dict(title="Package Count", side="right", overlaying="y"),
        )

        st.plotly_chart(fig_route, use_container_width=True)


def show_workforce_performance_metrics():
    """Display workforce performance metrics and analysis."""

    st.markdown("### 👨‍💼 Workforce Performance Analysis")

    # Employee metrics
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">4.2/5.0</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+0.4</div>
            </div>
            <div class="metric-label">Employee Satisfaction</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">108.4%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+8.4%</div>
            </div>
            <div class="metric-label">Productivity Index</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">12.8%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">-3.2%</div>
            </div>
            <div class="metric-label">Turnover Rate</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col4:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">94.7%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+12.3%</div>
            </div>
            <div class="metric-label">Training Completion</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with col5:
        st.markdown(
            f"""
        <div class="metric-container">
            <div class="metric-value-container">
                <div class="metric-value">87.6%</div>
                <div class="metric-badge" style="background: #dcfce7; color: #16a34a;">+4.8%</div>
            </div>
            <div class="metric-label">Performance Score</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    # Employee performance analysis
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 📊 Performance by Department")

        dept_performance = pd.DataFrame(
            {
                "Department": [
                    "Sales",
                    "Customer Service",
                    "Inventory",
                    "Operations",
                    "Management",
                ],
                "Avg_Performance": [89.2, 87.8, 85.4, 88.7, 92.1],
                "Employee_Count": [45, 32, 28, 18, 12],
                "Satisfaction": [4.3, 4.1, 4.0, 4.2, 4.5],
            }
        )

        fig_dept = px.bar(
            dept_performance,
            x="Department",
            y="Avg_Performance",
            color="Satisfaction",
            title="Department Performance Score",
            color_continuous_scale="Viridis",
        )
        fig_dept.update_layout(height=350)
        st.plotly_chart(fig_dept, use_container_width=True)

    with col2:
        st.markdown("#### 🎯 Training Impact Analysis")

        training_impact = pd.DataFrame(
            {
                "Training_Program": [
                    "Customer Service",
                    "Technical Skills",
                    "Leadership",
                    "Product Knowledge",
                    "Safety",
                ],
                "Completion_Rate": [96.5, 89.2, 78.4, 92.8, 98.1],
                "Performance_Improvement": [8.7, 12.3, 15.2, 6.9, 4.2],
                "Employee_Feedback": [4.4, 4.1, 4.6, 4.2, 3.9],
            }
        )

        fig_training = px.scatter(
            training_impact,
            x="Completion_Rate",
            y="Performance_Improvement",
            size="Employee_Feedback",
            hover_name="Training_Program",
            title="Training Completion vs Performance Impact",
            color="Employee_Feedback",
            color_continuous_scale="RdYlGn",
        )
        fig_training.update_layout(height=350)
        st.plotly_chart(fig_training, use_container_width=True)

    # Performance improvement recommendations
    st.markdown("#### 💡 Performance Improvement Recommendations")

    col1, col2, col3 = st.columns(3)

    recommendations = [
        {
            "category": "Training",
            "recommendations": [
                "Enhance technical skills training program",
                "Implement leadership development for high performers",
                "Add AI tool training modules",
            ],
        },
        {
            "category": "Recognition",
            "recommendations": [
                "Expand employee recognition program",
                "Implement peer-to-peer feedback system",
                "Create performance milestone rewards",
            ],
        },
        {
            "category": "Process",
            "recommendations": [
                "Streamline inventory management processes",
                "Implement flexible scheduling options",
                "Deploy performance analytics dashboard",
            ],
        },
    ]

    for i, rec_group in enumerate(recommendations):
        with [col1, col2, col3][i]:
            st.markdown(f"**{rec_group['category']} Improvements**")
            for rec in rec_group["recommendations"]:
                st.markdown(f"• {rec}")

    # Performance trends
    st.markdown("#### 📈 Employee Performance Trends")

    months = pd.date_range(start="2023-12-01", periods=12, freq="ME")
    performance_trends = pd.DataFrame(
        {
            "Month": months,
            "Overall_Performance": np.random.normal(87.6, 3.2, 12),
            "Employee_Satisfaction": np.random.normal(4.2, 0.3, 12),
            "Turnover_Rate": np.random.normal(12.8, 2.1, 12),
        }
    )

    fig_trends = go.Figure()
    fig_trends.add_trace(
        go.Scatter(
            x=performance_trends["Month"],
            y=performance_trends["Overall_Performance"],
            mode="lines+markers",
            name="Performance Score (%)",
            line=dict(color="#1f4e79", width=3),
        )
    )

    fig_trends.add_trace(
        go.Scatter(
            x=performance_trends["Month"],
            y=performance_trends["Employee_Satisfaction"] * 20,  # Scale for visibility
            mode="lines+markers",
            name="Satisfaction (scaled)",
            line=dict(color="#28a745", width=3),
            yaxis="y2",
        )
    )

    fig_trends.update_layout(
        height=350,
        title="Employee Performance Trends",
        yaxis=dict(title="Performance Score (%)", side="left"),
        yaxis2=dict(title="Satisfaction Score", side="right", overlaying="y"),
    )

    st.plotly_chart(fig_trends, use_container_width=True)
