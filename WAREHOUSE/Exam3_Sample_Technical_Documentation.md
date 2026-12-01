# Food Warehouse Systen
## CS 26 Exam 3 (Weeks 6–7)

## 1. Project Information

| Field | Details |
|---|---|
| Project title | Food Warehouse System|
| Student | [Seriphed G. Hernandez] |
| Course | CS 26 – Software Development Fundamentals |
| Examination | Exam 3 – Technical Documentation |
| Development tools | Python 3, VS Code, SQLite (`sqlite3`), PyQt6 |
| Submission date | 12/1/2026 |

## 2. System Overview, Objectives, and Requirements

### 2.1 Problem Description

A small warehouse that manually tracks using it's ID, name of the product ID, stock and can also count the total gross stock, manual recording of such records may lead to missing records, duplication, inaccuracy in quantities, mismananagement of goods and possibility of losses. This application allows businesses or staff to manage their food products and the amount of stock left in the warehouse using the SQLite database with a Qwidgets for GUI,


### 2.2 Intended Users

- **Store staff:** Add, search, and update products; record stocks.
- **Store owner:** Review stock quantities and total stock.

### 2.3 Objectives

1. Maintain product records with uniqueness using the ID column.
2. Provides a GUI interface with a table to allow for easy read and access.
3. Save records using SQLite.
4. Reject invalid amount such as having negative stock quantities and prevention of having strings in stock amount.
5. Provide understandable error messages.

### 2.4 Functional Requirements

| ID | Requirement | Illustrative Implementation |
|----|-------------|----------------------------|
| FR-01 | Register products | Product entry form calls `create()` and `save()` |
| FR-02 | View products | Table is populated through `refreshTable()` and `read()` |
| FR-03 | Update product information | Update form calls `update()` |
| FR-04 | Delete products | Delete action calls `delete()` and `deletion()` |
| FR-05 | Calculate total stock | Total Stock button calls `total()` |
| FR-06 | Validate input data | `IdError.validate()` and `StockError.validate()` check user input |
| FR-07 | Prevent duplicate IDs | `save()` checks whether the ID already exists |
| FR-08 | Display errors | PyQt `QMessageBox` displays validation and database errors |


### 2.5 Input–Process–Output

| Input | Process | Output |
|---|---|---|
| item_ID, product, stock | Validate, check errors, and insert product | Product appears in Warehouse list |
| item_ID and updated values(product, stock) | Validate and update record | Updated product information |
| item_ID and delete | Check ID; deletes the row ID | Deletes the row ID |
| Product total stock | Adds all stock | Shows the total amount of stock |

## 3. OOP Design

### 3.1 Class Structure

```classes
Warehouse (QWidget)
├── Uses Datastorage
├── Uses IdError
└── Uses StockError

Datastorage
└── Uses SQLite Connection

errors
├── IdError
└── StockError
```

**Explanation:** The warehouse class handles the graphic interface and interaction. Datastorage is responsible for SQL interactions, while errors is responsible for validation rules through polymorphism. This seperates the responsibilities and improves the code organization and maintainability.

### 3.2 Class Responsibilities


| Class | Key Attributes | Important Methods | Responsibility |
|---------|--------------|------------------|----------------|
| `OrderMain` | `table` | `Guis()`, `refreshTable()`, `create()`, `update()`, `delete()`, `total()` | Handles the graphical user interface (GUI), user input, and inventory management operations. |
| `Datastorage` | `conn`, `cursor` | `sql()`, `save()`, `read()`, `update()`, `deletion()`, `total()` | Manages database connection, data storage, retrieval, updates, deletion, and stock calculations. |
| `errors` | None | `validate()` | Provides validation rules for item IDs and stock values through polymorphism. |
| `IdError` | None | `validate()` | Validates that item IDs are greater than or equal to 1. |
| `StockError` | None | `validate()` | Validates that stock values are not negative. |


### 3.3 Classes, Constructors, and Objects

