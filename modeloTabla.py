import typing

from PyQt6 import QtGui
from PyQt6.QtCore import QAbstractTableModel, QModelIndex, Qt


class ModeloTabla(QAbstractTableModel):
    def __init__(self, tabla):
        super().__init__()
        self.tabla = tabla

    def data(self, index: QModelIndex, role: int = ...) -> typing.Any:
        if role == Qt.ItemDataRole.DisplayRole:
            if self.tabla[index.row()][3] and index.row() != 0:
                if index.column() == 3:
                    if index.column():
                        return "🪦"
            if not self.tabla[index.row()][3] and index.row() != 0:
                if index.column() == 3:
                    if index.column():
                        return "🧬"
            return self.tabla[index.row()][index.column()]
        if role == Qt.ItemDataRole.BackgroundRole:
            if self.tabla[index.row()][2] == "Masculino":
                return QtGui.QColor("lightblue")
            elif self.tabla[index.row()][2] == "Femenino":
                return QtGui.QColor("pink")
        if role == Qt.ItemDataRole.ForegroundRole:
            if self.tabla[index.row()][3] and index.row() != 0:
                if index.column() == 3:
                    return QtGui.QColor("red")

    def rowCount(self, parent: QModelIndex = ...) -> int:
        return len(self.tabla)

    def columnCount(self, parent: QModelIndex = ...) -> int:
        return len(self.tabla[0]) if len(self.tabla) != 0 else 0
