# FuelLedger

FuelLedger is a local Django project for a gas station. Staff can look up fuel,
update stock and prices, record sales, and view daily revenue in Pakistani rupees.
The included prices and inventory quantities are fictional.

## Run in VS Code on Windows

1. Extract the ZIP and open the **FuelLedger** folder in VS Code using **File → Open Folder**.
2. Choose **Terminal → New Terminal**. Run these PowerShell commands from the folder containing `manage.py`.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py loaddata demo_fuels
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

3. When creating your user, choose a username and password. The terminal hides the password as you type.
4. Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) and sign in with that account. The **Admin** link opens Django's administration site.
5. To start it again later, run just the last command. Load the sample fuel fixture once on a fresh database because reloading it resets the sample fuel rows.

In VS Code, you can also select `.venv\Scripts\python.exe` using **Python: Select Interpreter** in the Command Palette.

## Demo for class

1. Open **Inventory**. High Octane starts below its low-stock threshold.
2. Open **Sales → Record sale** and sell **10.00 litres of Petrol**.
3. Sales History shows **PKR 2,500.00** and Inventory shows **1,190.00 litres** of Petrol.
4. Try to sell **2,000.00 litres of Petrol**. The form displays an error and stock stays at **1,190.00 litres**.
5. Edit the Petrol price through **Inventory**. The earlier sale keeps its original price.
6. Open **Dashboard** to see today's revenue and recent sales.

## Django concepts

| Concept | File or feature |
| --- | --- |
| Models and relationships | `station/models.py` defines Fuel and Sale. A ForeignKey links each sale to its fuel. |
| Views | `station/views.py` handles requests, queries data, validates submissions, and redirects after saving. |
| Templates | `station/templates/` uses inheritance, loops, conditions, and reusable table markup. |
| URL routing | `config/urls.py` includes app routes, and `station/urls.py` maps names and paths to views. |
| ModelForms and CSRF | `station/forms.py` validates model fields. POST forms include a CSRF token. |
| ORM and migrations | Views use Django querysets to search and aggregate SQLite data. Migrations build the tables. |
| Transactions and Decimal | Stock deduction and sale creation commit together. Prices and totals use two decimal places. |
| Authentication and admin | Staff sign in using Django authentication. The admin lists fuel and sales. |
| Static files | `station/static/station/style.css` styles the responsive interface. |

### What happens when someone records a sale?

Django routes `/sales/new/` to `record_sale`. A GET request renders the form. A POST request validates the selected fuel and litres. The database deducts stock only when enough litres are available. The view stores the price at sale time and redirects to Sales History.

This project uses local development settings and stores its data in `db.sqlite3`.
