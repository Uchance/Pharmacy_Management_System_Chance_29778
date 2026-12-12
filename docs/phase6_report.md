# Phase VI Report — Advanced Programming and Auditing

**Project:** Pharmacy Management System  
**Student:** Uwamahoro Chance  
**Student ID:** 29778  
**Group:** TUE  
**Database:** Oracle Database 21c Express Edition  
**Pluggable database:** `TUE_29778_CHANCE_PHARM_DB`  
**Report date:** 12 December 2026

---

## 1. Introduction and objectives

Phase VI implements database-level controls and auditing for selected operational tables in the Pharmacy Management System. The work introduces a holiday calendar, a date-classification function, DML triggers, an autonomous audit-writing procedure, restricted employee privileges, SQL injection protection through bind variables, and SQL Trace/TKPROF performance analysis.

The policy tested is that employee INSERT, UPDATE, and DELETE statements must be rejected on weekdays and public holidays. Weekend operations are permitted. The administrator account `CHANCE_ADMIN` is exempt so that database administration and controlled testing can continue.

## 2. Database objects created

### 2.1 HOLIDAYS

The `HOLIDAYS` table stores holiday names, dates, and descriptions. `HOLIDAY_DATE` has a unique constraint to prevent duplicate dates. The date-checking function queries this table.

The holiday table is an administrator-maintained calendar. The implementation does not automatically download or verify official public-holiday dates. The tested holiday row was temporary test data and was removed after the test. Therefore, the database should not be described as containing a complete official Rwanda holiday calendar until an administrator loads and verifies those dates.

### 2.2 AUDIT_LOG

The `AUDIT_LOG` table records:
- Database username;
- Timestamp of the audit event;
- Target table;
- DML operation (INSERT, UPDATE, or DELETE);
- Result (ALLOWED or DENIED);
- Additional details explaining the result.

Check constraints restrict operation and result values to the supported categories.

### 2.3 Supporting objects

The implementation also uses:
- `FN_CHECK_RESTRICTED_DAY` to classify a supplied date as HOLIDAY, WEEKDAY, or WEEKEND;
- `FN_PHASE6_EFFECTIVE_DATE` and `PHASE6_TEST_CONTROL` to permit controlled date testing without changing the computer's system date;
- `PRC_WRITE_AUDIT_LOG` to write audit records in an autonomous transaction.

The test date in `PHASE6_TEST_CONTROL` was reset to NULL after testing, so normal execution uses the current database date.

## 3. Answers to the assignment questions

### Question 1 — How does the upcoming-month holiday function work, including month/year boundaries?

The date-classification function checks the supplied date against `HOLIDAYS` using a day range:

```sql
HOLIDAY_DATE >= TRUNC(P_CHECK_DATE)
AND HOLIDAY_DATE < TRUNC(P_CHECK_DATE) + 1
```

This range includes any time component on the same calendar date. If a matching row exists, the function returns `HOLIDAY`. Otherwise, it obtains the weekday abbreviation using an explicit English NLS setting and returns `WEEKDAY` for Monday through Friday or `WEEKEND` for Saturday and Sunday.

The function accepts a complete DATE value, including dates in a different month or year. It does not calculate the next month itself or automatically import a future holiday calendar. To enforce the upcoming-month policy, an administrator must maintain the relevant upcoming-month dates in `HOLIDAYS`. This table-based approach handles December-to-January and year transitions because Oracle DATE values include the year; it does not rely on comparing month numbers alone.

### Question 2 — Why use a compound trigger? What issue can arise with only simple triggers?

A compound trigger groups multiple timing sections for one DML statement and allows them to share state. The `TRG_SALE_DETAILS_COMPOUND` trigger uses statement-level sections to determine the operation and check the date, a row-level section to count affected rows, and an after-statement section to record a successful operation with the row count.

This avoids maintaining separate trigger-level state between independent triggers and provides one coordinated implementation for statement and row processing. A design using only simple triggers can duplicate logic and cannot share ordinary PL/SQL state across separate triggers. Row-level triggers can also encounter mutating-table restrictions if they query or modify the same table while it is being changed. The current compound trigger does not query the mutating table; the reason for using it here is shared statement/row state and coordinated auditing, not a claim that a mutating-table error was reproduced.

