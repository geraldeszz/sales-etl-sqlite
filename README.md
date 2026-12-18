# Sales ETL with SQLite

A small ETL pipeline that reads a messy sales CSV, cleans the data with Python, loads it into a local SQLite database and generates a text report with SQL queries.

All data in this repository is fictional.

## What it does

- Reads `sales.csv` line by line
- Handles three different date formats and converts them to ISO format (`YYYY-MM-DD`)
- Removes extra spaces from text fields
- Converts Brazilian decimal values such as `149,90` to numbers
- Discards and counts incomplete or invalid rows, including invalid dates and values
- Writes every discarded row to `discarded_rows.csv` with its line number and reason, so missing or wrong data can be checked and fixed at the source
- Loads the clean sales into a local SQLite database (`sales.db`)
- Uses a full reload strategy, so running the script again does not duplicate rows
- Runs SQL queries for monthly totals, top product and top seller
- Writes the final summary to `report.txt` with the generation date

## Technologies

- Python 3
- SQLite through Python's built-in `sqlite3` module
- SQL

No external libraries are required.

## How to run

Clone the repository and run:

```bash
python etl.py
```

The script expects `sales.csv` in the same folder. After running, it creates or updates:

- `sales.db` — local SQLite database with the clean sales
- `report.txt` — generated sales report
- `discarded_rows.csv` — audit sheet with every discarded row and the reason (`missing_field`, `invalid_date` or `invalid_value`)

## Sample data

The included `sales.csv` contains 10,000 fictional sales rows with intentional data quality problems, such as mixed date formats, extra spaces, comma decimals and missing fields.

From those rows, the pipeline loads 9,721 valid sales and discards 279 invalid rows.

## Example report

```text
Relatório de vendas
Gerado em: 18/12/2026 14:26

Total por mês:
2026-01: R$ 595054.11
2026-02: R$ 540870.84
2026-03: R$ 585394.51
2026-04: R$ 599387.53
2026-05: R$ 592461.84
2026-06: R$ 596712.48

Top produto: Monitor - R$ 917465.12
Top vendedor: Bruno - R$ 603861.08
Linhas descartadas: 279
========================================
```

## What was practiced

- File reading and writing
- String cleaning with `strip`, `split` and `replace`
- Date parsing with `datetime.strptime`
- Error handling with `try` and `except`
- SQLite connection, cursor, `CREATE TABLE`, `DELETE` and `INSERT`
- SQL aggregation with `SUM`, `GROUP BY`, `ORDER BY` and `LIMIT`
- Report generation with formatted text

---

## Em português

Um pequeno pipeline ETL que lê um CSV de vendas bagunçado, limpa os dados com Python, carrega tudo em um banco SQLite local e gera um relatório em texto usando consultas SQL.

Todos os dados deste repositório são fictícios.

### O que ele faz

- Lê o `sales.csv` linha por linha
- Trata três formatos de data e converte todos para o padrão ISO (`AAAA-MM-DD`)
- Remove espaços sobrando dos campos de texto
- Converte valores com vírgula decimal, como `149,90`, para número
- Descarta e conta linhas incompletas ou inválidas, incluindo datas e valores inválidos
- Grava cada linha descartada em `discarded_rows.csv`, com número da linha e motivo, para conferir e corrigir o dado na origem
- Carrega as vendas limpas em um banco SQLite local (`sales.db`)
- Usa recarga completa, então rodar o script de novo não duplica os dados
- Faz consultas SQL de total por mês, top produto e top vendedor
- Grava o resumo final em `report.txt`, com a data de geração

### Como executar

```bash
python etl.py
```

O script espera o arquivo `sales.csv` na mesma pasta. Ao rodar, ele cria ou atualiza o banco `sales.db`, o relatório `report.txt` e a planilha de descartes `discarded_rows.csv`. Não é necessário instalar nenhuma biblioteca externa.
