import os
import streamlit as st
import psycopg
import plotly.express as px
import plotly.graph_objects as go
from dotenv import load_dotenv
load_dotenv(".env.cloud")

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Customer 360 | Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0B1020;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background: #11182B;
    border-right: 1px solid #27324A;
}

[data-testid="stSidebar"] h1 {
    color: #A78BFA;
}

[data-testid="stMetric"] {
    background: #151E33;
    border: 1px solid #27324A;
    padding: 22px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"] {
    color: #A3AEC2;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF;
}

h1, h2, h3 {
    color: #F8FAFC;
}

p {
    color: #A3AEC2;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

hr {
    border-color: #27324A;
}

div[data-testid="stPlotlyChart"] {
    background: #151E33;
    padding: 12px;
    border: 1px solid #27324A;
    border-radius: 14px;
}

.stTextInput input {
    background: #151E33;
    color: white;
    border: 1px solid #374766;
    border-radius: 8px;
}

.stButton button {
    background: #7C3AED;
    color: white;
    border: none;
    border-radius: 8px;
}

.stButton button:hover {
    background: #6D28D9;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------
def get_connection():
    database_url = os.getenv("NEON_DATABASE_URL")

    if not database_url:
        raise ValueError("NEON_DATABASE_URL is missing!")

    return psycopg.connect(database_url)

def fetch_data(query, params=None):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()


# --------------------------------------------------
# CHART THEME
# --------------------------------------------------

def style_chart(fig):
    fig.update_layout(
        paper_bgcolor="#151E33",
        plot_bgcolor="#151E33",
        font=dict(color="#E2E8F0"),
        margin=dict(l=30, r=30, t=65, b=30),
        title_font_size=18,
        legend_title_font_color="#A3AEC2",
        xaxis=dict(
            showgrid=False,
            zeroline=False
        ),
        yaxis=dict(
            gridcolor="#27324A",
            zeroline=False
        )
    )
    return fig


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("# ◈ CUSTOMER 360")
    st.caption("CUSTOMER INTELLIGENCE PLATFORM")

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Overview",
            "Customer Intelligence",
            "Revenue Analytics",
            "Product & Brand Analytics"
        ]
    )

    st.divider()

    st.markdown("### PLATFORM STATUS")

    st.success("Database Connected")

    st.caption("Powered by Python · Polars · PostgreSQL")


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    "<h1 style='font-size:32px;'>Customer Intelligence</h1>",
    unsafe_allow_html=True
)

st.caption(
    "Understand customer behaviour. Discover business insights. "
    "Make data-driven decisions."
)

st.divider()


# --------------------------------------------------
# MAIN DASHBOARD
# --------------------------------------------------

