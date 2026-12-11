# Dataset Card — Pharmacy Management System

## 1. Dataset Source and Licence

- **Dataset name recorded in the original project card:** Pharmacy Sample Database
- **Reported source URL:** https://databasesample.com/datasets/pharmacy-sample-database
- **Licence recorded in the original project card:** CC0 1.0 Public Domain
- **Provenance status:** The source name, URL and licence above were recorded in the earlier project documentation. The exact derivation of the current 600-record CSV from that external dataset has not yet been independently established. Do not describe the CSV as a verified adapted extract until its download/source history is confirmed.
- **Original format reported in the earlier card:** CSV ZIP
- **Project format:** CSV

## 2. Project Dataset Details

- **File:** `Data/Raw/pharmacy_management_dataset.csv`
- **File size:** 171,394 bytes (as listed by GitHub at the time of inspection)
- **Records:** 600 data rows (header excluded)
- **Columns:** 34
- **One record represents:** One pharmacy sale, with up to three medicine-item groups (`item1`, `item2`, and `item3`) embedded in the same row.
- **Date inspected:** 11 December 2026

## 3. Purpose

The dataset supports the sales part of the Pharmacy Management System, including customer, cashier, medicine, supplier and payment-method information. It is a wide source file that is reorganized into related relational tables during normalization.

## 4. Privacy

Customer names are sample-style labels (for example, Customer 0019), and phone values use anonymized labels (for example, ANON-PHONE-0019). The dataset is used for educational work. The project should not treat these sample values as verified real customer identities.

## 5. Data Quality Summary

The following counts were calculated from the current CSV in the repository:

- **Total data rows:** 600
- **Columns:** 34
- **Exact duplicate rows:** 12
- **Distinct sale IDs:** 588
- **Missing sale dates:** 37
- **Blank cells:** 4,346
- **Non-empty medicine item groups:** 1,241
- **Distinct medicine IDs across all three item groups:** 12
- **Distinct supplier IDs across all three item groups:** 5
- **Distinct customers:** 168
- **Distinct cashiers:** 6
- **Distinct pharmacies:** 4
- **Payment methods:** CASH 192; MOBILE_MONEY 204; BANK_TRANSFER 204
- **Payment statuses:** PAID 449; PENDING 151

Some blank cells are expected: sales may contain fewer than three medicine items, and cash or mobile-money transactions do not require a bank name. Missing sale dates and exact duplicate rows still require documented cleaning decisions before loading into the normalized database.

## 6. Data Preparation and Scope

The raw CSV is preserved as the source input and should not be overwritten during normalization. The three repeating medicine groups are unpivoted into separate sale-detail rows. The 1,241 non-empty item groups provide the initial sale-line count before any deduplication or additional cleaning.

The raw CSV is a sales-focused dataset. It does not provide complete purchase transactions or a separate responsible employee identifier. Therefore, PURCHASE and PURCHASE_DETAILS require a separately documented source or clearly identified sample records. The cashier identifier must not be assumed to be the responsible employee identifier.

The raw file also contains pharmacy, district and item-category fields that are not separate entities in the approved ten-table ERD. These are outside the current relational model's scope and remain in the preserved raw file.

## 7. Limitations

- The exact external provenance and licence applicability to this particular project CSV remain to be confirmed.
- Twelve exact duplicate rows and 37 missing sale dates need explicit cleaning decisions.
- The source includes 588 distinct sale IDs despite containing 600 data rows.
- The raw dataset does not supply all attributes needed for every table in the approved 3NF model.
