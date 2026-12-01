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