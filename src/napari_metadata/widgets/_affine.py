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
    ):
        super().__init__(parent=parent)

        self._layer: Layer | None = None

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

        self._adjust_affine_cb = QCheckBox(text='Modify')
        self._adjust_affine_cb.setToolTip(
            'Adjust the Layer.affine using the widget'
        )
        self._affine_container_layout.addWidget(self._adjust_affine_cb)

    def bind_layer(self, layer: Layer) -> None:
        if self._layer is layer:
            return
        if self._layer is not None:
            self.unbind_layer()

        self._layer = layer
        self._layer.events.affine.connect(self._on_affine_changed)
        self._update_display()
        return

    def unbind_layer(self) -> None:
        if self._layer is not None:
            self._layer.events.affine.disconnect(self._on_affine_changed)
        self._layer = None
        return

    def _on_affine_changed(self) -> None:
        self._update_display()
        return

    def _update_display(self) -> None:
        if self._layer is not None:
            print(self._layer.affine)
        else:
            print('No layer to get arffine')
        return