### Question 3 — How can a denied attempt remain in the audit log after the DML is cancelled?

The audit procedure `PRC_WRITE_AUDIT_LOG` declares:

```sql
PRAGMA AUTONOMOUS_TRANSACTION;
```

It inserts the audit record and commits independently of the employee's main transaction. The trigger writes a DENIED record before raising an application error to cancel the forbidden DML. Because the audit insert is autonomous, the later statement failure or rollback does not undo the audit record.

This behaviour was tested by writing an audit row after a savepoint and rolling the main transaction back to that savepoint. The audit row remained present.

### Question 4 — Compare TKPROF parse, execute, fetch counts and timings. What changes were made?

Two separate SQL Trace captures were formatted with TKPROF.

| Measurement | Transaction 1 | Transaction 2 |
|---|---:|---:|
| Query | SALE_DETAILS by SALE_ID = 100116 | SALE_DETAILS by SALE_DETAIL_ID BETWEEN 1 AND 20 |
| Parse calls | 1 | 1 |
| Execute calls | 1 | 1 |
| Fetch calls | 2 | 3 |
| Rows returned | 2 | 19 |
| Consistent reads | 9 | 7 |
| Physical reads | 0 | 0 |
| CPU time | 0.00 s | 0.00 s |
| Elapsed time | 0.00 s | 0.00 s |
| Access path | Index range scan | Index range scan |

Transaction 1 used the `UQ_DETAILS_SALE_MEDICINE` index with an index range scan. Transaction 2 used the `PK_SALES_DETAILS` index with an index range scan.

Both statements were parsed and executed once. Transaction 2 returned more rows and therefore required one additional fetch call. Both had zero physical reads, and the reported CPU and elapsed times rounded to 0.00 seconds. Transaction 2 showed fewer consistent reads in this capture (7 compared with 9), but this small difference should not be treated as proof that it is generally faster. The existing indexes provided suitable access paths, so no additional index was justified by these two small test captures. A larger, repeatable workload would be needed for stronger performance conclusions.

### Question 5 — Explain access control: who can do what, and how is it enforced?

The administrator `CHANCE_ADMIN` owns the database objects and has administrative privileges. The employee database account `PHARM_EMP` has `CREATE SESSION` and object-level SELECT, INSERT, UPDATE, and DELETE privileges on the protected operational tables `CASHIER` and `SALE_DETAILS`. It has no DBA role and no grant option on those object privileges.

The employee account was not granted direct access to `AUDIT_LOG`, `HOLIDAYS`, or `PHASE6_TEST_CONTROL`. Direct SELECT attempts against all three objects returned ORA-00942. The triggers obtain the acting database identity through `SYS_CONTEXT('USERENV','SESSION_USER')`; employees cannot bypass the policy by supplying a different username to the trigger.

The simple trigger pair protects `CASHIER`, and the compound trigger protects `SALE_DETAILS`. **Scope limitation:** the current trigger implementation does not yet apply the weekday/holiday rule to every operational table in the schema. If the requirement is intended to cover all employee DML across the whole database, equivalent controls must also be implemented and tested on the remaining employee-writable tables (for example, CUSTOMER, MEDICINE, PAYMENT, and SALES, where applicable). The current verified coverage must therefore be described as CASHIER and SALE_DETAILS, not as universal protection of every table.

### Question 6 — Where could SQL injection occur, how was it tested, and how is it prevented?

SQL injection can occur when an application constructs SQL statements by concatenating untrusted text into a SQL command, such as a search condition. An attacker may then change the meaning of the command by supplying SQL syntax as input.

The search test used a bind variable:

```sql
VARIABLE v_search VARCHAR2(100);

EXEC :v_search := 'Cashier 01';

SELECT CASHIER_ID, CASHIER_NAME
FROM CASHIER
WHERE CASHIER_NAME = :v_search;
```

The normal value returned the matching cashier record. The test then supplied the string `' OR '1'='1` as the bind value. The same query returned no rows; the supplied text was treated as a value rather than executable SQL.

