from PySide6.QtWidgets import QFrame, QLabel, QScrollArea, QVBoxLayout, QWidget


class HelpPage(QWidget):
    def __init__(self):
        super().__init__()

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(28, 20, 32, 28)
        layout.setSpacing(18)

        # Заголовок страницы
        header_box = QVBoxLayout()
        header_box.setSpacing(2)
        title_lbl = QLabel('Руководство пользователя', objectName='PageTitle')
        title_lbl.setProperty('class', 'PageTitle')
        desc_lbl = QLabel('Подробная справка по работе с разделами программы CyberGuard и Telegram-ботом', objectName='PageSubtitle')
        desc_lbl.setProperty('class', 'PageSubtitle')
        header_box.addWidget(title_lbl)
        header_box.addWidget(desc_lbl)
        layout.addLayout(header_box)

        # Карточка 1: Общее назначение
        layout.addWidget(self._make_section_card(
            '1. Назначение системы CyberGuard',
            'Программный комплекс предназначен для автоматического обнаружения компьютерных атак на уровне сетевого трафика (датасет NSL-KDD). '
            'Система разделяет все сетевые соединения на два класса:<br>'
            '• <b style="color: #059669;">Normal (0)</b> — легитимный, безопасный сетевой трафик.<br>'
            '• <b style="color: #E11D48;">Attack (1)</b> — вредоносная активность (DoS-атаки, сканирование портов, попытки взлома и др.).'
        ))

        # Карточка 2: Порядок работы по разделам
        layout.addWidget(self._make_section_card(
            '2. Работа с разделами Desktop-приложения',
            '<b>• Главная (Dashboard):</b> отображает выбранную сейчас модель машинного обучения, общую статистику последней проверки и круговую диаграмму угроз.<br><br>'
            '<b>• База данных:</b> позволяет просмотреть исходную структуру и значения выборок <code>kdd_test.csv</code> (боевые данные с новыми атаками) и <code>kdd_train.csv</code>.<br><br>'
            '<b>• Модели ИИ:</b> здесь доступны три заранее обученные модели — <i>MLP (Нейросеть)</i>, <i>KNN</i> и <i>Logistic Regression</i>. Выберите нужную модель в списке и нажмите <b>«Сделать активной моделью»</b>.<br><br>'
            '<b>• Классификация:</b><br>'
            '  — Во вкладке <i>«Пакетный анализ (CSV)»</i> выберите датасет, укажите число записей (от 100 до всего файла целиком) и нажмите <b>«Запустить классификацию»</b>. После расчёта можно выгрузить отчёт кнопкой <b>«Экспорт результатов»</b>.<br>'
            '  — Во вкладке <i>«Одиночный пакет»</i> введите параметры одного соединения вручную (протокол, сервис, флаг, байты) и получите моментальный вердикт.<br><br>'
            '<b>• Аналитика и OLAP:</b> сводное сравнение качества всех моделей, расшифровка матрицы ошибок активной модели, многомерный OLAP-куб (Протокол + Флаг) и графики корреляций.<br><br>'
            '<b>• Журнал аудита:</b> история всех запусков (сохраняется в SQLite). Поддерживает быстрый поиск по файлу или модели и очистку журнала.'
        ))

        # Карточка 3: Работа с Telegram-ботом
        layout.addWidget(self._make_section_card(
            '3. Удалённое управление через Telegram-бота',
            'Для удалённого анализа трафика предусмотрен Telegram-бот, подключающийся к общей бизнес-логике через защищённый REST API (<code>run_api.py</code> + <code>run_bot.py</code>).<br><br>'
            '<b>Основные команды бота:</b><br>'
            '• <code>/start</code> — главное меню с кнопками управления.<br>'
            '• <code>/status</code> — состояние сервера FastAPI и текущая активная модель.<br>'
            '• <code>/models</code> — список моделей с метриками и кнопками быстрого переключения.<br>'
            '• <code>/predict</code> — интерактивный выбор датасета и объёма выборки (100, 1000, 5000 или весь файл) с выводом отчёта в чат.<br>'
            '• <code>/history</code> — последние 5 проверок из базы данных.<br><br>'
            '<i>Примечание: доступ к боту ограничен белым списком пользователей (TELEGRAM_ALLOWED_USER_IDS в файле .env).</i>'
        ))

        layout.addStretch()
        scroll.setWidget(content)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll)

    def _make_section_card(self, title: str, html_body: str) -> QFrame:
        card = QFrame()
        card.setProperty('class', 'BentoCard')
        c_layout = QVBoxLayout(card)
        c_layout.setContentsMargins(24, 20, 24, 20)
        c_layout.setSpacing(10)

        t_lbl = QLabel(title, objectName='CardTitle')
        t_lbl.setProperty('class', 'CardTitle')
        c_layout.addWidget(t_lbl)

        body_lbl = QLabel(html_body)
        body_lbl.setWordWrap(True)
        body_lbl.setStyleSheet('color: #334155; font-size: 10pt; line-height: 1.7;')
        c_layout.addWidget(body_lbl)

        return card