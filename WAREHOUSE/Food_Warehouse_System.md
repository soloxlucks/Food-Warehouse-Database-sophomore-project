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

| Operation | Example SQL | Application Feature |
|------------|-------------|---------------------|
| Create | `INSERT INTO warehouse VALUES(?,?,?)` | Add product |
| Read | `SELECT * FROM warehouse` | View products |
| Update | `UPDATE warehouse SET product=?, stock=? WHERE id=?` | Edit product |
| Delete | `DELETE FROM warehouse WHERE id=?` | Delete product |

**Create:**

```python
def save(WAGH, item_id, product, stock): # Saves a file from inheriting data from create() from ordermain, it also make sure theres no duplicate id
        WAGH.cursor.execute("SELECT * FROM warehouse WHERE id=?",(item_id,))
        if WAGH.cursor.fetchone(): # checks if duplicate id
            return False
        WAGH.cursor.execute("INSERT INTO warehouse VALUES(?,?,?)",(item_id, product, stock))
        WAGH.conn.commit()
        return True
```

**Read:**

```python
def read(WAGH): # Reads and returns the sql file 
        WAGH.cursor.execute("SELECT * FROM warehouse")
        return WAGH.cursor.fetchall()
```

**Update:**

```python
def update(WAGH, item_id, product, stock): # Changes the values using the item_id as a reference

        WAGH.cursor.execute("""
        UPDATE warehouse
        SET product=?, stock=?
        WHERE id=?
        """, (product, stock, item_id))
        WAGH.conn.commit()
        return WAGH.cursor.rowcount > 0
```

**Delete:**

```python
WAGH.cursor.execute("DELETE FROM warehouse WHERE id=?",(item_id,))
        WAGH.conn.commit()
        return WAGH.cursor.rowcount > 0
```

These SQL statements are implemented through the methods of the `Datastorage` class. Parameter placeholders (`?`) are used to safely pass user input into SQL statements. After each modification operation (Create, Update, and Delete), the database is saved using `commit()`.

### 4.5 Transaction Handling During a change of stock and total stocks

The Warehouse must update inventory and record it. Changes should succeed for as long as stock does not go down below 0 and the ID exists. Then adds all of the existing stock data into one value

```python
def update(WAGH, item_id, product, stock): # Changes the values using the item_id as a reference

        WAGH.cursor.execute("""
        UPDATE warehouse
        SET product=?, stock=?
        WHERE id=?
        """, (product, stock, item_id))
        WAGH.conn.commit()
        return WAGH.cursor.rowcount > 0
```
```python
def total(WAGH): # adds all stock into one value
        WAGH.cursor.execute("SELECT SUM(stock) FROM warehouse")
        result = WAGH.cursor.fetchone()[0]
        return result if result else 0
```

**Explanation:** The service checks that the ID exists and stock is not below zero. It then updates the product quantity and changes the record. The error handlings are meant to make sure that there is no misinput of negative values as you cannot have a negative value of a product it then calculates the total gross stock when the total button is clicked to know the gross stock of the warehouse.

### 4.6 Database Error Handling

The system performs validation before database operations are executed. Duplicate product IDs are prevented by checking whether an ID already exists before inserting a new record. Invalid inputs such as zero/negative IDs or negative stock values are detected through the `IdError` and `StockError` validation classes.

When an error occurs, the application displays a user-friendly message using `QMessageBox` to inform the user of the problem.

Examples include:

- Attempting to add a product with an existing ID.
- Entering an ID less than 1.
- Entering a negative stock value.
- Attempting to update or delete a record that does not exist.

## 5. PyQt GUI Design and Integration

### 5.1 Proposed Screen Layout


The following screenshot shows the implemented Food Warehouse System.

 ![Food Warehouse System](Showcase.png)

The graphical user interface (GUI) was developed using PyQt6. The interface consists of a control panel containing action buttons and a table for displaying warehouse records. Users may create, update, delete, and calculate total stock through the provided controls.



### 5.2 GUI Components


| PyQt Component | Purpose |
|----------------|---------|
| `QWidget` | Main application window |
| `QPushButton` | Create, Update, Delete, Total Stock, and Exit actions |
| `QLabel` | Displays the title "Warehouse System" |
| `QTableWidget` | Displays product records from the database |
| `QTableWidgetItem` | Displays individual values inside the table |
| `QMessageBox` | Displays success messages, warnings, and errors |
| `QInputDialog` | Collects product ID, product name, and stock input from users |
| `QVBoxLayout` | Arranges the title and buttons vertically |
| `QHBoxLayout` | Arranges the control panel and table horizontally |

### 5.3 Signals, Slots, and Event Handling


```python
createBtn.clicked.connect(WAGH.create)
updateBtn.clicked.connect(WAGH.update)
deleteBtn.clicked.connect(WAGH.delete)
totalBtn.clicked.connect(WAGH.total)
exitBtn.clicked.connect(WAGH.close)
```

**Explanation:** When a user clicks a button, PyQt emits a `clicked` signal. The signal is connected to a corresponding method that performs the required action. For example, clicking the Create button calls the `create()` method allowing you to create a new ID and row, while clicking the Delete button calls the `delete()`. This event-driven mechanism allows the system to respond to user interactions and update the database or interface accordingly.

