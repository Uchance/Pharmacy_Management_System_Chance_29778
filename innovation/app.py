"""
Name: Uwamahoro Chance
Student ID: 29778
Group: TUE
Project: Pharmacy Management System
Phase: VII - Interactive Oracle CRUD Interface

Streamlit interface for adding and viewing records in all seven project tables.
Master records use a restricted definer-rights PL/SQL package. Sales, sale details,
and payments are delegated to the existing PKG_SALES routines so database rules
and triggers remain authoritative. No direct DML is granted to PHARM_DASHBOARD.
"""

from __future__ import annotations

import os
from datetime import date, datetime, time, timedelta
from typing import Any

import oracledb
import pandas as pd
import streamlit as st

PDB_DSN_DEFAULT = "localhost:1521/TUE_29778_CHANCE_PHARM_DB"
OWNER = "CHANCE_ADMIN"
ENTRY_PACKAGE = f"{OWNER}.PKG_DASHBOARD_ENTRY"

st.set_page_config(page_title="Pharmacy Management System", page_icon="💊", layout="wide")
st.title("💊 Pharmacy Management Dashboard")
st.caption("Oracle-connected pharmacy management interface | Add and view records across all seven tables.")

def get_connection() -> oracledb.Connection:
    user = os.getenv("PHARMACY_DB_USER", "PHARM_DASHBOARD")
    password = os.getenv("PHARMACY_DB_PASSWORD")
    dsn = os.getenv("PHARMACY_DB_DSN", PDB_DSN_DEFAULT)
    if not password:
        raise RuntimeError("Set PHARMACY_DB_PASSWORD in your local environment before starting the app.")
    return oracledb.connect(user=user, password=password, dsn=dsn)

def query_df(sql: str, params: dict[str, Any] | None = None) -> pd.DataFrame:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(sql, params or {})
            columns = [col[0] for col in (cursor.description or [])]
            rows = cursor.fetchall()
    return pd.DataFrame(rows, columns=columns)

def run_procedure(name: str, values: list[Any], out_positions: dict[int, Any] | None = None) -> list[Any]:
    """Call only the approved PL/SQL entry package and commit on success."""
    with get_connection() as connection:
        with connection.cursor() as cursor:
            args = list(values)
            for position, variable in (out_positions or {}).items():
                args[position] = cursor.var(variable)
            cursor.callproc(f"{ENTRY_PACKAGE}.{name}", args)
            for position in (out_positions or {}):
                args[position] = args[position].getvalue()
        connection.commit()
    return args

def perform_action(label: str, procedure: str, values: list[Any], out_positions: dict[int, Any] | None = None) -> None:
    try:
        result = run_procedure(procedure, values, out_positions)
        st.success(f"{label} saved successfully.")
        if out_positions:
            returned = [result[pos] for pos in out_positions]
            st.info("Generated ID: " + ", ".join(str(value) for value in returned))
        st.rerun()
    except oracledb.Error as exc:
        st.error(f"{label} was not saved. Oracle rejected the operation:")
        st.code(str(exc))
    except Exception as exc:
        st.error(f"{label} was not saved: {exc}")

def show_table(sql: str, empty_message: str = "No records found yet.") -> None:
    try:
        data = query_df(sql)
        if data.empty:
            st.info(empty_message)
        else:
            st.dataframe(data, use_container_width=True, hide_index=True)
            st.caption(f"{len(data):,} record(s)")
    except oracledb.Error as exc:
        st.error("Could not retrieve records. Check the dashboard SELECT grants.")
        st.code(str(exc))

def money(value: Any) -> str:
    try:
        return f"{float(value or 0):,.2f}"
    except (TypeError, ValueError):
        return "0.00"

def get_options(sql: str, id_column: str, label_column: str) -> tuple[list[int], dict[int, str]]:
    data = query_df(sql)
    labels = {int(row[id_column]): str(row[label_column]) for _, row in data.iterrows()}
    return list(labels.keys()), labels

try:
    info = query_df("""
        SELECT SYS_CONTEXT('USERENV','DB_NAME') AS DATABASE_NAME,
               SYS_CONTEXT('USERENV','CON_NAME') AS PDB_NAME,
               SYS_CONTEXT('USERENV','SESSION_USER') AS SESSION_USER
        FROM DUAL
    """).iloc[0]
    if info["PDB_NAME"] != "TUE_29778_CHANCE_PHARM_DB":
        st.error("Wrong database PDB. Expected TUE_29778_CHANCE_PHARM_DB; no data-entry actions are available.")
        st.stop()
    st.success(f"Connected to {info['PDB_NAME']} as {info['SESSION_USER']} ({info['DATABASE_NAME']}).")
