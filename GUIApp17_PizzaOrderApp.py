import os
os.system("cls")

import sys
from PyQt5 import QtWidgets,QtCore
from PyQt5.QtWidgets import QWidget,QApplication,QGridLayout,QScrollArea,QFrame,QLabel,QComboBox,QCheckBox,QLineEdit,QTextEdit,QPushButton,QMessageBox
from PyQt5.QtGui import QIcon,QFont,QPixmap,QTextOption
from PyQt5.QtCore import Qt

class MainWindow(QWidget):
    def makeLabel(self,caption,x,y,w,h,mode,pictfile):
        font = QFont("Courier New",16,False)
        font.setBold(True)
        temp = QLabel(caption,self)
        temp.setGeometry(x,y,w,h)
        if mode==1:
            font=QFont("verdana",20,False)
            font.setBold(True)
            temp.setFont(font)
            temp.setAlignment(Qt.AlignCenter)
        elif mode==2:
            font=QFont("courier new",14,False)
            font.setBold(True)
            temp.setFont(font)
        elif mode==3:
            font=QFont("courier new",10,False)
            font.setBold(True)
            temp.setFont(font)
        elif mode==4:
            temp.setStyleSheet("background:white;")
            temp.setPixmap(QPixmap(pictfile))
            temp.setScaledContents(True)

        temp.setParent(self.mainFrame)
        return temp

    def makeCheckBox(self,x,y,w,h):
        font = QFont("Courier New",12,False)
        font.setBold(True)
        temp = QCheckBox()
        temp.setGeometry(x,y,w,h)
        temp.setParent(self.mainFrame)
        return temp
    
    def makeComboBox(self,x,y,w,h,listitems):
        font = QFont("Courier New",12,False)
        font.setBold(True)
        temp = QComboBox(self)
        temp.addItems(listitems)
        temp.setFont(font)
        temp.setCurrentIndex(0)
        temp.setGeometry(x,y,w,h)
        temp.setStyleSheet("border:2px solid black;background:white;")
        temp.setParent(self.mainFrame)
        return temp
    
    def priceChange(self):
        source= self.sender()
        if source==self.cmbxSize[0]:
            self.lblPrice[0].setText("Rs. {:.2f}".format(self.price[0][self.cmbxSize[0].currentIndex()]))
        elif source==self.cmbxSize[1]:
            self.lblPrice[1].setText("Rs. {:.2f}".format(self.price[1][self.cmbxSize[1].currentIndex()]))
        elif source==self.cmbxSize[2]:
            self.lblPrice[2].setText("Rs. {:.2f}".format(self.price[2][self.cmbxSize[2].currentIndex()]))
        elif source==self.cmbxSize[3]:
            self.lblPrice[3].setText("Rs. {:.2f}".format(self.price[3][self.cmbxSize[3].currentIndex()]))
        self.billGenerate()
        return None
    
    def makeTextEdit(self,x,y,w,h):
        font = QFont("Courier New",14,False)
        font.setBold(True)
        temp = QTextEdit(self)
        temp.setFont(font)
        temp.setGeometry(x,y,w,h)
        temp.setAlignment(QtCore.Qt.AlignLeft)
        temp.setStyleSheet("border:2px solid black;background:white;")
        temp.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOn)
        temp.setWordWrapMode(QTextOption.NoWrap)
        temp.setParent(self.mainFrame)
        return temp

    def makeLineEdit(self,x,y,w,h):
        font = QFont("Courier New",16,False)
        font.setBold(True)
        temp = QLineEdit(self)
        temp.setFont(font)
        temp.setGeometry(x,y,w,h)
        temp.setAlignment(QtCore.Qt.AlignCenter)
        temp.setStyleSheet("border:2px solid black;background:white;")
        temp.setParent(self.mainFrame)
        return temp
    
    def makePushButton(self,caption,x,y,w,h):
        font = QFont("Verdana",10,False)
        font.setBold(True)
        temp = QPushButton(caption,self)
        temp.setFont(font)
        temp.setGeometry(x,y,w,h)
        temp.setStyleSheet("background:silver;")
        temp.setParent(self.mainFrame)
        return temp

    def recordData(self):
        QMessageBox.about(None,"Insert Confirm","Record Inserted Succesfully")
        return None
    
    def billGenerate(self):
        total = 0
        # self.lblTotal.setText(str(total))
        for idx in range(len(self.chkboxType)):
            if self.chkboxType[idx].isChecked():
                if idx < 4:
                    total += int(self.cmbxQty[idx].curentText())*self.price[idx][int(self.cmbxSize[idx].currentIndex())]
                else:
                    total += int(self.cmbxQty[idx].currentText())*self.price[idx]
        # self.lblTotal.setText("Rs.{:.2f}".format(total))
        return None

    def drawLine(self,x,y,w,h):
        line=QtWidgets.QFrame(self.mainFrame)
        line.setGeometry(QtCore.QRect(x,y,w,h))
        line.setFrameShape(QtWidgets.QFrame.HLine)
        return None
    
    def appExit(self):
        exit(0)

    def __init__(self):
        super().__init__()

        formLayout = QGridLayout()#grid on window
        formWidget = QWidget()
        formWidget.setLayout(formLayout)

        scrollArea = QScrollArea()#creating a scrollable area
        scrollArea.setWidget(formWidget)

        self.mainFrame = QFrame()#making panel above window
        self.mainFrame.setStyleSheet("background:pink;")
        self.mainFrame.setMinimumSize(800,1400)
        scrollArea.setWidget(self.mainFrame)

        mainLayout = QGridLayout()#making grid layout on scrollable area
        mainLayout.addWidget(scrollArea)
        self.setLayout(mainLayout)

        self.lblMainPlot=self.makeLabel("",0,0,560,150,4,os.path.dirname(__file__)+os.sep+"Pizza01.jpg")
        self.makeLabel("Pizza Order Form",90,150,350,40,1,"")
        self.makeLabel("Menu",20,190,60,30,2,"")
        self.drawLine(0,220,700,5)
        
        self.price=[[350,400,425],[325,375,400],[310,350,375],[300,340,370],60,60]
        self.qty=["1","2","3","4","5","6","7","8","9","10"]
        self.size=["small","medium","large"]
        self.extra=["none","extra ice"]
        self.options=["Normal","Pink"]
        self.hour=["AM","PM"]

        self.chkboxType=[]
        self.lblPrice=[]
        self.cmbxQty=[]
        self.cmbxSize=[]