### 5.4 Integration Workflow

1. User clicks the Create, Update, Delete, or Total Stock button.
2. PyQt emits a `clicked` signal and runs the connected method.
3. The method collects input using `QInputDialog`.
4. The system validates the entered values using `IdError` and `StockError`.
5. The `Datastorage` class executes the required database operation (`save()`, `read()`, `update()`, or `deletion()`).
6. The SQLite database commits the changes.
7. The GUI refreshes the table using `refreshTable()`.
8. A `QMessageBox` displays a success or error message to the user.

**Example Create Workflow:**

1. User clicks **Create**.
2. User enters the product ID, product name, and stock quantity.
3. The system validates the inputs.
4. `save()` inserts the record into the `warehouse` table.
5. The database commits the transaction.
6. `refreshTable()` updates the table display.
7. A confirmation message is shown.

## 6. Implemented System Functions

| Function | Responsibility | Layer |
|-----------|---------------|---------|
| `Guis()` | Creates and displays the graphical user interface | PyQt GUI |
| `refreshTable()` | Loads and displays records from the database table | PyQt GUI |
| `create()` | Collects user input and adds a new product record | PyQt GUI |
| `update()` | Modifies an existing product record | PyQt GUI |
| `delete()` | Removes a product record using its ID | PyQt GUI |
| `total()` | Calculates and displays the total stock quantity | PyQt GUI |
| `sql()` | Creates the database connection and warehouse table | Database |
| `save()` | Inserts a new record into the warehouse table | Database |
| `read()` | Retrieves all records from the warehouse table | Database |
| `update()` | Updates an existing database record | Database |
| `deletion()` | Deletes a database record | Database |
| `validate()` | Validates user input through polymorphic error checking | Validation |


## 7. Testing, Debugging, and Results

### 7.1 Test Environment

- Python version: Python 3.15.1
- PyQt version: 6.12.1
- Operating system: Windows 11
- SQLite database: `Warehouse.db`
- Test date: 12/01/2026

### 7.2 Sample Test Matrix

The **actual result** column below shows illustrative outcomes only. Students must replace it with observations from their own test runs and include screenshots or logs.

| Test ID | Feature / Scenario | Input or precondition | Expected result | Illustrative actual result | Status* |
|---|---|---|---|---|---|
| T01 | Create a negative ID data | -1 , Rice, 50 | Error item id cannot fo zero or below | Product did not appeared in table | Sample pass |
| T02 | Create a negative stock data | 3 , Rice, -1 | Error stock cannot fo zero or below | Product did not appeared in table | Sample pass |
| T03 | Create a valid data | 3, rice, 50 | Product appeared in the table | Sample Pass |
| T04 | Update the inputted value (3, rice,50) | 3, rice, 100 | Product Updated in the table | Sample Pass |
| T05 | Delete the previous test row | 3 | Product was deleted as intended | Sample Pass| 



\*Statuses are **demonstrations of how to write a report**, not verified execution results.

**Evidence placeholders:**

-  ![Errors](ErrorID.png) — rejected ID value
- ![Errors](ErrorStock.png) — rejected stock value
- ![Errors](Creation.png) — Accepted creation value
- ![Errors](Update.png) — Accepted Updated valie
- ![Errors](Deletept1.png) — successful deletion pt1
- ![Errors](Deletept2.png) — Successful deletion pt2

### 7.3 Sample Debugging Narrative

**Issue:** The first draft of the Food warehouse does not have a complete error handling and originally you could put a negative value on the ID when you shouldn't

**Investigation:** After checking the code that's responsible the stock.py never had a proper error handling.

**Correction:** instead the responisibility of stock was changed for error handling and the inputs was absorbed by the Warehouse class from Ordermain.py

**Verification to perform:** Forced and tried for both update and create button to put a negative value in the ID and was fixed.



## 8. Conclusion and Limitations

The Food Warehouse System successfully demonstrates the integration of Python, PyQt6, and SQLite in a desktop application. Object-oriented programming concepts such as encapsulation, inheritance, polymorphism, and abstraction were implemented through the system's classes. The application allows users to create, update, delete, and read the sql table and as well as calculate the total gross stock.

**Limitations**
- The system only supports a single-user environment.
- Product information is limited to ID, product name, and stock quantity.
- Search and Sorting features are not available.

## 9. References

- Pythong Software Foundation. *sqlite3 — DB-API 2.0 interface for SQLite databases*. https://docs.python.org/3/library/sqlite3.html
- W3schools. *w3schools SQL tutorial*. https://www.w3schools.com/sql/
- w3schools. *Python Polymorphism* https://www.w3schools.com/python/python_polymorphism.asp.




## Appendix A. Project Layout

```text
Warehouse Project/
├── OrderMain.py
├── Datastorage.py
├── Errors.py
├── Warehouse.db
└── Screenshot 2026-12-01 192042.png
```
## Appendix B. Screenshots

- ErrorID.png — Rejected ID value
- ErrorStock.png — Rejected stock value
- Creation.png — Successful product creation
- Update.png — Successful product update
- Deletept1.png — Delete operation (Step 1)
- Deletept2.png — Delete operation (Step 2)