except oracledb.Error as exc:
    st.error("Unable to connect to the project Oracle PDB. Check the PDB, account, password, and grants.")
    st.code(str(exc))
    st.stop()

with st.sidebar:
    st.header("System navigation")
    page = st.radio(
        "Choose a module",
        ["Overview", "Suppliers", "Medicines", "Customers", "Cashiers", "Sales", "Sale Details", "Payments"],
    )
    st.divider()
    st.caption("Database: Oracle 21c XE")
    st.caption("PDB: TUE_29778_CHANCE_PHARM_DB")
    st.caption("Writes are performed through approved PL/SQL procedures.")

if page == "Overview":
    st.subheader("System overview")
    a, b, c, d = st.columns(4)
    try:
        sales = query_df("SELECT COUNT(*) AS N, NVL(SUM(TOTAL_AMOUNT),0) AS REVENUE FROM CHANCE_ADMIN.SALES").iloc[0]
        a.metric("Sales", f"{int(sales['N']):,}")
        b.metric("Total revenue", money(sales["REVENUE"]))
        c.metric("Medicines", f"{int(query_df('SELECT COUNT(*) AS N FROM CHANCE_ADMIN.MEDICINE').iloc[0]['N']):,}")
        d.metric("Low-stock medicines", f"{int(query_df('SELECT COUNT(*) AS N FROM CHANCE_ADMIN.MEDICINE WHERE QUANTITY_IN_STOCK <= 10').iloc[0]['N']):,}")
        st.subheader("Recent sales")
        show_table("""
            SELECT SALE_ID, SALE_DATE, CUSTOMER_ID, CASHIER_ID, TOTAL_AMOUNT
            FROM CHANCE_ADMIN.SALES ORDER BY SALE_DATE DESC, SALE_ID DESC
            FETCH FIRST 20 ROWS ONLY
        """)
    except oracledb.Error as exc:
        st.error("Overview query failed.")
        st.code(str(exc))

elif page == "Suppliers":
    st.subheader("Suppliers")
    with st.expander("＋ Add supplier", expanded=True):
        with st.form("add_supplier_form", clear_on_submit=True):
            name = st.text_input("Supplier name")
            phone = st.text_input("Phone")
            email = st.text_input("Email")
            address = st.text_input("Address")
            submitted = st.form_submit_button("Save supplier", type="primary")
        if submitted:
            if not all([name.strip(), phone.strip(), email.strip(), address.strip()]):
                st.warning("Complete all supplier fields.")
            else:
                perform_action("Supplier", "ADD_SUPPLIER", [name.strip(), phone.strip(), email.strip(), address.strip()])
    st.subheader("Supplier records")
    show_table("SELECT SUPPLIER_ID, SUPPLIER_NAME, PHONE, EMAIL, ADDRESS FROM CHANCE_ADMIN.SUPPLIER ORDER BY SUPPLIER_ID DESC")

elif page == "Medicines":
    st.subheader("Medicines")
    with st.expander("＋ Add medicine", expanded=True):
        try:
            supplier_ids, supplier_labels = get_options(
                "SELECT SUPPLIER_ID, SUPPLIER_NAME FROM CHANCE_ADMIN.SUPPLIER ORDER BY SUPPLIER_NAME",
                "SUPPLIER_ID", "SUPPLIER_NAME"
            )
            if not supplier_ids:
                st.warning("Add a supplier before adding a medicine.")
            else:
                with st.form("add_medicine_form", clear_on_submit=True):
                    supplier_id = st.selectbox("Supplier", supplier_ids, format_func=lambda x: f"{x} — {supplier_labels[x]}")
                    barcode = st.text_input("Barcode")
                    name = st.text_input("Medicine name")
                    price = st.number_input("Unit price", min_value=0.01, step=0.01, format="%.2f")
                    quantity = st.number_input("Quantity in stock", min_value=0, step=1)
                    has_expiry = st.checkbox("Enter expiry date")
                    expiry = st.date_input("Expiry date", value=date.today()) if has_expiry else None
                    submitted = st.form_submit_button("Save medicine", type="primary")
                if submitted:
                    if not barcode.strip() or not name.strip():
                        st.warning("Barcode and medicine name are required.")
                    else:
                        expiry_value = datetime.combine(expiry, time.min) if expiry else None
                        perform_action("Medicine", "ADD_MEDICINE", [supplier_id, barcode.strip(), name.strip(), price, int(quantity), expiry_value])
        except oracledb.Error as exc:
            st.error("Could not load suppliers for the medicine form.")
            st.code(str(exc))
    st.subheader("Medicine catalogue")
    show_table("""
        SELECT MEDICINE_ID, SUPPLIER_ID, BARCODE, MEDICINE_NAME, UNIT_PRICE,
               QUANTITY_IN_STOCK, EXPIRY_DATE
        FROM CHANCE_ADMIN.MEDICINE ORDER BY MEDICINE_ID DESC
    """)

