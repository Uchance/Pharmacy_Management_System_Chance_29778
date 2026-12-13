"""
Name: Uwamahoro Chance
Student ID: 29778
Group: TUE
Project: Pharmacy Management System
Phase: VII - Documentation, Innovation and Final Presentation

Read-only Streamlit dashboard for the project's Oracle PDB.
All business operations remain in Oracle PL/SQL and database triggers.
"""

from __future__ import annotations

import os
from datetime import date, datetime, time, timedelta
from typing import Any

import oracledb
import pandas as pd
import streamlit as st


PDB_DSN_DEFAULT = "localhost:1521/TUE_29778_CHANCE_PHARM_DB"


st.set_page_config(
    page_title="Pharmacy Management Dashboard",
    page_icon="💊",
    layout="wide",
)

st.title("💊 Pharmacy Management Dashboard")
st.caption(
    "Live, read-only monitoring interface connected to the Oracle Pharmacy PDB. "
    "Sales, stock changes, payments, and security rules remain controlled by Oracle."
)


def get_connection() -> oracledb.Connection:
    """Open a short-lived Oracle connection using local environment variables."""
    user = os.getenv("PHARMACY_DB_USER", "PHARM_DASHBOARD")
    password = os.getenv("PHARMACY_DB_PASSWORD")
    dsn = os.getenv("PHARMACY_DB_DSN", PDB_DSN_DEFAULT)

    if not password:
        raise RuntimeError(
            "Set PHARMACY_DB_PASSWORD in your local environment before starting the dashboard."
        )

    return oracledb.connect(user=user, password=password, dsn=dsn)


def query_df(sql: str, params: dict[str, Any] | None = None) -> pd.DataFrame:
    """Execute a read-only SELECT and return its rows as a DataFrame."""
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(sql, params or {})
            columns = [item[0] for item in cursor.description or []]
            rows = cursor.fetchall()
    return pd.DataFrame(rows, columns=columns)


def scalar(sql: str, params: dict[str, Any] | None = None) -> Any:
    frame = query_df(sql, params)
    if frame.empty:
        return 0
    return frame.iloc[0, 0]


def money(value: Any) -> str:
    try:
        return f"{float(value or 0):,.2f}"
    except (TypeError, ValueError):
        return "0.00"


with st.sidebar:
    st.header("Dashboard filters")
    today = date.today()
    start_date = st.date_input("Start date", value=today - timedelta(days=30))
    end_date = st.date_input("End date", value=today)
    st.caption("The end date is included in the selected reporting period.")
    st.divider()
    st.caption("Connection: Oracle Database 21c XE")
    st.caption("PDB: TUE_29778_CHANCE_PHARM_DB")
    st.caption("Account: PHARM_DASHBOARD (read-only)")


if start_date > end_date:
    st.error("The start date must be on or before the end date.")
    st.stop()

start_dt = datetime.combine(start_date, time.min)
end_exclusive = datetime.combine(end_date + timedelta(days=1), time.min)
date_params = {"start_date": start_dt, "end_date": end_exclusive}