A class defines the structure and behavior of a type of object. Ordermain is the main GUI where we interact

```python
import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget,
    QPushButton, 
    QLabel, 
    QMessageBox,
    QInputDialog,
    QHBoxLayout,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)
from errors import IdError, StockError
from Datastorage import Datastorage
db = Datastorage()
idCheck = IdError()
stockCheck = StockError()
db.sql()
class Warehouse(QWidget):

    def Guis(WAGH): # The Gui interactive system
        WAGH.setWindowTitle("Food Warehouse System")
        WAGH.resize(1000, 500)
        mainLayout = QHBoxLayout()
        leftLayout = QVBoxLayout()
        title = QLabel("Warehouse System")

        createBtn = QPushButton("Create")
        updateBtn = QPushButton("Update")
        deleteBtn = QPushButton("Delete")
        totalBtn = QPushButton("Total Stock")
        exitBtn = QPushButton("Exit")

        createBtn.clicked.connect(WAGH.create)
        updateBtn.clicked.connect(WAGH.update)
        deleteBtn.clicked.connect(WAGH.delete)
        totalBtn.clicked.connect(WAGH.total)
        exitBtn.clicked.connect(WAGH.close)

        leftLayout.addWidget(title)
        leftLayout.addWidget(createBtn)
        leftLayout.addWidget(updateBtn)
        leftLayout.addWidget(deleteBtn)
        leftLayout.addWidget(totalBtn)
        leftLayout.addWidget(exitBtn)

        WAGH.table = QTableWidget()

        WAGH.table.setColumnCount(3)
        WAGH.table.setHorizontalHeaderLabels(["ID", "Product", "Stock"])
        WAGH.table.setColumnWidth(0, 50)
        WAGH.table.setColumnWidth(1, 120)
        WAGH.table.setColumnWidth(2, 70)
        WAGH.table.setFixedWidth(260)
        WAGH.table.verticalHeader().setDefaultSectionSize(20)

        mainLayout.addLayout(leftLayout)
        mainLayout.addWidget(WAGH.table)

        WAGH.setLayout(mainLayout)
        WAGH.refreshTable()

    def refreshTable(WAGH): # Refreshes the sql table by calling read() from Datastorage.py
        records = db.read()
        WAGH.table.setRowCount(len(records))
        for rowIndex, rowData in enumerate(records):
            WAGH.table.setItem(rowIndex, 0, QTableWidgetItem(str(rowData[0])))
            WAGH.table.setItem(rowIndex, 1, QTableWidgetItem(str(rowData[1])))
            WAGH.table.setItem(rowIndex, 2, QTableWidgetItem(str(rowData[2])))

    def create(WAGH): # Takes a input and checks for errors then calls save() from Datastorage
        item_id, ok = QInputDialog.getInt(WAGH, "Create", "Enter ID:")
        if not ok:
            return
        if  idCheck.validate(item_id):
                    QMessageBox.warning(WAGH, "Error", "Item id cannot go be zero or below!")
                    return
        product, ok = QInputDialog.getText(WAGH, "Create", "Enter Product:")

        if not ok:
            return
        stock, ok = QInputDialog.getInt(WAGH, "Create", "Enter Stock:")

        if stockCheck.validate(stock):
            QMessageBox.warning(WAGH, "Error", "Stock cannot go below zero!")
            return
        
        if not ok:
            return 
        if db.save(item_id, product, stock):
            QMessageBox.information(WAGH, "Success", "Record Added!")
            WAGH.refreshTable()
        else:
            QMessageBox.warning(WAGH, "Error", "ID already exists!")

    def update(WAGH): # Updates a row using the item_id as reference and checks for errors, the new values will be added by calling update() from datastorage
        item_id, ok = QInputDialog.getInt(WAGH, "Update", "Enter ID:")
        if not ok:
            return
        if idCheck.validate(item_id):
            QMessageBox.warning(WAGH, "Error", "Item id cannot be zero or below!")
            return
        product, ok = QInputDialog.getText(WAGH, "Update", "Enter Product:")
        if not ok:
            return
        
        stock, ok = QInputDialog.getInt(WAGH, "Update", "Enter Stock:")
        if stockCheck.validate(stock):
            QMessageBox.warning(WAGH, "Error", "Stock cannot be below zero!")
            return
        if not ok:
            return
        if db.update(item_id, product, stock):
            QMessageBox.information(WAGH, "Success", "Record Updated!")
            WAGH.refreshTable()

        else:
            QMessageBox.warning(WAGH, "Error", "ID not found!")

    def delete(WAGH): # deletes a row by using the item_id as reference, it calls deletion() from datastorage
        item_id, ok = QInputDialog.getInt(WAGH, "Delete","Enter ID:")
        if not ok:
            return
        if db.deletion(item_id):
            QMessageBox.information(WAGH, "Success", "Record Deleted!")
            WAGH.refreshTable()
        else:
            QMessageBox.warning( WAGH,"Error", "ID not found!")

    def total(WAGH): # calls the datastorage and sends the result using a message box

        QMessageBox.information(WAGH, "Total Stock", f"Total Stock: {db.total()}")

app = QApplication(sys.argv)
window = Warehouse()
window.Guis()
window.show()
sys.exit(app.exec())
# datastorage
import sqlite3
class Datastorage:
    def sql(WAGH): # Create sql file

        WAGH.conn = sqlite3.connect("Warehouse.db")
        WAGH.cursor = WAGH.conn.cursor()

        WAGH.cursor.execute("""
        CREATE TABLE IF NOT EXISTS warehouse
            (   
            id INTEGER PRIMARY KEY,
            product TEXT NOT NULL,
            stock INTEGER NOT NULL
            )
            """)

        WAGH.conn.commit()

    def save(WAGH, item_id, product, stock): # Saves a file from inheriting data from create() from ordermain, it also make sure theres no duplicate id
        WAGH.cursor.execute("SELECT * FROM warehouse WHERE id=?",(item_id,))
        if WAGH.cursor.fetchone(): # checks if duplicate id
            return False
        WAGH.cursor.execute("INSERT INTO warehouse VALUES(?,?,?)",(item_id, product, stock))
        WAGH.conn.commit()
        return True

    def read(WAGH): # Reads and returns the sql file 
        WAGH.cursor.execute("SELECT * FROM warehouse")
        return WAGH.cursor.fetchall()

    def update(WAGH, item_id, product, stock): # Changes the values using the item_id as a reference

        WAGH.cursor.execute("""
        UPDATE warehouse
        SET product=?, stock=?
        WHERE id=?
        """, (product, stock, item_id))
        WAGH.conn.commit()
        return WAGH.cursor.rowcount > 0

    def deletion(WAGH, item_id): # deletes a row using a item_id as a reference
        WAGH.cursor.execute("DELETE FROM warehouse WHERE id=?",(item_id,))
        WAGH.conn.commit()
        return WAGH.cursor.rowcount > 0

    def total(WAGH): # adds all stock into one value
        WAGH.cursor.execute("SELECT SUM(stock) FROM warehouse")
        result = WAGH.cursor.fetchone()[0]
        return result if result else 0
# error handlings
class errors:
    def validate(WAGH, value):
        pass
class IdError(errors):

    def validate(WAGH, value):
        return value < 1
class StockError(errors):

    def validate(WAGH, value):
        return value < 0

```