Prevention includes using bind variables, avoiding dynamic SQL concatenation with untrusted input, validating input types and lengths, and applying least-privilege database accounts. Bind variables protect values; if dynamic SQL must include identifiers such as table or column names, those identifiers should be selected from a strict allow-list and validated separately.

### Question 7 — How were weekend, holiday, and weekday restrictions tested?

The date-checking function was tested with known dates and a temporary holiday entry:
- 12 December 2026 (Saturday): returned WEEKEND;
- 13 December 2026 (Sunday): returned WEEKEND;
- 14 December 2026 (Monday): returned WEEKDAY when not marked as a holiday;
- 15 December 2026 (Tuesday): returned WEEKDAY when not marked as a holiday;
- 15 December 2026 after inserting a temporary test holiday: returned HOLIDAY;
- A NULL date raised the expected application error ORA-20100.

The DML tests then used the test-date override:
- An employee INSERT on the simulated Monday was rejected with ORA-20110 and recorded as DENIED;
- An employee INSERT on the simulated holiday was rejected with ORA-20110 and recorded as DENIED;
- An employee UPDATE on the simulated Monday against SALE_DETAILS was rejected with ORA-20120 and recorded as DENIED;
- An employee UPDATE on Saturday 12 December 2026 against SALE_DETAILS succeeded and was recorded as ALLOWED.

The temporary holiday row was deleted and the test date was reset to NULL after testing. The audit timestamp records the actual event timestamp, while the test-date override controls the date used for the policy decision.

### Question 8 — What worked, what was difficult, and what could be improved?

**What worked:** The date-classification function, simple and compound triggers, autonomous audit procedure, employee privilege restrictions, bind-variable test, and SQL Trace/TKPROF workflow were implemented and tested. Denied operations remained visible in the audit log after the triggering DML failed. The employee could not directly query the audit, holiday, or test-control tables.

**Difficulties:** Testing weekday and holiday rules on a weekend required a controlled date override. Oracle privileges and schema ownership also required careful testing to ensure the employee could perform only the intended operations. TKPROF timings rounded to zero for these short queries, limiting timing comparisons.

**Improvements:** Load and verify an authoritative holiday calendar for each upcoming month; extend and test the trigger policy across every table that employees are allowed to modify; remove or tightly isolate the test-date override in production; consider a dedicated audit-owner schema and restricted audit maintenance; and repeat performance tests with a larger, representative workload and multiple runs.

## 4. Test evidence summary

The following audit rows were observed when querying `AUDIT_LOG` as `CHANCE_ADMIN`:

| Audit ID | Database user | Table | Operation | Result |
|---:|---|---|---|---|
| 2 | CHANCE_ADMIN | ROLLBACK_TEST | UPDATE | DENIED |
| 9 | PHARM_EMP | CASHIER | INSERT | DENIED |
| 11 | PHARM_EMP | CASHIER | INSERT | DENIED |
| 12 | PHARM_EMP | SALE_DETAILS | UPDATE | DENIED |
| 13 | PHARM_EMP | SALE_DETAILS | UPDATE | ALLOWED |

Audit ID 2 is the autonomous-transaction rollback-persistence test. IDs 9, 11, and 12 are denied employee operations. ID 13 is the successful weekend employee update.

The employee's attempts to select `CHANCE_ADMIN.AUDIT_LOG`, `CHANCE_ADMIN.HOLIDAYS`, and `CHANCE_ADMIN.PHASE6_TEST_CONTROL` each returned ORA-00942, confirming the absence of direct access grants.

## 5. Conclusion

Phase VI demonstrates database-level DML restrictions on CASHIER and SALE_DETAILS, autonomous auditing of allowed and denied attempts, restricted employee privileges, a bind-variable SQL injection test, and trace-based query analysis. The audit evidence confirms that rejected operations were logged independently of the failed DML. The principal remaining improvements are to maintain a verified official holiday calendar and extend the DML policy to all employee-writable operational tables if the assignment requires database-wide enforcement.

---

**Evidence files to accompany this report:** trigger and function scripts, audit query output, employee privilege test output, SQL Trace/TKPROF reports for both transactions, and screenshots showing the active PDB name.
