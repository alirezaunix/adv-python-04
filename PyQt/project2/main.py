from PyQt5 import QtWidgets
from PyQt5 import uic

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        uic.loadUi("ui1.ui", self)
        self.balance=0
        for line in open("data.csv"):
            self.balance=self.balance+float(line[:line.index(",")])
        
        
        self.btnExit.clicked.connect(self.close)
        self.btnInsert.clicked.connect(self.dataInsert)
        self.btnBalance.clicked.connect(self.getBalance)
        
    def dataInsert(self):
        money=float(self.inMoney.text())
        if str(self.inType.currentText())=="Expanse":
            money=money*-1
        dt=self.inDate.dateTime().toString()
        with open("data.csv",'ta') as f1:
            f1.write(f"\n{money},{dt}")
        self.balance=self.balance+money
        

    def getBalance(self):
        self.inBalance.setText(str(self.balance))


if __name__=="__main__":
    app=QtWidgets.QApplication([])
    w=MainWindow()
    w.show()
    app.exec()