try:

    overview = fetch_data("""
        SELECT
            COUNT(*) AS total_events,
            COUNT(DISTINCT user_id) AS total_customers,
            COUNT(*) FILTER (
                WHERE event_type = 'purchase'
            ) AS total_purchases,
            ROUND(
                SUM(price) FILTER (
                    WHERE event_type = 'purchase'
                )::NUMERIC, 2
            ) AS total_revenue
        FROM customer_events;
    """)

    total_events, total_customers, total_purchases, total_revenue = overview[0]

    total_revenue = float(total_revenue or 0)

    # --------------------------------------------------
    # OVERVIEW
    # --------------------------------------------------

    if page == "Overview":

        st.subheader("Business Overview")
        st.caption("Key performance indicators across the platform")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Events",
            f"{total_events:,}",
            help="Total processed customer interaction records"
        )

        col2.metric(
            "Total Customers",
            f"{total_customers:,}"
        )

        col3.metric(
            "Total Purchases",
            f"{total_purchases:,}"
        )

        col4.metric(
            "Total Revenue",
            f"₹{total_revenue:,.2f}"
        )

        st.write("")

        left, right = st.columns(2)

        # Event distribution
        with left:

            event_data = fetch_data("""
                SELECT event_type, COUNT(*)
                FROM customer_events
                GROUP BY event_type
                ORDER BY COUNT(*) DESC;
            """)

            fig = px.pie(
                names=[row[0] for row in event_data],
                values=[row[1] for row in event_data],
                hole=0.65,
                title="Customer Event Distribution",
                color_discrete_sequence=[
                    "#8B5CF6",
                    "#06B6D4",
                    "#F59E0B",
                    "#EC4899"
                ]
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent"
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        # Customer segmentation
        with right:

            segment_data = fetch_data("""
                SELECT customer_segment, COUNT(*)
                FROM customer_360_summary
                GROUP BY customer_segment
                ORDER BY COUNT(*) DESC;
            """)

            fig = px.bar(
                x=[row[0] for row in segment_data],
                y=[row[1] for row in segment_data],
                title="Customer Segmentation",
                labels={
                    "x": "Customer Segment",
                    "y": "Customers"
                },
                color=[row[0] for row in segment_data],
                color_discrete_sequence=[
                    "#8B5CF6",
                    "#06B6D4",
                    "#F59E0B"
                ]
            )

            fig.update_layout(showlegend=False)

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        # Monthly revenue
        st.subheader("Revenue Performance")

        monthly_data = fetch_data("""
            SELECT
                DATE_TRUNC('month', event_time) AS month,
                SUM(price) AS revenue
            FROM customer_events
            WHERE event_type = 'purchase'
            GROUP BY month
            ORDER BY month;
        """)

        fig = px.area(
            x=[row[0] for row in monthly_data],
            y=[float(row[1]) for row in monthly_data],
            title="Monthly Revenue Trend",
            labels={
                "x": "Month",
                "y": "Revenue"
            }
        )

        fig.update_traces(
            line_color="#8B5CF6",
            fillcolor="rgba(139,92,246,0.15)"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


    # --------------------------------------------------
    # CUSTOMER INTELLIGENCE
    # --------------------------------------------------

    elif page == "Customer Intelligence":

        st.subheader("Customer Intelligence")
        st.caption("Explore customer profiles and purchasing behaviour")

        search_id = st.text_input(
            "Search Customer ID",
            placeholder="Enter a customer ID..."
        )

        if search_id.strip():

            if not search_id.isdigit():

                st.warning("Please enter a valid numeric customer ID.")

            else:

                customer = fetch_data("""
                    SELECT *
                    FROM customer_360_summary
                    WHERE user_id = %s;
                """, (int(search_id),))

                if customer:

                    columns = [
                        "user_id",
                        "total_views",
                        "total_cart_additions",
                        "total_purchases",
                        "total_spent",
                        "average_purchase_value",
                        "active_days",
                        "last_activity",
                        "customer_segment",
                        "purchase_frequency"
                    ]

                    data = dict(zip(columns, customer[0]))

                    st.success("Customer profile found!")

                    a, b, c = st.columns(3)

                    a.metric("Total Purchases", data["total_purchases"])
                    b.metric("Total Spent", f"₹{float(data['total_spent'] or 0):,.2f}")
                    c.metric("Active Days", data["active_days"])

                    a, b, c = st.columns(3)

                    a.metric("Total Views", data["total_views"])
                    b.metric("Cart Additions", data["total_cart_additions"])
                    c.metric("Customer Segment", data["customer_segment"])

                    st.write("Purchase Frequency:", data["purchase_frequency"])
                    st.write("Last Activity:", data["last_activity"])

                else:

                    st.warning("Customer not found.")

        st.divider()

        st.subheader("Customer Segments")

        segment_data = fetch_data("""
            SELECT customer_segment, COUNT(*)
            FROM customer_360_summary
            GROUP BY customer_segment;
        """)

        fig = px.pie(
            names=[row[0] for row in segment_data],
            values=[row[1] for row in segment_data],
            hole=0.55,
            color_discrete_sequence=[
                "#8B5CF6",
                "#06B6D4",
                "#F59E0B"
            ]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


    # --------------------------------------------------
    # REVENUE ANALYTICS
    # --------------------------------------------------

    elif page == "Revenue Analytics":

        st.subheader("Revenue Analytics")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Revenue", f"₹{total_revenue:,.2f}")

        with col2:
            st.metric("Total Purchases", f"{total_purchases:,}")

        monthly_data = fetch_data("""
            SELECT
                DATE_TRUNC('month', event_time) AS month,
                SUM(price) AS revenue
            FROM customer_events
            WHERE event_type = 'purchase'
            GROUP BY month
            ORDER BY month;
        """)

        fig = px.line(
            x=[row[0] for row in monthly_data],
            y=[float(row[1]) for row in monthly_data],
            markers=True,
            title="Monthly Revenue Trend",
            labels={
                "x": "Month",
                "y": "Revenue"
            }
        )

        fig.update_traces(
            line_color="#8B5CF6",
            marker_color="#06B6D4"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        brand_revenue = fetch_data("""
            SELECT
                brand,
                ROUND(SUM(price)::NUMERIC, 2)
            FROM customer_events
            WHERE event_type = 'purchase'
            GROUP BY brand
            ORDER BY SUM(price) DESC
            LIMIT 10;
        """)

        fig = px.bar(
            x=[float(row[1]) for row in brand_revenue],
            y=[row[0] for row in brand_revenue],
            orientation="h",
            title="Top 10 Brands by Revenue",
            labels={
                "x": "Revenue",
                "y": "Brand"
            }
        )

        fig.update_layout(
            yaxis=dict(autorange="reversed")
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


    # --------------------------------------------------
    # PRODUCT AND BRAND ANALYTICS
    # --------------------------------------------------

    elif page == "Product & Brand Analytics":

        st.subheader("Product & Brand Analytics")

        product_data = fetch_data("""
            SELECT
                product_id,
                COUNT(*) AS purchases,
                ROUND(SUM(price)::NUMERIC, 2) AS revenue
            FROM customer_events
            WHERE event_type = 'purchase'
            GROUP BY product_id
            ORDER BY revenue DESC
            LIMIT 10;
        """)

        fig = px.bar(
            x=[str(row[0]) for row in product_data],
            y=[row[1] for row in product_data],
            title="Top 10 Products by Purchase Count",
            labels={
                "x": "Product ID",
                "y": "Purchases"
            }
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        brand_data = fetch_data("""
            SELECT
                brand,
                ROUND(SUM(price)::NUMERIC, 2) AS revenue
            FROM customer_events
            WHERE event_type = 'purchase'
            GROUP BY brand
            ORDER BY revenue DESC
            LIMIT 10;
        """)

        fig = px.bar(
            x=[row[0] for row in brand_data],
            y=[float(row[1]) for row in brand_data],
            title="Top 10 Brands by Revenue",
            labels={
                "x": "Brand",
                "y": "Revenue"
            }
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    st.divider()

    st.caption(
        "CUSTOMER 360 ANALYTICS PLATFORM | "
        "Built with Python, Polars, PostgreSQL and Streamlit"
    )

except Exception as error:

    st.error("Unable to load dashboard data.")

    st.caption(
        "Check your PostgreSQL connection and database configuration."
    )

    print("Dashboard error:", error)