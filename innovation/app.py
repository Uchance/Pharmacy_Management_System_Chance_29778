"""
Name: Uwamahoro Chance
Student ID: 29778
Group: TUE
Project: Pharmacy Management System
Phase: VII - Interactive Oracle-connected management interface

Data-entry actions call controlled PL/SQL packages. The application does not
receive direct INSERT/UPDATE/DELETE privileges. Oracle constraints and triggers
remain authoritative and may reject restricted operations.
"""
from __future__ import annotations

import os
from datetime import date, datetime, time, timedelta
from typing import Any

import oracledb
import pandas as pd
import streamlit as st

PDB_DSN_DEFAULT = "localhost:1521/TUE_29778_CHANCE_PHARM_DB"
EXPECTED_PDB = "TUE_29778_CHANCE_PHARM_DB"

st.set_page_config(page_title="Pharmacy Management System", page_icon="💊", layout="wide")
st.title("💊 Pharmacy Management Dashboard")
st.caption("Manage pharmacy records through controlled Oracle PL/SQL operations.")

def get_connection():
    user = os.getenv("PHARMACY_DB_USER", "PHARM_DASHBOARD")
    password = os.getenv("PHARMACY_DB_PASSWORD")
    dsn = os.getenv("PHARMACY_DB_DSN", PDB_DSN_DEFAULT)
    if not password:
        raise RuntimeError("Set PHARMACY_DB_PASSWORD in your local environment before starting.")
    conn = oracledb.connect(user=user, password=password, dsn=dsn)
    with conn.cursor() as cur:
        cur.execute("SELECT SYS_CONTEXT('USERENV','CON_NAME') FROM DUAL")
        pdb = cur.fetchone()[0]
    if pdb != EXPECTED_PDB:
        conn.close()
        raise RuntimeError(f"Wrong PDB: {pdb}. Expected {EXPECTED_PDB}; operation cancelled.")
    return conn

def query_df(sql: str, params: dict[str, Any] | None = None) -> pd.DataFrame:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params or {})
            cols = [d[0] for d in cur.description or []]
            return pd.DataFrame(cur.fetchall(), columns=cols)

def call_plsql(name: str, args: list[Any], out_positions: dict[int, Any] | None = None):
    with get_connection() as conn:
        with conn.cursor() as cur:
            values = list(args)
            vars_by_pos = {}
            for pos, typ in (out_positions or {}).items():
                values[pos] = cur.var(typ)
                vars_by_pos[pos] = values[pos]
            cur.callproc(name, values)
            result = {pos: var.getvalue() for pos, var in vars_by_pos.items()}
        conn.commit()
        return result

def show_error(exc: Exception):
    st.error("Oracle rejected the operation. No success is reported; review the database message below.")
    st.code(str(exc))

def load_options(sql: str, label_col: str, id_col: str):
    frame = query_df(sql)
    if frame.empty:
        return {}, frame
    return {f"{row[label_col]} (ID {row[id_col]})": int(row[id_col]) for _, row in frame.iterrows()}, frame

def add_supplier():
    st.subheader("Add supplier")
    with st.form("supplier_form", clear_on_submit=True):
        name=st.text_input("Supplier name")
        phone=st.text_input("Phone")
        email=st.text_input("Email")
        address=st.text_input("Address")
        submitted=st.form_submit_button("Save supplier", type="primary")
    if submitted:
        try:
            r=call_plsql("CHANCE_ADMIN.PKG_DASHBOARD_ENTRY.ADD_SUPPLIER",[name,phone,email,address,None],{4:oracledb.DB_TYPE_NUMBER})
            st.success(f"Supplier saved. Supplier ID: {r[4]}")
        except Exception as e: show_error(e)