### 3.4 Encapsulation

The encapsulation is used and implemented in the Datastorage class using the conn and cursor  and operation `save()`, `read()`, `update()`, `deletion()` and `total()`. The warehouse.db can only be accessed through this method and are called upon from ordermain making it organized and easier to maintain.

### 3.5 Inheritance

Inheritance is used by the Warehouse class inheriting from QWidget, It allows the Warehouse class to use built-in PyQt methods such as setWindowTitle(), resize(), and show().

### 3.6 Polymorphism and Abstraction

Polymorphism is shown through the `validate()` method. Both IdError and StockError use the same method name, but they perform different checks. `IdError()` checks if the ID is less than 1, while `StockError()` checks if the stock is less than 0.

Abstraction is shown as the program only calls `validate()` without needing to know how each validation is performed. The details are hidden inside the respective classes.

```python
class errors:
    def validate(WAGH, value):
        pass
class IdError(errors):

    def validate(WAGH, value):
        return value < 1
class StockError(errors):

    def validate(WAGH, value):
        return value < 0

```


## 4. SQLite Database Design

### 4.1 Database Overview

**Database File:** `Warehouse.db`

**Table:** `warehouse`

The database stores information about products in the warehouse. Each record contains a unique product ID, product name, and stock quantity. Multiple products may have the same name, but each product must have a unique ID because the `id` is the primary key.