elif page == "Customers":
    st.subheader("Customers")
    with st.expander("＋ Add customer", expanded=True):
        with st.form("add_customer_form", clear_on_submit=True):
            name = st.text_input("Customer name")
            phone = st.text_input("Phone")
            email = st.text_input("Email")
            submitted = st.form_submit_button("Save customer", type="primary")
        if submitted:
            if not all([name.strip(), phone.strip(), email.strip()]):
                st.warning("Complete all customer fields.")
            else:
                perform_action("Customer", "ADD_CUSTOMER", [name.strip(), phone.strip(), email.strip()])
    st.subheader("Customer records")
    show_table("SELECT CUSTOMER_ID, CUSTOMER_NAME, PHONE, EMAIL FROM CHANCE_ADMIN.CUSTOMER ORDER BY CUSTOMER_ID DESC")

elif page == "Cashiers":
    st.subheader("Cashiers")
    st.info("Cashier creation is subject to the existing Oracle cashier trigger and its permitted-day rules.")
    with st.expander("＋ Add cashier", expanded=True):
        with st.form("add_cashier_form", clear_on_submit=True):
            name = st.text_input("Cashier name")
            phone = st.text_input("Phone")
            submitted = st.form_submit_button("Save cashier", type="primary")
        if submitted:
            if not name.strip() or not phone.strip():
                st.warning("Cashier name and phone are required.")
            else:
                perform_action("Cashier", "ADD_CASHIER", [name.strip(), phone.strip()])
    st.subheader("Cashier records")
    show_table("SELECT CASHIER_ID, CASHIER_NAME, PHONE FROM CHANCE_ADMIN.CASHIER ORDER BY CASHIER_ID DESC")

elif page == "Sales":
    st.subheader("Create a sale")
    st.caption("This form calls PKG_SALES.CREATE_SALE. Oracle validates stock, calculates the sale, and applies existing triggers.")
    try:
        customer_ids, customer_labels = get_options(
            "SELECT CUSTOMER_ID, CUSTOMER_NAME FROM CHANCE_ADMIN.CUSTOMER ORDER BY CUSTOMER_NAME",
            "CUSTOMER_ID", "CUSTOMER_NAME"
        )
        cashier_ids, cashier_labels = get_options(
            "SELECT CASHIER_ID, CASHIER_NAME FROM CHANCE_ADMIN.CASHIER ORDER BY CASHIER_NAME",
            "CASHIER_ID", "CASHIER_NAME"
        )
        medicine_ids, medicine_labels = get_options(
            "SELECT MEDICINE_ID, MEDICINE_NAME FROM CHANCE_ADMIN.MEDICINE WHERE QUANTITY_IN_STOCK > 0 ORDER BY MEDICINE_NAME",
            "MEDICINE_ID", "MEDICINE_NAME"
        )
        if not cashier_ids or not medicine_ids:
            st.warning("At least one cashier and one in-stock medicine are required before creating a sale.")
        else:
            with st.form("create_sale_form", clear_on_submit=True):
                customer_choice = st.selectbox("Customer (optional)", [None] + customer_ids, format_func=lambda x: "Walk-in customer" if x is None else f"{x} — {customer_labels[x]}")
                cashier_id = st.selectbox("Cashier", cashier_ids, format_func=lambda x: f"{x} — {cashier_labels[x]}")
                medicine_id = st.selectbox("Medicine", medicine_ids, format_func=lambda x: f"{x} — {medicine_labels[x]}")
                quantity = st.number_input("Quantity", min_value=1, step=1)
                submitted = st.form_submit_button("Create sale", type="primary")
            if submitted:
                perform_action("Sale", "CREATE_SALE", [customer_choice, cashier_id, medicine_id, int(quantity), None], {4: oracledb.NUMBER})
    except oracledb.Error as exc:
        st.error("Could not load customer, cashier, or medicine choices.")
        st.code(str(exc))
    st.subheader("Sales records")
    show_table("SELECT SALE_ID, CUSTOMER_ID, CASHIER_ID, SALE_DATE, TOTAL_AMOUNT FROM CHANCE_ADMIN.SALES ORDER BY SALE_ID DESC")

