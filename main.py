import sys

from PyQt6.QtWidgets import (
    QApplication,
    QButtonGroup,
    QComboBox,
    QGridLayout,
    QLineEdit,
    QMainWindow,
    QTableView,
    QTabWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from modeloTabla import ModeloTabla


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        maia = QGridLayout()
        self.nombre_dni = [["Oscar", "Jua", "sdf"], ["392392f", "32342F", "3424G"]]
        datos = [
            ["Nome", "Dni", "Xenero", "Falecido"],
            ["Oscar", "39134F", "Masculino", False],
            ["Juae", "453123G", "Femenino", True],
        ]
        self.tabla = QTableView()
        self.tabla.setModel(ModeloTabla(datos))

        caixaV = QVBoxLayout()
        # grupo1 = QButtonGroup()
        # grupo1.setExclusive(True)
        cmbBox = QComboBox()
        cmbBox.addItems(self.nombre_dni[0])

        txtCuadro1 = QLineEdit()
        txtCuadro2 = QLineEdit()
        txtCuadro2.setEchoMode(QLineEdit.EchoMode.Password)
        txtCuadro1.textChanged.connect(self.txt_changed)
        txtCuadro2.textChanged.connect(self.txt_changed)
        cmbBox.currentIndexChanged.connect(
            lambda index: self.on_cmBox_currentIndexCahnged(index, cmbBox)
        )
        maia.addLayout(caixaV, 1, 0, 1, 1)
        self.txtAreaTexto = QTextEdit()
        caixaV.addWidget(txtCuadro1)
        caixaV.addWidget(txtCuadro2)
        clasificador = QTabWidget()
        clasificador.setTabPosition(QTabWidget.TabPosition.North)
        maia.addWidget(clasificador, 0, 1, 1, 1)
        maia.addWidget(self.txtAreaTexto, 1, 1, 1, 1)
        maia.addWidget(self.tabla, 0, 1, 1, 1)
        maia.addWidget(cmbBox, 2, 0, 1, 1)
        wid = QWidget()
        wid.setLayout(maia)
        self.setCentralWidget(wid)
        self.show()

    def txt_changed(self, text):
        self.txtAreaTexto.append(f"El valor de el texto es: {text}")

    def on_cmBox_currentIndexCahnged(self, indice, cmbBox):
        val = cmbBox.itemText(indice)
        dni = self.nombre_dni[1][indice]
        self.txtAreaTexto.append(
            f"Selecciono el valor {val} en indice {indice} con DNI {dni}"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    app.exec()
