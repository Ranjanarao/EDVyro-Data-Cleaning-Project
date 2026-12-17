Problems found in messy-orders-sample.csv

#| Column| Problem| Example| How many rows| Fix| Function
1| order_date| Three different date formats| 17/08/2026| 58| Parse all formats into a standard date format| parse_order_date
2| city| Extra spaces and inconsistent capitalization| " LUCKNOW"| 35| Remove spaces and use title case| clean_city
3| unit_price_inr| Rupee symbols, commas and spaces| "₹1,899"| 27| Remove symbols, commas and spaces; convert to integer| clean_price
4| quantity| Missing quantity values| Blank value| 10| Keep missing values as None| clean_quantity
5| status| Inconsistent capitalization and spelling| "canceled", "DELIVERED"| 51| Standardize status names| normalise_status
6| All columns| Exact duplicate rows| ORD-1009| 6| Remove exact duplicate rows| drop_duplicates
7| revenue| Revenue column was missing| Quantity × unit price| Added| Calculate revenue for each order| clean

Decisions

- Blank quantities: Kept as missing (None). We should not guess quantities because that could produce incorrect revenue.
- Ambiguous dates: Used day-first format (DD/MM/YYYY). For example, "17/08/2026" confirms that the first number represents the day. The source task also specifies day-first parsing.

Cleaning Summary

- Original rows: 126
- Duplicate rows removed: 6
- Final cleaned rows: 120
- Missing quantities: 10
- Delivered orders with missing quantity: 4

Revenue by City (Delivered Orders Only)

City| Revenue (INR)
Pune| 23,609
Jaipur| 18,804
Lucknow| 18,788
Mumbai| 18,273
Indore| 15,926
Nagpur| 12,019