def add_medicine():
    st.subheader("Add medicine")
    try:
        suppliers,_=load_options("SELECT SUPPLIER_ID,SUPPLIER_NAME FROM CHANCE_ADMIN.SUPPLIER ORDER BY SUPPLIER_NAME","SUPPLIER_NAME","SUPPLIER_ID")
    except Exception as e:
        show_error(e); return
    if not suppliers:
        st.info("Add a supplier before adding a medicine."); return
    with st.form("medicine_form", clear_on_submit=True):
        supplier=st.selectbox("Supplier",list(suppliers))
        barcode=st.text_input("Barcode")
        name=st.text_input("Medicine name")
        price=st.number_input("Unit price",min_value=0.01,value=0.01,step=0.01,format="%.2f")
        has_expiry=st.checkbox("Enter an expiry date")
        expiry=st.date_input("Expiry date",value=date.today()) if has_expiry else None
        submitted=st.form_submit_button("Save medicine",type="primary")
    if submitted:
        try:
            expiry_value=datetime.combine(expiry,time.min) if expiry else None
            r=call_plsql("CHANCE_ADMIN.PKG_DASHBOARD_ENTRY.ADD_MEDICINE",[suppliers[supplier],barcode,name,price,expiry_value,None],{5:oracledb.DB_TYPE_NUMBER})
            st.success(f"Medicine saved with stock 0. Medicine ID: {r[5]}. Use Inventory to record received stock.")
        except Exception as e: show_error(e)

def add_customer():
    st.subheader("Add customer")
    with st.form("customer_form",clear_on_submit=True):
        name=st.text_input("Customer name"); phone=st.text_input("Phone"); email=st.text_input("Email")
        submitted=st.form_submit_button("Save customer",type="primary")
    if submitted:
        try:
            r=call_plsql("CHANCE_ADMIN.PKG_DASHBOARD_ENTRY.ADD_CUSTOMER",[name,phone,email,None],{3:oracledb.DB_TYPE_NUMBER})
            st.success(f"Customer saved. Customer ID: {r[3]}")
        except Exception as e: show_error(e)

def add_cashier():
    st.subheader("Add cashier")
    st.warning("Oracle's cashier trigger remains active and may deny this operation on restricted days.")
    with st.form("cashier_form",clear_on_submit=True):
        name=st.text_input("Cashier name"); phone=st.text_input("Phone")
        submitted=st.form_submit_button("Save cashier",type="primary")
    if submitted:
        try:
            r=call_plsql("CHANCE_ADMIN.PKG_DASHBOARD_ENTRY.ADD_CASHIER",[name,phone,None],{2:oracledb.DB_TYPE_NUMBER})
            st.success(f"Cashier saved. Cashier ID: {r[2]}")
        except Exception as e: show_error(e)

def add_sale():
    st.subheader("Create sale (also creates its first sale-detail row)")
    try:
        customers,_=load_options("SELECT CUSTOMER_ID,CUSTOMER_NAME FROM CHANCE_ADMIN.CUSTOMER ORDER BY CUSTOMER_NAME","CUSTOMER_NAME","CUSTOMER_ID")
        cashiers,_=load_options("SELECT CASHIER_ID,CASHIER_NAME FROM CHANCE_ADMIN.CASHIER ORDER BY CASHIER_NAME","CASHIER_NAME","CASHIER_ID")
        medicines,_=load_options("SELECT MEDICINE_ID,MEDICINE_NAME FROM CHANCE_ADMIN.MEDICINE WHERE QUANTITY_IN_STOCK > 0 ORDER BY MEDICINE_NAME","MEDICINE_NAME","MEDICINE_ID")
    except Exception as e: show_error(e); return
    if not cashiers or not medicines:
        st.info("At least one cashier and one in-stock medicine are required."); return
    with st.form("sale_form",clear_on_submit=True):
        customer_label=st.selectbox("Customer (optional)",["Walk-in / no customer"]+list(customers))
        cashier_label=st.selectbox("Cashier",list(cashiers))
        medicine_label=st.selectbox("First medicine",list(medicines))
        quantity=st.number_input("Quantity",min_value=1,step=1)
        submitted=st.form_submit_button("Create sale",type="primary")
    if submitted:
        try:
            customer_id=None if customer_label=="Walk-in / no customer" else customers[customer_label]
            r=call_plsql("CHANCE_ADMIN.PKG_SALES.CREATE_SALE",[customer_id,cashiers[cashier_label],medicines[medicine_label],int(quantity),None],{4:oracledb.DB_TYPE_NUMBER})
            st.success(f"Sale and first detail saved. Sale ID: {r[4]}")
        except Exception as e: show_error(e)

