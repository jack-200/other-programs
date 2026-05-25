import json
import os
import sys

import PySide6.QtCore
import PySide6.QtWidgets

import core as c

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(SCRIPT_DIR, "pdf_img_tools_settings.json")
widget = None
status_field = None
current_input_value = ""
target_directory = ""


def get_input():
    global current_input_value
    return str(current_input_value) if current_input_value else False


def load_last_dir():
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH) as f:
                data = json.load(f)
                return data.get("last_dir", "")
        except Exception:
            pass
    return ""


def save_last_dir(path):
    try:
        with open(CONFIG_PATH, "w") as f:
            json.dump({"last_dir": path}, f)
    except Exception:
        pass


class PhotoPdfToolsApp(PySide6.QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        global target_directory
        target_directory = load_last_dir()
        if not target_directory:
            target_directory = c.ensure_folder("")
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("PDF and Image Tools")
        self.resize(850, 450)
        self.setMinimumHeight(450)
        self.setFocusPolicy(PySide6.QtCore.Qt.FocusPolicy.ClickFocus)

        main_layout = PySide6.QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(5, 5, 5, 5)
        main_layout.setSpacing(5)

        self._initialize_status_field()
        config_layout = self._create_configuration_row()
        tools_layout = self._create_tools_section()

        main_layout.addLayout(config_layout)
        main_layout.addLayout(tools_layout)
        main_layout.addWidget(self.status_field)

        self.dir_input.textChanged.connect(self.update_dir)

        self._setup_keyboard_navigation_and_layout_stretches(main_layout)
        self._apply_theme_styling()

    def _initialize_status_field(self):
        global status_field
        self.status_field = PySide6.QtWidgets.QTextEdit("Program Idle")
        self.status_field.setReadOnly(True)
        self.status_field.setMinimumHeight(60)
        self.status_field.setSizePolicy(
            PySide6.QtWidgets.QSizePolicy.Policy.Expanding,
            PySide6.QtWidgets.QSizePolicy.Policy.Expanding
        )
        self.status_field.document().setDocumentMargin(4)
        status_field = self.status_field
        c.status_field = self.status_field

    def _create_configuration_row(self):
        config_layout = PySide6.QtWidgets.QHBoxLayout()
        config_layout.setContentsMargins(0, 0, 0, 0)
        config_layout.setSpacing(5)

        dir_label = PySide6.QtWidgets.QLabel("Target Directory:")
        self.dir_input = PySide6.QtWidgets.QLineEdit()
        self.dir_input.setText(target_directory)
        
        self.browse_btn = PySide6.QtWidgets.QPushButton("Browse...")
        self.browse_btn.setObjectName("browse_btn")
        self.browse_btn.setFocusPolicy(PySide6.QtCore.Qt.FocusPolicy.StrongFocus)
        self.browse_btn.clicked.connect(self.browse_folder)

        input_label = PySide6.QtWidgets.QLabel("Input Box:")
        self.input_field = PySide6.QtWidgets.QLineEdit()
        self.input_field.setPlaceholderText("Range/Password/Rename")
        self.input_field.textChanged.connect(self.update_input_value)
        self.input_field.setMinimumWidth(180)
        self.input_field.setMaximumWidth(280)

        config_layout.addWidget(dir_label)
        config_layout.addWidget(self.dir_input, 2)
        config_layout.addSpacing(10)
        config_layout.addWidget(input_label)
        config_layout.addWidget(self.input_field, 1)
        config_layout.addSpacing(10)
        config_layout.addWidget(self.browse_btn)

        return config_layout

    def _create_tools_section(self):
        tools_layout = PySide6.QtWidgets.QHBoxLayout()
        tools_layout.setSpacing(5)

        pdf_group = self._create_pdf_group()
        image_group = self._create_image_group()
        utils_group = self._create_utilities_group()

        tools_layout.addWidget(pdf_group)
        tools_layout.addWidget(image_group)
        tools_layout.addWidget(utils_group)
        return tools_layout

    def _create_pdf_group(self):
        pdf_group = PySide6.QtWidgets.QGroupBox("PDF Tools")
        pdf_group.setObjectName("pdf_group")
        pdf_grid = PySide6.QtWidgets.QGridLayout(pdf_group)
        pdf_grid.setContentsMargins(8, 4, 8, 8)
        pdf_grid.setSpacing(5)
        pdf_grid.setAlignment(PySide6.QtCore.Qt.AlignmentFlag.AlignTop)
        
        pdf_buttons = [
            ("Merge PDFs", lambda: c.merge_pdfs(target_directory)),
            ("Stitch PDFs", lambda: c.stitch_pdfs(target_directory)),
            ("Encrypt PDF", lambda: c.encrypt_pdf(target_directory)),
            ("Save Page Range", lambda: c.save_page_range(target_directory, 0, 0)),
            ("PDF to Image", lambda: c.pdf_to_image(target_directory)),
            ("Enhance Contrast", lambda: c.enhance_contrast(target_directory)),
        ]
        self.pdf_widgets = []
        for idx, (label, callback) in enumerate(pdf_buttons):
            btn = PySide6.QtWidgets.QPushButton(label)
            btn.clicked.connect(callback)
            btn.setSizePolicy(
                PySide6.QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                PySide6.QtWidgets.QSizePolicy.Policy.Fixed
            )
            btn.setFocusPolicy(PySide6.QtCore.Qt.FocusPolicy.StrongFocus)
            pdf_grid.addWidget(btn, idx // 2, idx % 2)
            self.pdf_widgets.append(btn)
        return pdf_group

    def _create_image_group(self):
        image_group = PySide6.QtWidgets.QGroupBox("Image Tools")
        image_group.setObjectName("image_group")
        image_grid = PySide6.QtWidgets.QGridLayout(image_group)
        image_grid.setContentsMargins(8, 4, 8, 8)
        image_grid.setSpacing(5)
        image_grid.setAlignment(PySide6.QtCore.Qt.AlignmentFlag.AlignTop)
        
        image_buttons = [
            ("Crop Images", lambda: c.crop_images(target_directory)),
            ("Merge Images", lambda: c.merge_images(target_directory)),
            ("Convert PNG ↔️ JPG", lambda: c.convert_between_png_jpg(target_directory)),
            ("Image to ICO", lambda: c.img_to_ico(target_directory)),
            ("Image to PDF", lambda: c.image_to_pdf(target_directory)),
            ("Get Image Colors", lambda: c.get_image_colors(target_directory)),
            ("Crop by 90%", lambda: c.crop_by_90(target_directory)),
            ("SVG WEBP to PNG", lambda: c.convert_svg_and_webp_to_png(target_directory)),
            ("Crop Solid Edges", lambda: c.crop_solid_edges(target_directory)),
            ("Split Tall Images", lambda: c.split_large_images(target_directory)),
        ]
        self.image_widgets = []
        for idx, (label, callback) in enumerate(image_buttons):
            btn = PySide6.QtWidgets.QPushButton(label)
            btn.clicked.connect(callback)
            btn.setSizePolicy(
                PySide6.QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                PySide6.QtWidgets.QSizePolicy.Policy.Fixed
            )
            btn.setFocusPolicy(PySide6.QtCore.Qt.FocusPolicy.StrongFocus)
            image_grid.addWidget(btn, idx // 2, idx % 2)
            self.image_widgets.append(btn)
        return image_group

    def _create_utilities_group(self):
        utils_group = PySide6.QtWidgets.QGroupBox("File Utilities")
        utils_group.setObjectName("utils_group")
        utils_grid = PySide6.QtWidgets.QGridLayout(utils_group)
        utils_grid.setContentsMargins(8, 4, 8, 8)
        utils_grid.setSpacing(5)
        utils_grid.setAlignment(PySide6.QtCore.Qt.AlignmentFlag.AlignTop)
        
        utils_buttons = [
            ("Resave Files", lambda: c.resave_files(target_directory)),
            ("Sanitize", lambda: c.sanitize(target_directory)),
            ("Print Info", lambda: c.print_info(target_directory)),
            ("Rename Files", lambda: c.rename_files(target_directory)),
            ("Duplicate Detector", lambda: c.duplicate_detector(target_directory)),
            ("Restart", c.restart_program),
            ("Quit", c.exit_program),
            ("Clear Log", self.status_field.clear),
        ]
        self.utils_widgets = []
        for idx, (label, callback) in enumerate(utils_buttons):
            btn = PySide6.QtWidgets.QPushButton(label)
            btn.clicked.connect(callback)
            btn.setSizePolicy(
                PySide6.QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                PySide6.QtWidgets.QSizePolicy.Policy.Fixed
            )
            btn.setFocusPolicy(PySide6.QtCore.Qt.FocusPolicy.StrongFocus)
            
            if label == "Restart":
                btn.setObjectName("restart_btn")
            elif label == "Quit":
                btn.setObjectName("quit_btn")
            elif label == "Clear Log":
                btn.setObjectName("clear_btn")

            if idx == 4:
                utils_grid.addWidget(btn, 2, 0, 1, 2)
            elif idx == 5:
                utils_grid.addWidget(btn, 3, 0)
            elif idx == 6:
                utils_grid.addWidget(btn, 3, 1)
            elif idx == 7:
                utils_grid.addWidget(btn, 4, 0, 1, 2)
            else:
                utils_grid.addWidget(btn, idx // 2, idx % 2)
            self.utils_widgets.append(btn)
        return utils_group

    def _setup_keyboard_navigation_and_layout_stretches(self, main_layout):
        widgets_for_tab = [self.dir_input, self.input_field, self.browse_btn]
        widgets_for_tab.extend(self.pdf_widgets)
        widgets_for_tab.extend(self.image_widgets)
        widgets_for_tab.extend(self.utils_widgets)
        
        for i in range(len(widgets_for_tab) - 1):
            self.setTabOrder(widgets_for_tab[i], widgets_for_tab[i+1])

        main_layout.setStretch(0, 0)
        main_layout.setStretch(1, 0)
        main_layout.setStretch(2, 1)

    def _apply_theme_styling(self):
        qss_path = os.path.join(SCRIPT_DIR, "style.qss")
        if os.path.exists(qss_path):
            try:
                with open(qss_path, "r", encoding="utf-8") as f:
                    self.setStyleSheet(f.read())
                    return
            except Exception:
                pass
        self.setStyleSheet("")

    def browse_folder(self):
        global target_directory
        selected_dir = PySide6.QtWidgets.QFileDialog.getExistingDirectory(
            self, "Select Target Directory", target_directory
        )
        if selected_dir:
            self.dir_input.setText(selected_dir)

    def update_dir(self, text):
        global target_directory
        target_directory = text
        save_last_dir(text)
        global status_field
        if status_field is not None:
            status_field.setText(f"Target directory changed to: {text}")

    def update_input_value(self, text):
        global current_input_value
        current_input_value = text
        c.input_text = text


def run_app():
    global widget
    app = PySide6.QtWidgets.QApplication(sys.argv)
    widget = PhotoPdfToolsApp()
    widget.show()
    sys.exit(app.exec())
