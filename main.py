import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog
from PyQt6 import uic

ui = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>
 <widget class="QMainWindow" name="MainWindow">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>800</width>
    <height>600</height>
   </rect>
  </property>
  <property name="windowTitle">
   <string>Распределитель файлов</string>
  </property>
  <widget class="QWidget" name="centralwidget">
   <layout class="QHBoxLayout" name="horizontalLayout">
    <item>
     <widget class="QTextBrowser" name="text_browser"/>
    </item>
   </layout>
  </widget>
  <widget class="QMenuBar" name="menubar">
   <property name="geometry">
    <rect>
     <x>0</x>
     <y>0</y>
     <width>800</width>
     <height>21</height>
    </rect>
   </property>
   <widget class="QMenu" name="menu">
    <property name="title">
     <string>Файл</string>
    </property>
    <addaction name="load_filee"/>
    <addaction name="save_filee"/>
   </widget>
   <widget class="QMenu" name="menu_2">
    <property name="title">
     <string>Распределить</string>
    </property>
    <addaction name="TXT"/>
    <addaction name="CSV"/>
    <addaction name="PNG"/>
    <addaction name="PY"/>
    <addaction name="action"/>
   </widget>
   <addaction name="menu"/>
   <addaction name="menu_2"/>
  </widget>
  <widget class="QStatusBar" name="statusbar"/>
  <action name="load_filee">
   <property name="text">
    <string>Открыть</string>
   </property>
  </action>
  <action name="save_filee">
   <property name="text">
    <string>Сохранить</string>
   </property>
  </action>
  <action name="TXT">
   <property name="text">
    <string>TXT</string>
   </property>
  </action>
  <action name="CSV">
   <property name="text">
    <string>CSV</string>
   </property>
  </action>
  <action name="PNG">
   <property name="text">
    <string>PNG</string>
   </property>
  </action>
  <action name="PY">
   <property name="text">
    <string>PY</string>
   </property>
  </action>
  <action name="action">
   <property name="text">
    <string>Другие</string>
   </property>
  </action>
 </widget>
 <resources/>
 <connections/>
</ui>
"""


class Distributor(QMainWindow):
    def __init__(self):
        super().__init__()
        f = io.StringIO(ui)
        uic.loadUi(f, self)

        self.files = []
        self.load_filee.triggered.connect(self.load_file)
        self.save_filee.triggered.connect(self.save_file)
        self.TXT.triggered.connect(lambda: self.spread(".txt"))
        self.CSV.triggered.connect(lambda: self.spread(".csv"))
        self.PNG.triggered.connect(lambda: self.spread(".png"))
        self.PY.triggered.connect(lambda: self.spread(".py"))
        self.action.triggered.connect(lambda: self.spread(""))

    def load_file(self):
        name_file, _ = QFileDialog.getOpenFileName(self, "Выбрать файл")
        if name_file:
            try:
                with open(name_file, "r", encoding="utf-8") as f:
                    self.files = [line.strip() for line in f.readlines() if line.strip()]
                self.text_browser.setText("<br>".join(self.files))
            except Exception as e:
                self.text_browser.setText(f"Ошибка при загрузке файла: {str(e)}")

    def save_file(self):
        name_file, _ = QFileDialog.getSaveFileName(self, "Сохранить файл")
        if name_file:
            try:
                text = self.text_browser.toPlainText()
                with open(name_file, "w", encoding="utf-8") as f:
                    f.write(text)
            except Exception as e:
                self.text_browser.setText(f"Ошибка при сохранении файла: {str(e)}")

    def spread(self, extension):
        if not hasattr(self, 'files') or not self.files:
            return

        if extension == "":
            common_extensions = ['.txt', '.csv', '.png', '.py']
            filtered_files = [
                file for file in self.files
                if not any(file.lower().endswith(ext) for ext in common_extensions)
            ]
        else:
            filtered_files = [
                file for file in self.files
                if file.lower().endswith(extension.lower())
            ]

        filtered_files.sort()

        if filtered_files:
            self.text_browser.setText("<br>".join(filtered_files))
        else:
            self.text_browser.setText("")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Distributor()
    window.show()
    sys.exit(app.exec())