# pizza 1
        self.chkboxType.append(self.makeCheckBox(10,270,20,30))
        self.makeLabel("",30,230,100,100,4,os.path.dirname(__file__)+os.sep+"Pizza02.jpg")
        self.makeLabel("Pizza Napolitan",130,230,300,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs. {:.2f}".format(self.price[0][0]),400,230,150,30,2,""))

        self.makeLabel("Ingredients will be written here:",130,260,350,30,3,"")
        self.makeLabel("Quantity:",130,290,85,30,3,"")
        self.cmbxQty.append(self.makeComboBox(220,290,100,30,self.qty))

        self.makeLabel("Size:",330,290,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(380,290,100,30,self.size))
        self.cmbxSize[0].currentIndexChanged.connect(self.priceChange)
        self.drawLine(0, 330, 700, 5)

# pizza 2
        self.chkboxType.append(self.makeCheckBox(10,380,20,30))
        self.makeLabel("",30,340,100,100,4,os.path.dirname(__file__)+os.sep+"Pizza03.jpg")
        self.makeLabel("Pizza Pepperoni",130,340,300,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs. {:.2f}".format(self.price[0][0]),400,340,150,30,2,""))

        self.makeLabel("Ingredients will be written here:",130,370,350,30,3,"")
        self.makeLabel("Quantity:",130,400,85,30,3,"")
        self.cmbxQty.append(self.makeComboBox(220,400,100,30,self.qty))

        self.makeLabel("Size:",330,400,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(380,400,100,30,self.size))
        self.cmbxSize[1].currentIndexChanged.connect(self.priceChange)
        self.drawLine(0, 440, 700, 5)

# pizza 3
        self.chkboxType.append(self.makeCheckBox(10,490,20,30))
        self.makeLabel("",30,450,100,100,4,os.path.dirname(__file__)+os.sep+"Pizza04.jpg")
        self.makeLabel("Pizza Mari Monti",130,450,300,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs. {:.2f}".format(self.price[0][0]),400,450,150,30,2,""))

        self.makeLabel("Ingredients will be written here:",130,480,350,30,3,"")
        self.makeLabel("Quantity:",130,510,85,30,3,"")
        self.cmbxQty.append(self.makeComboBox(220,510,100,30,self.qty))

        self.makeLabel("Size:",330,510,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(380,510,100,30,self.size))
        self.cmbxSize[1].currentIndexChanged.connect(self.priceChange)
        self.drawLine(0, 550, 700, 5)

# pizza 4
        self.chkboxType.append(self.makeCheckBox(10,600,20,30))
        self.makeLabel("",30,560,100,100,4,os.path.dirname(__file__)+os.sep+"Pizza05.jpg")
        self.makeLabel("Pizza Supreme",130,560,300,30,2,"")
        self.lblPrice.append(self.makeLabel("Rs. {:.2f}".format(self.price[0][0]),400,560,150,30,2,""))

        self.makeLabel("Ingredients will be written here:",130,590,350,30,3,"")
        self.makeLabel("Quantity:",130,620,85,30,3,"")
        self.cmbxQty.append(self.makeComboBox(220,620,100,30,self.qty))

        self.makeLabel("Size:",330,620,70,30,3,"")
        self.cmbxSize.append(self.makeComboBox(380,620,100,30,self.size))
        self.cmbxSize[1].currentIndexChanged.connect(self.priceChange)
        self.drawLine(0, 660, 700, 5)

# orange juice
        self.chkboxType.append(self.makeCheckBox(10, 710, 20, 30))
        self.makeLabel("",30, 670, 100, 100, 4, os.path.dirname(__file__)+os.sep+"Pizza06.jpg")
        self.makeLabel("Orange Juice",130, 670, 310, 30, 2,"")
        self.lblPrice.append(self.makeLabel("Rs. {:.2f}".format(self.price[4]), 400, 670, 160, 30, 2,""))

        self.makeLabel("Ingredients will be written here", 130, 700, 480, 30, 3,"")
        self.makeLabel("Quantity", 130, 730, 100, 30, 3,"")
        self.cmbxQty.append(self.makeComboBox(220, 730, 100, 30, self.qty))

        self.makeLabel("Size", 330, 730, 50, 30, 3,"")
        self.cmbxSize.append(self.makeComboBox(380, 730, 150, 30, self.extra))
        self.drawLine(0, 770, 700, 5)

#lemonade
        self.chkboxType.append(self.makeCheckBox(10, 820, 20, 30))
        self.makeLabel("",30, 780, 100, 100, 4, os.path.dirname(__file__)+os.sep+"Pizza07.jpg")
        self.makeLabel("Lemonade",130, 780, 310, 30, 2,"")
        self.lblPrice.append(self.makeLabel("Rs. {:.2f}".format(self.price[4]), 400, 780, 160, 30, 2,""))

        self.makeLabel("Ingredients will be written here", 130, 810, 480, 30, 3,"")
        self.makeLabel("Quantity", 130, 840, 100, 30, 3,"")
        self.cmbxQty.append(self.makeComboBox(220, 840, 100, 30, self.qty))

        self.makeLabel("Size", 330, 840, 50, 30, 3,"")
        self.cmbxSize.append(self.makeComboBox(380, 840, 150, 30, self.options))
        self.drawLine(0, 880, 700, 5)


#details
        self.makeLabel("Name",10,930,70,30,2,"")
        self.FName = self.makeLineEdit(10,960,200,30)
        self.LName = self.makeLineEdit(250,960,200,30)
        self.makeLabel("FName",10,990,70,30,3,"")
        self.makeLabel("LName",250,990,70,30,3,"")

        self.makeLabel("Email",10,1020,70,30,2,"")
        self.EMail = self.makeLineEdit(10,1050,200,30)

        self.makeLabel("Phone",250,1020,70,30,2,"")
        self.Phone = self.makeLineEdit(250,1050,200,30)

        self.makeLabel("example@example.com",10,1080,170,30,3,"")

        self.makeLabel("Pickup Date",10,1110,180,30,2,"")
        self.pickupDate = self.makeLineEdit(10,1140,200,30)
        self.pickupDate.setPlaceholderText("dd-mm-yyyy")

        self.makeLabel("Pickup Time",250,1110,180,30,2,"")
        self.pickupTime = self.makeLineEdit(250,1140,100,30)
        self.pickupTime.setPlaceholderText("HH:MM")
        self.ampm=self.makeComboBox(360,1140,90,30,self.hour)

        self.makeLabel("Additional Notes",10,1180,250,30,2,"")
        self.addlNote = self.makeTextEdit(10,1210,440,100)

        self.btnSubmit = self.makePushButton("Submit",86,1320,100,30)
        self.btnSubmit.clicked.connect(self.recordData)
        self.btnExit = self.makePushButton("Exit",272,1320,100,30)
        self.btnExit.clicked.connect(self.appExit)


    pass


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.setWindowTitle("Scrollable Form")
    window.setWindowIcon(QIcon(os.path.dirname(__file__)+os.sep+'item.jpg'))
    window.setFixedSize(700,900)
    window.setStyleSheet("background:white;")
    window.show()
    sys.exit(app.exec_())

