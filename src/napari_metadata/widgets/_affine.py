from napari.layers import Layer
from qtpy.QtWidgets import (
    QCheckBox,
    QHBoxLayout,
    QLabel,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)


class LayerAffineWidget(QWidget):
    def __init__(
        self,
        *,
        parent: QWidget | None = None,
        layer: Layer | None = None,
    ):
        super().__init__(parent=parent)

        self._layer: Layer | None = layer

        self._layout = QVBoxLayout()
        self._layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(self._layout)

        self._affne_title_container = QWidget(parent=self)
        self._layout.addWidget(self._affne_title_container)
        self._affine_container_layout = QHBoxLayout(
            self._affne_title_container
        )
        self._affine_container_layout.setContentsMargins(0, 0, 0, 0)
        self._affne_title_container.setLayout(self._affine_container_layout)

        self._matrix_label = QLabel('Affine matrix')
        self._affine_container_layout.addWidget(self._matrix_label)
        self._matrix_label.setSizePolicy(
            QSizePolicy(
                QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
            )
        )

        self._adjust_affine_cb = QCheckBox(self._affne_title_container)
        self._adjust_affine_cb.setToolTip(
            'Adjust the Layer.affine using the widget'
        )
        self._affine_container_layout.addWidget(self._adjust_affine_cb)
