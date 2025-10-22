"""KPI and inventory summary components."""

import streamlit as st


def show_kpi_summary():
    """Display condensed KPI dashboard for hub managers."""
    st.markdown("### Hub Performance")

    # Mock logistics data
    today_throughput = 18750  # packages processed
    yesterday_throughput = 16420
    throughput_change = ((today_throughput - yesterday_throughput) / yesterday_throughput) * 100

    pending_shipments = 342
    completed_shipments = 2156
    
    on_time_rate = 96.8  # percentage
    sla_target = 98.0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="kpi-summary-card sales">
                <div class="kpi-icon">📦</div>
                <div class="kpi-value">{today_throughput:,}</div>
                <div class="kpi-label">Packages Processed</div>
                <div class="kpi-change positive">+{throughput_change:.1f}%</div>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="kpi-summary-card orders">
                <div class="kpi-icon">✅</div>
                <div class="kpi-value">{completed_shipments}</div>
                <div class="kpi-label">Shipments Complete</div>
                <div class="kpi-change">{pending_shipments} in transit</div>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col3:
        sla_color = "positive" if on_time_rate >= sla_target else "negative"
        st.markdown(
            f"""
            <div class="kpi-summary-card traffic">
                <div class="kpi-icon">⏱️</div>
                <div class="kpi-value">{on_time_rate:.1f}%</div>
                <div class="kpi-label">On-Time Delivery</div>
                <div class="kpi-change {sla_color}">Target: {sla_target}%</div>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            """
            <div class="kpi-summary-card conversion">
                <div class="kpi-icon">🚚</div>
                <div class="kpi-value">42</div>
                <div class="kpi-label">Active Drivers</div>
                <div class="kpi-change positive">Peak: 3-7 PM</div>
            </div>
        """,
            unsafe_allow_html=True,
        )


def show_inventory_summary():
    """Display condensed capacity status for all employees."""
    st.markdown("### Capacity Status")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            """
            <div class="inventory-summary-card critical">
                <div class="inventory-icon">🚨</div>
                <div class="inventory-value">2</div>
                <div class="inventory-label">Over Capacity</div>
                <div class="inventory-detail">Chicago, Atlanta Hubs</div>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="inventory-summary-card low">
                <div class="inventory-icon">⚠️</div>
                <div class="inventory-value">85%</div>
                <div class="inventory-label">Memphis Hub</div>
                <div class="inventory-detail">Near capacity</div>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="inventory-summary-card good">
                <div class="inventory-icon">✅</div>
                <div class="inventory-value">18</div>
                <div class="inventory-label">Optimal Capacity</div>
                <div class="inventory-detail">Regional hubs</div>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            """
            <div class="inventory-summary-card new">
                <div class="inventory-icon">📊</div>
                <div class="inventory-value">1,800</div>
                <div class="inventory-label">Available Capacity</div>
                <div class="inventory-detail">Atlanta-Miami corridor</div>
            </div>
        """,
            unsafe_allow_html=True,
        )


def show_manager_summary_cards():
    """Display summary cards for store managers with navigation."""
    st.markdown("### Quick Access")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📋 Daily Operations", key="daily_ops", use_container_width=True):
            st.switch_page("pages/daily_operations.py")

        st.markdown(
            """
            <div class="summary-card operations">
                <div class="summary-stats">
                    <div class="stat-item">
                        <span class="stat-value">5/8</span>
                        <span class="stat-label">Tasks Complete</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">2</span>
                        <span class="stat-label">Urgent Items</span>
                    </div>
                </div>
                <div class="summary-preview">
                    • Morning inventory ✅<br>
                    • Vendor delivery 🔄<br>
                    • Staff meeting ⏳
                </div>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col2:
        if st.button("Team Insights", key="team_insights", use_container_width=True):
            st.switch_page("pages/team_insights.py")

        st.markdown(
            """
            <div class="summary-card team">
                <div class="summary-stats">
                    <div class="stat-item">
                        <span class="stat-value">12/15</span>
                        <span class="stat-label">Staff Present</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">94%</span>
                        <span class="stat-label">Avg Performance</span>
                    </div>
                </div>
                <div class="summary-preview">
                    🏆 Top: Sarah Chen (98%)<br>
                    ⚠️ Coverage gap: 3-4 PM<br>
                    3 shift changes today
                </div>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col3:
        if st.button(
            "Detailed Inventory", key="detailed_inventory", use_container_width=True
        ):
            st.switch_page("pages/inventory.py")

        st.markdown(
            """
            <div class="summary-card inventory">
                <div class="summary-stats">
                    <div class="stat-item">
                        <span class="stat-value">$2.1M</span>
                        <span class="stat-label">Total Value</span>
                    </div>
                    <div class="stat-item">
                        <span class="stat-value">15</span>
                        <span class="stat-label">Reorder Needed</span>
                    </div>
                </div>
                <div class="summary-preview">
                    📱 Electronics: 95% stocked<br>
                    👗 Apparel: 87% stocked<br>
                    👟 Footwear: 92% stocked
                </div>
            </div>
        """,
            unsafe_allow_html=True,
        )