try:
    database_info = query_df(
        """
        SELECT
            SYS_CONTEXT('USERENV', 'DB_NAME') AS DATABASE_NAME,
            SYS_CONTEXT('USERENV', 'CON_NAME') AS PDB_NAME,
            SYS_CONTEXT('USERENV', 'SESSION_USER') AS SESSION_USER
        FROM DUAL
        """
    )
    info = database_info.iloc[0]
    if info["PDB_NAME"] != "TUE_29778_CHANCE_PHARM_DB":
        st.error(
            "Connected to an unexpected PDB. Expected "
            "TUE_29778_CHANCE_PHARM_DB; refusing to display project data."
        )
        st.stop()

    st.success(
        f"Connected to {info['PDB_NAME']} as {info['SESSION_USER']} "
        f"(database {info['DATABASE_NAME']})."
    )

    totals = query_df(
        """
        SELECT
            COUNT(*) AS SALES_COUNT,
            NVL(SUM(TOTAL_AMOUNT), 0) AS SALES_REVENUE,
            NVL(AVG(TOTAL_AMOUNT), 0) AS AVERAGE_SALE
        FROM CHANCE_ADMIN.SALES
        WHERE SALE_DATE >= :start_date
          AND SALE_DATE < :end_date
        """,
        date_params,
    ).iloc[0]

    medicine_count = int(
        scalar("SELECT COUNT(*) FROM CHANCE_ADMIN.VW_MEDICINE_READONLY")
    )
    low_stock_count = int(
        scalar(
            """
            SELECT COUNT(*)
            FROM CHANCE_ADMIN.VW_MEDICINE_READONLY
            WHERE QUANTITY_IN_STOCK <= 10
            """
        )
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Sales in period", f"{int(totals['SALES_COUNT']):,}")
    k2.metric("Sales revenue", money(totals["SALES_REVENUE"]))
    k3.metric("Average sale", money(totals["AVERAGE_SALE"]))
    k4.metric("Medicines in catalogue", f"{medicine_count:,}")

    if low_stock_count:
        st.warning(
            f"{low_stock_count} medicine item(s) have stock at or below 10 units. "
            "This dashboard threshold is an informational indicator, not a database reorder rule."
        )
    else:
        st.info("No medicine items are at or below the dashboard's 10-unit low-stock indicator.")

    st.subheader("Sales trend")
    trend = query_df(
        """
        SELECT TRUNC(SALE_DATE) AS SALE_DAY,
               COUNT(*) AS NUMBER_OF_SALES,
               SUM(TOTAL_AMOUNT) AS DAILY_REVENUE
        FROM CHANCE_ADMIN.SALES
        WHERE SALE_DATE >= :start_date
          AND SALE_DATE < :end_date
        GROUP BY TRUNC(SALE_DATE)
        ORDER BY SALE_DAY
        """,
        date_params,
    )
    if trend.empty:
        st.info("No sales were recorded in the selected date range.")
    else:
        trend["SALE_DAY"] = pd.to_datetime(trend["SALE_DAY"])
        st.line_chart(trend.set_index("SALE_DAY")["DAILY_REVENUE"])

    left, right = st.columns(2)

    with left:
        st.subheader("Cashier performance")
        cashiers = query_df(
            """
            SELECT CASHIER_ID, CASHIER_NAME,
                   TOTAL_SALES,
                   TOTAL_REVENUE
            FROM CHANCE_ADMIN.VW_SALES_SUMMARY
            ORDER BY TOTAL_REVENUE DESC, CASHIER_ID
            """
        )
        st.dataframe(cashiers, use_container_width=True, hide_index=True)

    with right:
        st.subheader("Medicine stock overview")
        stock = query_df(
            """
            SELECT MEDICINE_ID, MEDICINE_NAME, QUANTITY_IN_STOCK,
                   UNIT_PRICE, EXPIRY_DATE
            FROM CHANCE_ADMIN.VW_MEDICINE_READONLY
            ORDER BY QUANTITY_IN_STOCK ASC, MEDICINE_NAME
            """
        )
        st.dataframe(stock, use_container_width=True, hide_index=True)

    st.subheader("Top-selling medicines in selected period")
    top_medicines = query_df(
        """
        SELECT MEDICINE_NAME,
               SUM(QUANTITY) AS UNITS_SOLD,
               SUM(LINE_TOTAL) AS SALES_VALUE
        FROM CHANCE_ADMIN.VW_SALES_REPORT
        WHERE SALE_DATE >= :start_date
          AND SALE_DATE < :end_date
        GROUP BY MEDICINE_NAME
        ORDER BY UNITS_SOLD DESC, MEDICINE_NAME
        FETCH FIRST 10 ROWS ONLY
        """,
        date_params,
    )
    if top_medicines.empty:
        st.info("No medicine sales were found for the selected date range.")
    else:
        st.bar_chart(top_medicines.set_index("MEDICINE_NAME")["UNITS_SOLD"])
        st.dataframe(top_medicines, use_container_width=True, hide_index=True)

    st.subheader("Recent sale details")
    recent = query_df(
        """
        SELECT SALE_ID, SALE_DATE, CUSTOMER_NAME, CASHIER_NAME,
               MEDICINE_NAME, QUANTITY, UNIT_PRICE, LINE_TOTAL,
               PAYMENT_METHOD, PAYMENT_STATUS
        FROM CHANCE_ADMIN.VW_SALES_REPORT
        WHERE SALE_DATE >= :start_date
          AND SALE_DATE < :end_date
        ORDER BY SALE_DATE DESC, SALE_ID DESC
        FETCH FIRST 100 ROWS ONLY
        """,
        date_params,
    )
    st.dataframe(recent, use_container_width=True, hide_index=True)

    st.caption(
        "Read-only dashboard: no INSERT, UPDATE, DELETE, payment, restocking, or audit-log "
        "actions are exposed. All displayed results are retrieved from the connected Oracle PDB."
    )

except oracledb.Error as exc:
    st.error(
        "Oracle connection or query failed. Confirm the PDB is open, the dashboard account "
        "has the documented SELECT privileges, and the local environment variables are set."
    )
    st.code(str(exc))
except Exception as exc:
    st.error(str(exc))