elif page == "Sale Details":
    st.subheader("Add a medicine to an existing sale")
    st.caption("This form calls PKG_SALES.ADD_SALE_DETAIL, which applies the database stock and sale rules.")
    try:
        sale_ids, sale_labels = get_options(
            "SELECT SALE_ID, 'Sale ' || SALE_ID AS SALE_LABEL FROM CHANCE_ADMIN.SALES ORDER BY SALE_ID DESC",
            "SALE_ID", "SALE_LABEL"
        )
        medicine_ids, medicine_labels = get_options(
            "SELECT MEDICINE_ID, MEDICINE_NAME FROM CHANCE_ADMIN.MEDICINE WHERE QUANTITY_IN_STOCK > 0 ORDER BY MEDICINE_NAME",
            "MEDICINE_ID", "MEDICINE_NAME"
        )
        if not sale_ids or not medicine_ids:
            st.warning("A sale and an in-stock medicine are required.")
        else:
            with st.form("add_sale_detail_form", clear_on_submit=True):
                sale_id = st.selectbox("Sale", sale_ids, format_func=lambda x: sale_labels[x])
                medicine_id = st.selectbox("Medicine", medicine_ids, format_func=lambda x: f"{x} — {medicine_labels[x]}")
                quantity = st.number_input("Quantity", min_value=1, step=1)
                submitted = st.form_submit_button("Add sale detail", type="primary")
            if submitted:
                perform_action("Sale detail", "ADD_SALE_DETAIL", [sale_id, medicine_id, int(quantity)])
    except oracledb.Error as exc:
        st.error("Could not load sales or medicine choices.")
        st.code(str(exc))
    st.subheader("Sale detail records")
    show_table("""
        SELECT SALE_DETAIL_ID, SALE_ID, MEDICINE_ID, QUANTITY, UNIT_PRICE
        FROM CHANCE_ADMIN.SALE_DETAILS ORDER BY SALE_DETAIL_ID DESC
    """)

elif page == "Payments":
    st.subheader("Record a payment")
    st.caption("This form calls PKG_SALES.RECORD_PAYMENT. Payment validation remains in Oracle PL/SQL.")
    try:
        unpaid = query_df("""
            SELECT S.SALE_ID
            FROM CHANCE_ADMIN.SALES S
            WHERE NOT EXISTS (SELECT 1 FROM CHANCE_ADMIN.PAYMENT P WHERE P.SALE_ID = S.SALE_ID)
            ORDER BY S.SALE_ID DESC
        """)
        sale_ids = [int(x) for x in unpaid["SALE_ID"].tolist()]
        if not sale_ids:
            st.info("There are no sales awaiting a payment record.")
        else:
            with st.form("record_payment_form", clear_on_submit=True):
                sale_id = st.selectbox("Sale", sale_ids)
                method = st.selectbox("Payment method", ["CASH", "BANK_TRANSFER", "MOBILE_MONEY"])
                transaction_ref = st.text_input("Transaction reference (optional)")
                submitted = st.form_submit_button("Record payment", type="primary")
            if submitted:
                perform_action("Payment", "RECORD_PAYMENT", [sale_id, method, transaction_ref.strip() or None, None], {3: oracledb.NUMBER})
    except oracledb.Error as exc:
        st.error("Could not load unpaid sales.")
        st.code(str(exc))
    st.subheader("Payment records")
    show_table("""
        SELECT PAYMENT_ID, SALE_ID, PAYMENT_METHOD, PAYMENT_DATE,
               TRANSACTION_REF, AMOUNT, PAYMENT_STATUS
        FROM CHANCE_ADMIN.PAYMENT ORDER BY PAYMENT_ID DESC
    """)

st.divider()
st.caption("This interface adds and views records. It does not expose unrestricted SQL or direct DML grants. Database constraints, PL/SQL routines, and triggers remain in force.")
