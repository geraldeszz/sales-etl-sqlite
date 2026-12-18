import csv
from datetime import datetime
import sqlite3

date_formats = ['%d/%m/%Y', '%Y-%m-%d', '%Y/%m/%d']
file = open('sales.csv', encoding='utf-8')
discarded = 0
discarded_rows = []
connection = sqlite3.connect('sales.db')
cursor = connection.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        date TEXT,
        product TEXT,
        seller TEXT,
        value REAL
    )
''')
connection.commit()

# Full reload: the CSV is the complete source.
cursor.execute('DELETE FROM sales')

for line_number, line in enumerate(file, start=1):
    fields = line.strip().split(';')

    if fields[0] == 'data':
        continue

    date, product, seller, value = fields
    date = date.strip()
    product = product.strip()
    seller = seller.strip()
    original_value = value.strip()
    value = value.replace(',', '.').strip()

    if date == '' or product == '' or seller == '' or value == '':
        discarded += 1
        discarded_rows.append([line_number, 'missing_field', date, product, seller, original_value])
        continue

    converted_date = None
    for date_format in date_formats:
        try:
            converted_date = datetime.strptime(date, date_format).date().isoformat()
            break
        except ValueError:
            pass

    if converted_date is None:
        discarded += 1
        discarded_rows.append([line_number, 'invalid_date', date, product, seller, original_value])
        continue

    try:
        value = float(value)
    except ValueError:
        discarded += 1
        discarded_rows.append([line_number, 'invalid_value', date, product, seller, original_value])
        continue

    cursor.execute(
        'INSERT INTO sales (date, product, seller, value) VALUES (?, ?, ?, ?)',
        (converted_date, product, seller, value)
    )

connection.commit()

# Audit file: every discarded row with its reason.
with open('discarded_rows.csv', 'w', encoding='utf-8', newline='') as discarded_file:
    writer = csv.writer(discarded_file, delimiter=';')
    writer.writerow(['line_number', 'reason', 'date', 'product', 'seller', 'value'])
    writer.writerows(discarded_rows)

cursor.execute('''
    SELECT substr(date, 1, 7) AS month, SUM(value) AS total
    FROM sales
    GROUP BY month
    ORDER BY month
''')
monthly_totals = cursor.fetchall()

cursor.execute('''
    SELECT product, SUM(value) AS total
    FROM sales
    GROUP BY product
    ORDER BY total DESC
    LIMIT 1
''')
top_product = cursor.fetchone()

cursor.execute('''
    SELECT seller, SUM(value) AS total
    FROM sales
    GROUP BY seller
    ORDER BY total DESC
    LIMIT 1
''')
top_seller = cursor.fetchone()

print(monthly_totals)
print(top_seller)

with open('report.txt', 'w', encoding='utf-8') as report:
    report.write('Relatório de vendas\n')
    report.write(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
    report.write('\nTotal por mês:\n')
    for month, total in monthly_totals:
        report.write(f'{month}: R$ {total:.2f}\n')
    report.write(f'\nTop produto: {top_product[0]} - R$ {top_product[1]:.2f}\n')
    report.write(f'Top vendedor: {top_seller[0]} - R$ {top_seller[1]:.2f}\n')
    report.write(f'Linhas descartadas: {discarded}\n')
    report.write('=' * 40 + '\n')
