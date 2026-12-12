# Pharmacy Management System

## Project Overview

The **Pharmacy Management System** is a database project designed to manage pharmacy operations, including medicine sales, inventory control, customer information, supplier records, and payments.

The system aims to improve the accuracy and efficiency of pharmacy operations by organizing information in a structured database.

---

# Phase I – Business Process Modeling

## 1. Business Process Explanation

The Pharmacy Management System manages the process of selling medicines and controlling inventory.

The process begins when a customer requests medicine. The pharmacist verifies the prescription, where required, and checks medicine availability. The cashier calculates the total cost and sends a payment request to the bank.

The bank processes the payment and sends confirmation to the pharmacy. If the payment is successful, the cashier issues a receipt, and the pharmacist provides the medicine to the customer.

Meanwhile, the stock manager monitors inventory levels and expiry dates. When stock is low, the stock manager requests replenishment from suppliers.

## 2. Business Process Actors

The process involves the following actors:

| Actor | Responsibility |
|---|---|
| Customer | Requests and purchases medicine and makes payment. |
| Pharmacist | Verifies prescriptions where required, checks medicine availability, and provides medicine. |
| Cashier | Calculates costs, processes payments, and issues receipts. |
| Bank / Payment System | Processes electronic payments and sends payment confirmation. |
| Stock Manager | Monitors stock levels and expiry dates. |
| Supplier | Supplies medicines when replenishment is required. |

## 3. Modeling Tool

The business process was designed using **Lucidchart**. A swimlane-based process diagram was used to show the activities, responsibilities, decisions, and interactions between the different actors.

## 4. Business Process Diagram

[View the Pharmacy Management System BPMN Diagram](https://lucid.app/lucidchart/aef4b385-84f8-42f5-95aa-d7b96af15c2a/edit?viewport_loc=-510%2C-3093%2C1765%2C859%2C0_0&invitationId=inv_3cd323df-fc41-43ce-bddb-dc41315d385e)

## 5. Supporting Reference

The following source supports the explanation of pharmacy management systems:

[Moana Digital Health – Pharmacy Management System](https://www.moanadigitalhealth.com/glossary/pharmacy-management-system/)

---

## Project Repository

The source code, documentation, and project files are maintained in this GitHub repository:

[Pharmacy Management System – GitHub Repository](https://github.com/Uchance/Pharmacy_Management_System_Chance_29778)

---

*This README will be updated as the project progresses through the remaining phases.*


Running the database:
1. Connect with `sqlplus CHANCE_ADMIN@//localhost:1521/TUE_29778_CHANCE_PHARM_DB`.
2. Enter the password when SQL*Plus prompts you. Never store passwords in this repository.