def add_sale_detail():
    st.subheader("Add medicine to an existing sale")
    try:
        sales,_=load_options("SELECT SALE_ID, 'Sale '||SALE_ID AS SALE_LABEL FROM CHANCE_ADMIN.SALES ORDER BY SALE_ID DESC","SALE_LABEL","SALE_ID")
        medicines,_=load_options("SELECT MEDICINE_ID,MEDICINE_NAME FROM CHANCE_ADMIN.MEDICINE WHERE QUANTITY_IN_STOCK > 0 ORDER BY MEDICINE_NAME","MEDICINE_NAME","MEDICINE_ID")
    except Exception as e: show_error(e); return
    if not sales or not medicines:
        st.info("An existing sale and an in-stock medicine are required."); return
    with st.form("detail_form",clear_on_submit=True):
        sale=st.selectbox("Sale",list(sales)); medicine=st.selectbox("Medicine",list(medicines))
        qty=st.number_input("Quantity",min_value=1,step=1)
        submitted=st.form_submit_button("Add sale detail",type="primary")
    if submitted:
        try:
            call_plsql("CHANCE_ADMIN.PKG_SALES.ADD_SALE_DETAIL",[sales[sale],medicines[medicine],int(qty)])
            st.success("Sale detail saved. Oracle updated the sale total and medicine stock.")
        except Exception as e: show_error(e)

def add_payment():
    st.subheader("Record payment for a sale")
    try:
        sales,_=load_options("""SELECT S.SALE_ID, 'Sale '||S.SALE_ID||' — '||TO_CHAR(S.TOTAL_AMOUNT,'FM999G999G990D00') AS SALE_LABEL
                               FROM CHANCE_ADMIN.SALES S
                               WHERE NOT EXISTS (SELECT 1 FROM CHANCE_ADMIN.PAYMENT P WHERE P.SALE_ID=S.SALE_ID)
                               ORDER BY S.SALE_ID DESC""","SALE_LABEL","SALE_ID")
    except Exception as e: show_error(e); return
    if not sales:
        st.info("No unpaid sale records are available."); return
    with st.form("payment_form",clear_on_submit=True):
        sale=st.selectbox("Sale",list(sales))
        method=st.selectbox("Payment method",["CASH","BANK_TRANSFER","MOBILE_MONEY"])
        ref=st.text_input("Transaction reference (optional)")
        submitted=st.form_submit_button("Record payment",type="primary")
    if submitted:
        try:
            r=call_plsql("CHANCE_ADMIN.PKG_SALES.RECORD_PAYMENT",[sales[sale],method,ref or None,None],{3:oracledb.DB_TYPE_NUMBER})
            st.success(f"Payment recorded. Payment ID: {r[3]}")
        except Exception as e: show_error(e)

def restock_medicine():
    st.subheader("Receive medicine stock")
    try:
        medicines,_=load_options("SELECT MEDICINE_ID,MEDICINE_NAME FROM CHANCE_ADMIN.MEDICINE ORDER BY MEDICINE_NAME","MEDICINE_NAME","MEDICINE_ID")
    except Exception as e: show_error(e); return
    if not medicines: st.info("Add a medicine first."); return
    with st.form("restock_form",clear_on_submit=True):
        medicine=st.selectbox("Medicine",list(medicines))
        qty=st.number_input("Quantity received",min_value=1,step=1)
        submitted=st.form_submit_button("Update stock",type="primary")
    if submitted:
        try:
            r=call_plsql("CHANCE_ADMIN.PKG_SALES.RESTOCK_MEDICINE",[medicines[medicine],int(qty),None],{2:oracledb.DB_TYPE_NUMBER})
            st.success(f"Stock updated. New quantity: {r[2]}")
        except Exception as e: show_error(e)