```text
warehouse
├── id (PRIMARY KEY)
├── product
└── stock
```

### 4.2 Data Dictionary


**Table: `warehouse`**

| Column | SQLite Type | Constraint | Purpose |
|----------|-------------|------------|----------|
| id | INTEGER | PRIMARY KEY | Unique product identifier |
| product | TEXT | NOT NULL | Product name |
| stock | INTEGER | NOT NULL | Available inventory quantity |

> **Design Note:** The `warehouse` table stores inventory information. The `id` column uniquely identifies each record, while the `product` column stores the product name and the `stock` column stores the current quantity available in the warehouse.
### 4.3 Creating Tables

```python
def sql(WAGH):

        WAGH.conn = sqlite3.connect("Warehouse.db")
        WAGH.cursor = WAGH.conn.cursor()

        WAGH.cursor.execute("""
        CREATE TABLE IF NOT EXISTS warehouse
            (   
            id INTEGER PRIMARY KEY,
            product TEXT NOT NULL,
            stock INTEGER NOT NULL
            )
            """)

        WAGH.conn.commit()
```

The `sql()` method initialize the SQLite database and creates the `warehouse` table if it does not already exist. The table stores product information, including a unique product ID, product name, and stock quantity. Using `CREATE TABLE IF NOT EXISTS` prevents duplication of product ID.

### 4.4 CRUD Operations

| Operation | Example SQL | Application feature |
|---|---|---|
| Create | `INSERT INTO products ...` | Add product |
| Read | `SELECT ... FROM products` | View/search products |
| Update | `UPDATE products SET ... WHERE code = ?` | Edit product |
| Delete | `DELETE FROM products WHERE code = ?` | Delete product |

**Create:**

```python
conn.execute(
    "INSERT INTO products(code, name, price, quantity) VALUES (?, ?, ?, ?)",
    ("P001", "Rice", 50.0, 100)
)
```

**Read:**

```python
rows = conn.execute(
    "SELECT code, name, price, quantity FROM products ORDER BY code"
).fetchall()
```

**Update:**

```python
conn.execute(
    "UPDATE products SET quantity = ? WHERE code = ?",
    (120, "P001")
)
```

**Delete:**

```python
conn.execute("DELETE FROM products WHERE code = ?", ("P001",))
```

These examples assume `conn` is an active SQLite connection and should be executed in a managed transaction. Parameter placeholders (`?`) prevent SQL injection through input values. A product referenced by sales may be blocked from deletion by the foreign-key constraint; the application should explain that restriction to the user.

### 4.5 Transaction Handling During a Sale

A sale must update inventory and record the sale together. Both changes should succeed or neither should be committed.

