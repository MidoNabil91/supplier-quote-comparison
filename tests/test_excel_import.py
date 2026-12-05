# =============================================================================
# Project     : Supplier Quote Comparison
# File        : test_excel_import.py
# Description : Tests Excel template creation, quote import, and validation.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Tests Excel template creation, quote import, and validation."""

from openpyxl import load_workbook

from supplier_quote_comparison import (
    TEMPLATE_HEADERS,
    calculate_total,
    create_template,
    read_quotes_from_excel,
)


def fill_template(path, rows):
    wb = load_workbook(path)
    ws = wb["Quotes"]
    for row in rows:
        ws.append(row)
    wb.save(path)


def test_template_has_headers_validation_and_instructions(tmp_path):
    path = create_template(tmp_path)
    wb = load_workbook(path)

    assert wb.sheetnames == ["Quotes", "Instructions"]
    ws = wb["Quotes"]
    assert [c.value for c in ws[1]] == TEMPLATE_HEADERS
    assert ws.max_row == 1  # no sample rows to delete
    assert len(ws.data_validations.dataValidation) == 3


def test_reads_filled_template(tmp_path):
    path = create_template(tmp_path)
    fill_template(path, [["Supplier A", 2.5, 5, 3], ["Supplier B", 2.4, 10, 1]])

    quotes, errors, warnings = read_quotes_from_excel(path)

    assert errors == [] and warnings == []
    assert quotes[0] == {
        "supplier": "Supplier A",
        "unit_price": 2.5,
        "delivery_cost": 5.0,
        "lead_time_days": 3,
    }
    assert calculate_total(quotes[1], 500) == 1210.0


def test_skips_empty_rows_and_treats_blank_delivery_as_free(tmp_path):
    path = create_template(tmp_path)
    fill_template(
        path,
        [["A", 1, None, 2], [None, None, None, None], ["B", "1,250.5", "", "4"]],
    )

    quotes, errors, _ = read_quotes_from_excel(path)

    assert errors == []
    assert [q["delivery_cost"] for q in quotes] == [0.0, 0.0]
    assert quotes[1]["unit_price"] == 1250.5
    assert quotes[1]["lead_time_days"] == 4


def test_reports_bad_rows_with_row_numbers(tmp_path):
    path = create_template(tmp_path)
    fill_template(
        path,
        [
            ["Good", 2, 1, 2],
            [None, 2, 1, 2],
            ["Zero price", 0, 1, 2],
            ["Text price", "abc", 1, 2],
            ["Negative delivery", 2, -1, 2],
            ["Half day", 2, 1, 1.5],
        ],
    )

    _, errors, _ = read_quotes_from_excel(path)

    assert [e.split(":")[0] for e in errors] == [
        "Row 3",
        "Row 4",
        "Row 5",
        "Row 6",
        "Row 7",
    ]
    assert "supplier name is empty" in errors[0]
    assert "unit price" in errors[1] and "unit price" in errors[2]
    assert "delivery cost" in errors[3]
    assert "lead time" in errors[4]


def test_needs_at_least_two_suppliers(tmp_path):
    path = create_template(tmp_path)
    fill_template(path, [["Only one", 2, 1, 2]])

    _, errors, _ = read_quotes_from_excel(path)

    assert errors == ["Found 1 supplier(s). At least 2 are needed."]


def test_warns_about_duplicate_suppliers(tmp_path):
    path = create_template(tmp_path)
    fill_template(path, [["Al Noor", 2, 1, 2], ["al noor ", 3, 1, 2]])

    quotes, errors, warnings = read_quotes_from_excel(path)

    assert errors == [] and len(quotes) == 2
    assert warnings == ["Row 3: 'al noor' is also in row 2"]


def test_rejects_file_with_changed_headers(tmp_path):
    path = create_template(tmp_path)
    wb = load_workbook(path)
    wb["Quotes"]["B1"] = "Price"
    wb.save(path)

    quotes, errors, _ = read_quotes_from_excel(path)

    assert quotes == []
    assert "headers" in errors[0]