def main():
    try:
        info=query_df("""SELECT SYS_CONTEXT('USERENV','DB_NAME') DATABASE_NAME,
                                SYS_CONTEXT('USERENV','CON_NAME') PDB_NAME,
                                SYS_CONTEXT('USERENV','SESSION_USER') SESSION_USER FROM DUAL""").iloc[0]
        st.success(f"Connected to {info['PDB_NAME']} as {info['SESSION_USER']} (database {info['DATABASE_NAME']}).")
        if info["PDB_NAME"] != EXPECTED_PDB:
            st.error("Unexpected PDB. All operations stopped."); st.stop()
    except Exception as e:
        show_error(e); st.stop()

    page=st.sidebar.radio("System modules",[
        "Overview","Add Records","Inventory","Sales & Payments","Cashier Operations","Browse Tables"
    ])
    if page=="Overview":
        today=date.today()
        start=st.sidebar.date_input("Report from",today-timedelta(days=30),key="overview_start")
        end=st.sidebar.date_input("Report to",today,key="overview_end")
        if start>end: st.error("Start date must not be after end date."); return
        params={"start_date":datetime.combine(start,time.min),"end_date":datetime.combine(end+timedelta(days=1),time.min)}
        totals=query_df("""SELECT COUNT(*) SALES_COUNT,NVL(SUM(TOTAL_AMOUNT),0) REVENUE,
                                  NVL(AVG(TOTAL_AMOUNT),0) AVERAGE_SALE
                           FROM CHANCE_ADMIN.SALES WHERE SALE_DATE>=:start_date AND SALE_DATE<:end_date""",params).iloc[0]
        stock_count=int(query_df("SELECT COUNT(*) N FROM CHANCE_ADMIN.MEDICINE").iloc[0]["N"])
        low=int(query_df("SELECT COUNT(*) N FROM CHANCE_ADMIN.MEDICINE WHERE QUANTITY_IN_STOCK<=10").iloc[0]["N"])
        a,b,c,d=st.columns(4); a.metric("Sales",int(totals["SALES_COUNT"])); b.metric("Revenue",f"{float(totals['REVENUE']):,.2f}"); c.metric("Medicines",stock_count); d.metric("Low-stock items",low)
        trend=query_df("""SELECT TRUNC(SALE_DATE) SALE_DAY,SUM(TOTAL_AMOUNT) REVENUE
                          FROM CHANCE_ADMIN.SALES WHERE SALE_DATE>=:start_date AND SALE_DATE<:end_date
                          GROUP BY TRUNC(SALE_DATE) ORDER BY SALE_DAY""",params)
        if not trend.empty:
            trend["SALE_DAY"]=pd.to_datetime(trend["SALE_DAY"])
            st.subheader("Sales trend"); st.line_chart(trend.set_index("SALE_DAY")["REVENUE"])
        st.subheader("Recent sales")
        st.dataframe(query_df("""SELECT SALE_ID,SALE_DATE,CUSTOMER_ID,CASHIER_ID,TOTAL_AMOUNT
                                  FROM CHANCE_ADMIN.SALES ORDER BY SALE_DATE DESC FETCH FIRST 30 ROWS ONLY"""),
                     use_container_width=True,hide_index=True)

    elif page=="Add Records":
        entity=st.selectbox("Select table to add a record",[
            "SUPPLIER","MEDICINE","CUSTOMER","CASHIER","SALES","SALE_DETAILS","PAYMENT"
        ])
        st.caption("Identity columns are generated by Oracle. Sales, details and payments are created through PKG_SALES.")
        if entity=="SUPPLIER": add_supplier()
        elif entity=="MEDICINE": add_medicine()
        elif entity=="CUSTOMER": add_customer()
        elif entity=="CASHIER": add_cashier()
        elif entity=="SALES": add_sale()
        elif entity=="SALE_DETAILS": add_sale_detail()
        else: add_payment()

    elif page=="Inventory":
        restock_medicine()
        st.divider()
        st.subheader("Current inventory")
        st.dataframe(query_df("""SELECT MEDICINE_ID,MEDICINE_NAME,SUPPLIER_ID,BARCODE,UNIT_PRICE,
                                         QUANTITY_IN_STOCK,EXPIRY_DATE
                                  FROM CHANCE_ADMIN.MEDICINE ORDER BY MEDICINE_NAME"""),
                     use_container_width=True,hide_index=True)

    elif page=="Sales & Payments":
        st.subheader("Sales and payment records")
        st.dataframe(query_df("""SELECT S.SALE_ID,S.SALE_DATE,S.CUSTOMER_ID,S.CASHIER_ID,S.TOTAL_AMOUNT,
                                         P.PAYMENT_METHOD,P.PAYMENT_STATUS,P.AMOUNT
                                  FROM CHANCE_ADMIN.SALES S LEFT JOIN CHANCE_ADMIN.PAYMENT P ON P.SALE_ID=S.SALE_ID
                                  ORDER BY S.SALE_DATE DESC FETCH FIRST 100 ROWS ONLY"""),
                     use_container_width=True,hide_index=True)
        st.subheader("Sale details")
        st.dataframe(query_df("""SELECT SALE_DETAIL_ID,SALE_ID,MEDICINE_ID,QUANTITY,UNIT_PRICE
                                  FROM CHANCE_ADMIN.SALE_DETAILS ORDER BY SALE_DETAIL_ID DESC FETCH FIRST 100 ROWS ONLY"""),
                     use_container_width=True,hide_index=True)

    elif page=="Cashier Operations":
        st.subheader("Cashier records")
        st.dataframe(query_df("SELECT CASHIER_ID,CASHIER_NAME,PHONE FROM CHANCE_ADMIN.CASHIER ORDER BY CASHIER_NAME"),
                     use_container_width=True,hide_index=True)
        st.caption("Cashier insert operations are subject to TRG_CASHIER_BEFORE_DML and its audit rules.")

    elif page=="Browse Tables":
        table=st.selectbox("Choose a table",["SUPPLIER","MEDICINE","CUSTOMER","CASHIER","SALES","SALE_DETAILS","PAYMENT"])
        # Identifiers are selected only from this fixed allow-list; values are never interpolated.
        allowed={
            "SUPPLIER":"SELECT SUPPLIER_ID,SUPPLIER_NAME,PHONE,EMAIL,ADDRESS FROM CHANCE_ADMIN.SUPPLIER ORDER BY SUPPLIER_ID DESC",
            "MEDICINE":"SELECT MEDICINE_ID,SUPPLIER_ID,BARCODE,MEDICINE_NAME,UNIT_PRICE,QUANTITY_IN_STOCK,EXPIRY_DATE FROM CHANCE_ADMIN.MEDICINE ORDER BY MEDICINE_ID DESC",
            "CUSTOMER":"SELECT CUSTOMER_ID,CUSTOMER_NAME,PHONE,EMAIL FROM CHANCE_ADMIN.CUSTOMER ORDER BY CUSTOMER_ID DESC",
            "CASHIER":"SELECT CASHIER_ID,CASHIER_NAME,PHONE FROM CHANCE_ADMIN.CASHIER ORDER BY CASHIER_ID DESC",
            "SALES":"SELECT SALE_ID,CUSTOMER_ID,CASHIER_ID,SALE_DATE,TOTAL_AMOUNT FROM CHANCE_ADMIN.SALES ORDER BY SALE_ID DESC",
            "SALE_DETAILS":"SELECT SALE_DETAIL_ID,SALE_ID,MEDICINE_ID,QUANTITY,UNIT_PRICE FROM CHANCE_ADMIN.SALE_DETAILS ORDER BY SALE_DETAIL_ID DESC",
            "PAYMENT":"SELECT PAYMENT_ID,SALE_ID,PAYMENT_METHOD,PAYMENT_DATE,TRANSACTION_REF,AMOUNT,PAYMENT_STATUS FROM CHANCE_ADMIN.PAYMENT ORDER BY PAYMENT_ID DESC",
        }
        st.dataframe(query_df(allowed[table]),use_container_width=True,hide_index=True)

if __name__=="__main__":
    try:
        main()
    except oracledb.Error as exc:
        show_error(exc)
    except Exception as exc:
        st.error(str(exc))