```python
from datetime import datetime
import sqlite3

def record_sale(db_path, code, quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        row = conn.execute(
            "SELECT price, quantity FROM products WHERE code = ?",
            (code,)
        ).fetchone()

        if row is None:
            raise ValueError("Product not found")

        price, stock = row
        if quantity > stock:
            raise ValueError("Insufficient stock")

        conn.execute(
            "UPDATE products SET quantity = quantity - ? WHERE code = ?",
            (quantity, code)
        )
        conn.execute(
            """INSERT INTO sales(product_code, quantity, unit_price, total, sold_at)
               VALUES (?, ?, ?, ?, ?)""",
            (code, quantity, price, price * quantity,
             datetime.now().isoformat(timespec="seconds"))
        )
        # Normal exit from the connection context commits the transaction.
        # An exception causes a rollback of uncommitted changes.
```

**Explanation:** The service checks that the product exists and stock is sufficient. It then updates the product quantity and inserts a sales record in the same SQLite transaction. In a concurrent application, stronger transaction/locking strategies would be needed to prevent simultaneous overselling.

### 4.6 Database Error Handling

Possible exceptions include `sqlite3.IntegrityError` for duplicate keys or constraint violations, and `sqlite3.OperationalError` for database access or SQL execution failures. The GUI should display understandable messages and log technical details when appropriate.

## 5. PyQt GUI Design and Integration

### 5.1 Proposed Screen Layout

```text
+--------------------------------------------------+
| INVENTORY AND SALES MANAGEMENT                   |
+--------------------------------------------------+
| Code: [P001      ]  Name: [Rice               ]  |
| Price:[50.00     ]  Qty:  [100                ]  |
|                                                  |
| [Add Product] [Update] [Delete] [Refresh]        |
|                                                  |
| Product List                                     |
| Code | Name | Price | Quantity                   |
| P001 | Rice | 50.0  | 100                        |
|                                                  |
| Sell Qty: [5]  [Process Sale]                    |
| Status: Ready                                    |
+--------------------------------------------------+
```

This is a **text mock-up**, not a screenshot of an implemented GUI. Replace it with an actual screenshot from your program.

**Screenshot placeholder:** `![Actual inventory window](screenshots/inventory_form.png)`

### 5.2 GUI Components

| PyQt component | Purpose |
|---|---|
| `QWidget` | Main application window |
| `QLineEdit` | Product code, name, price, and quantity inputs |
| `QPushButton` | Add, update, delete, refresh, and sale actions |
| `QTableWidget` | Displays product records |
| `QMessageBox` | Displays validation and database messages |
| `QVBoxLayout` / `QFormLayout` | Organizes widgets |

### 5.3 Signals, Slots, and Event Handling

```python
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QMessageBox

class InventoryWindow(QWidget):
    def __init__(self, service):
        super().__init__()
        self.service = service
        self.setWindowTitle("Inventory and Sales")

        layout = QVBoxLayout(self)
        self.add_button = QPushButton("Add Product")
        layout.addWidget(self.add_button)
        self.add_button.clicked.connect(self.on_add_clicked)

    def on_add_clicked(self):
        # A full implementation would read and validate form fields.
        QMessageBox.information(self, "Demo", "Connect this handler to the service")
```

**Explanation:** Clicking the button emits the `clicked` signal. PyQt calls `on_add_clicked()`, which should validate form inputs, call the service, refresh the table, and display success or error feedback. This excerpt shows the event connection only; it is **not** a completed add-product workflow.

### 5.4 Integration Workflow

1. User enters product data in the PyQt form.
2. User clicks **Add Product**.
3. PyQt emits a `clicked` signal and runs the connected handler.
4. The handler validates and converts the input values.
5. `InventoryService` checks business rules and calls `ProductRepository`.
6. The repository executes parameterized SQL and commits the change.
7. The GUI refreshes the product table and displays a result message.

**Sale workflow:** A sale follows the same pattern, but the service validates stock and records the sale transaction before updating the GUI.

## 6. Implemented System Functions

| Function | Responsibility | Layer |
|---|---|---|
| `add_product()` | Validate and register product | Service/repository |
| `list_products()` | Retrieve inventory | Repository |
| `update_product()` | Modify product information | Repository |
| `delete_product()` | Remove eligible product | Repository |
| `record_sale()` | Validate and record sale atomically | Service/database |
| `refresh_table()` | Show current product data | PyQt GUI |
| `on_add_clicked()` | Respond to Add button | PyQt GUI |

