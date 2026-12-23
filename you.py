**Name:** Dashboard Numbers Validation - Validation, Summary & Variance

**Description:** Test and validate all dashboard numbers across Validation (Consumption + Shipment, Current Year + Next Year), Summary (Consumption + Shipment aggregations), and Variance (Plan vs Actual calculations) pages. Verify all metrics: POS $, POS U, GTS $, GTS U, Factory POS, Net Ship, B3, Price Factor. Check monthly values, Q1-Q4 totals, YTG, FY, rounding consistency, and cross-page number alignment.

**Acceptance Criteria:**

1. All 8 Validation views (Consumption/Shipment x Current/Next Year) display correct monthly values matching source data
2. Quarterly totals (Q1-Q4), YTG, and FY totals equal the sum of their respective displayed monthly values with no rounding mismatch
3. Factory POS = POS $ x Price Factor for every month across all years
4. POS U and GTS U totals match the sum of individually rounded monthly values (round-then-sum approach)
5. Next Year views correctly apply plan year shell, base year projections, and cutoff logic
6. Shipment cutoff logic correctly stops at the current month for Current Year
7. Summary page model-level and squad-level aggregations match the sum of individual model values from Validation page
8. Summary department roll-ups are consistent across Consumption and Shipment domains
9. Variance page shows correct Plan vs Actual differences and percentage calculations
10. Variance monthly/quarterly breakdowns are consistent with Planning and Summary page numbers
11. No 0.1 rounding discrepancy between any displayed total and the sum of its parts
12. All metrics display correctly for both dollar ($M) and unit (U) formats
