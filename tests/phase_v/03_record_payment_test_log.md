# Test Log — PRC_RECORD_PAYMENT

**Student ID:** 29778  
**Group:** TUE  
**Project:** Pharmacy Management System

| Test | Input/action | Expected result | Observed result | Status |
|---|---|---|---|---|
| Normal | Temporary sale 24; payment method BANK_TRANSFER; reference TEST-PAYMENT-001 | Insert payment and return payment ID | Payment ID 562 returned; payment details verified | PASS |
| Invalid method | Payment method CHEQUE | Reject unsupported payment method | ORA-20022 | PASS |
| Duplicate payment | Record another payment for sale 100038 | Reject duplicate payment | ORA-20026; existing payment count remained 1 and duplicate reference count remained 0 | PASS |
| Optional reference boundary | Sale 25; method CASH; transaction reference NULL | Accept cash payment without a transaction reference | Payment ID 581; amount 100; status PAID; reference NULL | PASS |
| Rollback | Roll back temporary sale/payment test | Remove temporary test rows | Temporary sale and payment were rolled back; payment ID 581 count was 0 | PASS |

The procedure compiled VALID. It validates payment method and transaction reference, and does not commit the caller's transaction.
