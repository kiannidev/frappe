# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: MIT. See LICENSE

"""Backfill Currency.fraction and fraction_units for currencies that were missing
currency_fraction in country_info.json (fixes TypeError in money_in_words).
"""

import frappe

# Currency code -> (fraction, fraction_units) from country_info.json
CURRENCY_FRACTION_BACKFILL = {
	"BSD": ("Cent", 100),
	"BOB": ("Centavo", 100),
	"BND": ("Sen", 100),
	"CNY": ("Fen", 100),
	"FKP": ("Penny", 100),
	"GMD": ("Butut", 100),
	"IRR": ("Dinar", 100),
	"KPW": ("Chon", 100),
	"KRW": ("Jeon", 100),
	"LAK": ("Att", 100),
	"MOP": ("Avo", 100),
	"MDL": ("Ban", 100),
	"MMK": ("Pya", 100),
	"RUB": ("Kopek", 100),
	"SHP": ("Penny", 100),
	"STD": ("Cêntimo", 100),
	"SYP": ("Piastre", 100),
	"TWD": ("Fen", 100),
	"TZS": ("Senti", 100),
	"VND": ("Hào", 10),
}


def execute():
	for currency_code, (fraction, fraction_units) in CURRENCY_FRACTION_BACKFILL.items():
		if not frappe.db.exists("Currency", currency_code):
			continue
		current = frappe.db.get_value(
			"Currency", currency_code, ["fraction", "fraction_units"], as_dict=True
		)
		if current and current.fraction is None:
			frappe.db.set_value(
				"Currency",
				currency_code,
				{"fraction": fraction, "fraction_units": fraction_units},
			)

	frappe.db.commit()
