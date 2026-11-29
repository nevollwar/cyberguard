import ctypes
import sys
from PySide6.QtCore import QSize
from PySide6.QtGui import QColor, QIcon, QPalette, QPixmap
from PySide6.QtWidgets import QApplication
from src.core.config import ensure_runtime_dirs, load_config
from src.core.logger import get_logger
from src.presentation.desktop.main_window import MainWindow


def build_app_icon(icon_path) -> QIcon:
    # Нарезаем картинку в стандартные размеры Windows
    icon = QIcon()
    base_pix = QPixmap(str(icon_path))
    if not base_pix.isNull():
        for size in (16, 24, 32, 48, 64, 128, 256):
            icon.addPixmap(base_pix.scaled(QSize(size, size)))
    return icon


def main():
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID('cyberguard.defense.desktop.1.0')
    except Exception:
        pass

    config = load_config()
    ensure_runtime_dirs(config)
    logger = get_logger('desktop')
    logger.info('Запуск Desktop-приложения CyberGuard')

    app = QApplication(sys.argv)
    app.setApplicationName('CyberGuard')
    app.setApplicationDisplayName('CyberGuard')

    # Загружаем иконку и передаем её и в приложение, и в главное окно
    icon_path = config.project_root / 'src' / 'presentation' / 'desktop' / 'logo.png'
    app_icon = build_app_icon(icon_path) if icon_path.exists() else QIcon()
    if not app_icon.isNull():
        app.setWindowIcon(app_icon)

    # Принудительная светлая палитра
    app.setStyle('Fusion')
    palette = QPalette()
    palette.setColor(QPalette.Window, QColor('#F4F6F9'))
    palette.setColor(QPalette.WindowText, QColor('#0F172A'))
    palette.setColor(QPalette.Base, QColor('#FFFFFF'))
    palette.setColor(QPalette.AlternateBase, QColor('#F8FAFC'))
    palette.setColor(QPalette.ToolTipBase, QColor('#FFFFFF'))
    palette.setColor(QPalette.ToolTipText, QColor('#0F172A'))
    palette.setColor(QPalette.Text, QColor('#0F172A'))
    palette.setColor(QPalette.Button, QColor('#FFFFFF'))
    palette.setColor(QPalette.ButtonText, QColor('#0F172A'))
    palette.setColor(QPalette.Highlight, QColor('#0F172A'))
    palette.setColor(QPalette.HighlightedText, QColor('#FFFFFF'))
    app.setPalette(palette)

    window = MainWindow()
    window.setWindowTitle('CyberGuard — Анализатор сетевой безопасности')
    if not app_icon.isNull():
        window.setWindowIcon(app_icon)
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()