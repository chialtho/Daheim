#!/usr/bin/env python3

import pandas as pd
from openpyxl import load_workbook

src_file = "G:\\Andere Computer\\Mein Laptop\\Documents\\Sonstiges\\Umsatz_2025.ods"


wb = load_workbook(filename = src_file)

wb.sheetnames