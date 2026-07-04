import os
from datetime import datetime

import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter


def save_to_excel(products):

    if not products:
        print("No products found.")
        return

    os.makedirs("output", exist_ok=True)

    filename = "output/DealFinder_Report.xlsx"

    df = pd.DataFrame(products)

    columns = [
        "Category",
        "Website",
        "Name",
        "Price",
        "MRP",
        "Discount",
        "Rating",
        "Link"
    ]

    for col in columns:
        if col not in df.columns:
            df[col] = ""

    df = df[columns]

    df.to_excel(
        filename,
        sheet_name="DealFinder Results",
        index=False
    )

    wb = load_workbook(filename)
    ws = wb["DealFinder Results"]

    # Report Title
    ws.insert_rows(1)

    ws["A1"] = "DealFinder Pro Report"
    ws["A1"].font = Font(size=18, bold=True)
    ws["A2"] = "Generated : " + datetime.now().strftime("%d-%b-%Y %I:%M %p")

    # Header Style
    header_fill = PatternFill(
        fill_type="solid",
        start_color="1F4E78",
        end_color="1F4E78"
    )

    header_font = Font(
        color="FFFFFF",
        bold=True
    )

    thin = Side(style="thin")

    for cell in ws[3]:

        cell.fill = header_fill
        cell.font = header_font

        cell.border = Border(
            left=thin,
            right=thin,
            top=thin,
            bottom=thin
        )

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    # Freeze Header
    ws.freeze_panes = "A4"

    # Auto Filter
    ws.auto_filter.ref = ws.dimensions

    # Auto Width
    for column_cells in ws.columns:

        length = 0

        column = get_column_letter(column_cells[0].column)

        for cell in column_cells:

            try:
                if len(str(cell.value)) > length:
                    length = len(str(cell.value))
            except:
                pass

        ws.column_dimensions[column].width = min(length + 5, 50)

    # Hyperlinks
    for row in range(4, ws.max_row + 1):

        link_cell = ws[f"H{row}"]

        if link_cell.value:

            url = link_cell.value

            link_cell.value = "Open Product"

            link_cell.hyperlink = url

            link_cell.style = "Hyperlink"

    wb.save(filename)

    print("\nProfessional Excel Report Created")
    print(filename)