**Important:** This table describes the intended sample architecture. Students must remove functions they have not implemented and replace names with those used in their actual code.

## 7. Testing, Debugging, and Results

### 7.1 Test Environment

- Python version: [Record installed version]
- PyQt version: [Record installed version]
- Operating system: [Record actual system]
- SQLite database: `inventory.db`
- Test date: [Record actual date]

### 7.2 Sample Test Matrix

The **actual result** column below shows illustrative outcomes only. Students must replace it with observations from their own test runs and include screenshots or logs.

| Test ID | Feature / Scenario | Input or precondition | Expected result | Illustrative actual result | Status* |
|---|---|---|---|---|---|
| T01 | Add valid product | P001, Rice, 50, 100 | Product saved and displayed | Product appeared in table | Sample pass |
| T02 | Duplicate product code | Add P001 again | Duplicate rejected | Duplicate-key message shown | Sample pass |
| T03 | Update stock | P001 quantity 120 | Stock becomes 120 | Quantity displayed as 120 | Sample pass |
| T04 | Valid sale | Sell 5 from stock 120 | Sale saved; stock 115 | Stock shown as 115 | Sample pass |
| T05 | Insufficient stock | Sell 200 from stock 115 | Sale rejected; stock unchanged | Error shown; stock remained 115 | Sample pass |
| T06 | Delete existing product | Product without sales | Record removed | Product no longer listed | Sample pass |
| T07 | Invalid quantity | Enter `abc` | Validation error | Numeric input message shown | Sample pass |

\*Statuses are **demonstrations of how to write a report**, not verified execution results.

**Evidence placeholders:**

- `screenshots/add_product.png` — successful product creation
- `screenshots/duplicate_code.png` — rejected duplicate
- `screenshots/sale_success.png` — successful sale and revised stock
- `screenshots/insufficient_stock.png` — rejected sale
- `screenshots/delete_product.png` — successful deletion

### 7.3 Sample Debugging Narrative

**Issue:** The first draft of the sale workflow reduced stock before attempting to save the sale record. If insertion failed, the displayed inventory and database sales records could disagree.

**Investigation:** Review the sequence of the stock update and sales insertion. Test what happens when the second database statement raises an exception.

**Correction:** Execute the stock update and sales insertion within a single SQLite transaction so an exception rolls back uncommitted changes.

**Verification to perform:** Force a failed sale insert in a test database, then query the product quantity and sales table. Confirm that no partial sale was committed. Record the real query output or screenshots.

> This is an illustrative debugging scenario. Do not report it as an error you personally encountered unless it actually occurred during development.

## 8. Conclusion and Limitations

The proposed design demonstrates how object-oriented classes can represent business rules, SQLite can persist product and sales data, and PyQt can provide a desktop interface. Its separation into models, services, repositories, and GUI components helps organize responsibilities.

**Limitations to verify in the actual implementation:** The sample code does not provide a complete executable multi-file GUI application. Expiration-date checks, multi-user concurrency, advanced reporting, authentication, and exact monetary accounting are outside the demonstrated excerpts. Students should document which features their actual applications support and identify any unimplemented features as future enhancements.

## 9. References

- Python Software Foundation. *Python documentation*. https://docs.python.org/3/
- Python Software Foundation. *sqlite3 — DB-API 2.0 interface for SQLite databases*. https://docs.python.org/3/library/sqlite3.html
- Qt for Python / Riverbank Computing. *PyQt6 documentation and Qt widget documentation* (consult the documentation matching the installed bindings).
- [Add other references actually used in development.]

## Appendix A. Example Project Layout

```text
inventory_sales/
├── main.py
├── models.py
├── database.py
├── service.py
├── gui.py
├── inventory.db
└── screenshots/
```
