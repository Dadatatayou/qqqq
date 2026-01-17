from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Умный дом - Система мониторинга")
root.geometry("1200x800")
root.configure(bg='#f0f0f0')

# Загрузка изображений
try:
    kamera_image = PhotoImage(file="kamera1.png")
    kamera_image2 = PhotoImage(file="kamera2.png")
    arduino_nano_image = PhotoImage(file="arduino.png")  # Переименовано
    stm_image = PhotoImage(file="stm.png")
    dd_image = PhotoImage(file="dd1.png")
    dd_image2 = PhotoImage(file="dd2.png")
    termo_image = PhotoImage(file="termo1.png")
    termo_image2 = PhotoImage(file="termo2.png")
except Exception as e:
    print(f"Ошибка загрузки изображений: {e}")

# Функция для отображения изображений
def show_image(image):
    new_window = Toplevel(root)
    new_window.geometry("900x600")
    new_window.title("Изображение устройства")
    new_window.configure(bg='white')

    # Центрирование окна
    new_window.update_idletasks()
    width = new_window.winfo_width()
    height = new_window.winfo_height()
    x = (new_window.winfo_screenwidth() // 2) - (width // 2)
    y = (new_window.winfo_screenheight() // 2) - (height // 2)
    new_window.geometry(f'{width}x{height}+{x}+{y}')

    image_label = Label(new_window, image=image, bg='white')
    image_label.pack(expand=True, padx=20, pady=20)

    Button(new_window, text="Закрыть", command=new_window.destroy,
           bg='#3498db', fg='white', font=("Arial", 10)).pack(pady=10)

# Функции для отображения изображений
def show_camera_image():
    show_image(kamera_image)

def show_camera_image2():
    show_image(kamera_image2)

def show_arduino_nano_image():
    show_image(arduino_nano_image)

def show_stm_image():
    show_image(stm_image)

def show_dd_image():
    show_image(dd_image)

def show_dd_image2():
    show_image(dd_image2)

def show_termo_image():
    show_image(termo_image)

def show_termo_image2():
    show_image(termo_image2)

# Улучшенная функция для отображения характеристик
def show_specifications(device_type, text):
    spec_window = Toplevel(root)
    spec_window.title(f"Характеристики - {device_type}")
    spec_window.geometry("700x500")
    spec_window.configure(bg='#ecf0f1')

    # Центрирование окна
    spec_window.update_idletasks()
    width = spec_window.winfo_width()
    height = spec_window.winfo_height()
    x = (spec_window.winfo_screenwidth() // 2) - (width // 2)
    y = (spec_window.winfo_screenheight() // 2) - (height // 2)
    spec_window.geometry(f'{width}x{height}+{x}+{y}')

    # Заголовок
    title_label = Label(spec_window, text=device_type.upper(),
                        font=("Arial", 14, "bold"),
                        bg='#ecf0f1', fg='#2c3e50')
    title_label.pack(pady=10)

    # Текстовое поле с прокруткой
    text_frame = Frame(spec_window, bg='#ecf0f1')
    text_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

    text_widget = Text(text_frame, wrap=WORD, font=("Courier New", 11),
                       bg='white', fg='#2c3e50', relief=SUNKEN, bd=2)
    scrollbar = Scrollbar(text_frame, command=text_widget.yview)
    text_widget.configure(yscrollcommand=scrollbar.set)

    text_widget.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    # Вставка текста
    text_widget.insert(1.0, text)
    text_widget.config(state=DISABLED)

    # Кнопка закрытия
    Button(spec_window, text="Закрыть", command=spec_window.destroy,
           bg='#95a5a6', fg='white', font=("Arial", 10),
           padx=20, pady=5).pack(pady=10)

# Характеристики устройств (улучшенные)
video_camera_spec = """ВИДЕОКАМЕРА:

• Назначение: Видеонаблюдение
• Разрешение: Full HD (1920x1080)
• Частота кадров: 30 FPS
• Тип: Цифровая IP-камера
• Ночное видение: Да (ИК-подсветка до 30м)
• Подключение: Ethernet, Wi-Fi
• Запись: MicroSD, облако
• Питание: PoE, 12V DC
• Защита: IP67
• Температура: -20°C...+50°C"""

ir_camera_spec = """ИНФРАКРАСНАЯ КАМЕРА (ТЕРМОВИЗОР):

• Назначение: Тепловизионный мониторинг
• Диапазон: 8-14 мкм (LWIR)
• Тепловое разрешение: 160x120 / 320x240
• Дальность: до 30 м
• Точность: ±2°C или ±2%
• Частота кадров: 9 Гц / 25 Гц
• Режимы: Белый горячий, Черный горячий
• Питание: 12V DC, PoE
• Интерфейсы: USB, Ethernet, Wi-Fi
• Защита: IP67"""

arduino_nano_ble_spec = """ARDUINO NANO 33 BLE:

• Назначение: IoT устройства, носимые устройства
• Микроконтроллер: Nordic nRF52840
• Ядро: ARM Cortex-M4 64 MHz
• Память: 1MB Flash, 256KB RAM
• Bluetooth: BLE 5.0
• Встроенные датчики:
  - 9-осевой IMU (LSM9DS1)
  - Барометр/термометр (LPS22HB)
  - Влажность (HTS221)
  - Геомагнитный (LSM303AGR)
  - RGB и жесты (APDS9960)
• Напряжение: 3.3V
• Цифровые пины: 14 (8 PWM)
• Аналоговые пины: 8 (12-bit ADC)
• Интерфейсы: UART, I2C, SPI
• Размеры: 45x18 мм"""

stm_spec = """STM32 (CORTEX-M SERIES):

• Назначение: Промышленные и IoT приложения
• Серии: STM32F0/F1/F3/F4/F7/H7
• Ядро: ARM Cortex-M0/M3/M4/M7
• Частота: до 480 MHz
• Память: 16KB - 2MB Flash, 4KB - 1MB RAM
• Периферия: USB, Ethernet, CAN, I2S
• Аналоговые модули:
  - 12-бит/16-бит ADC (до 5 MSPS)
  - 12-бит DAC
• Питание: 1.7V - 3.6V
• Температура: -40°C...+125°C"""

ultrasonic_dd_spec = """УЛЬТРАЗВУКОВЫЕ ДАТЧИКИ ДВИЖЕНИЯ:

• Принцип: Измерение времени пролёта (ToF)
• Модель: HC-SR04 / HC-SR501
• Дальность: 2 см - 4 м
• Точность: ±3 мм
• Угол: 15°-30°
• Частота: 40 кГц
• Время ответа: < 50 мс
• Питание: 5V DC
• Выход: Цифровой (TTL)
• Температура: -15°C...+70°C
• Регулировка: Чувствительность, задержка"""

microwave_dd_spec = """МИКРОВОЛНОВЫЕ ДАТЧИКИ ДВИЖЕНИЯ:

• Принцип: Допплеровский эффект
• Частота: 5.8 ГГц (ISM диапазон)
• Дальность: до 20 м
• Угол: 360° / 120°
• Проникает через: неметаллические материалы
• Чувствительность: Регулируемая
• Задержка: 5 сек - 30 мин
• Иммунитет к помехам: Не реагирует на свет, пыль
• Питание: 12V DC / 24V AC
• Выход: Релейный, NPN транзистор
• Потребление: < 1 Вт"""

electronic_termo_spec = """ЦИФРОВОЙ ТЕРМОМЕТР:

• Тип: Электронный с LCD дисплеем
• Диапазон: -50°C...+150°C
• Точность: ±0.5°C
• Разрешение: 0.1°C
• Детектор: Терморезистор (NTC/PTC)
• Время отклика: < 10 сек
• Память: мин/макс значения
• Питание: Батарея CR2032 (2 года)
• Водонепроницаемость: IP67
• Функции: Будильник, подсветка, Bluetooth"""

infrared_termo_spec = """ИНФРАКРАСНЫЙ ТЕРМОМЕТР (ПИРОМЕТР):

• Тип: Бесконтактный
• Диапазон: -32°C...+380°C
• Оптическое разрешение: 12:1 (D:S)
• Точность: ±1.5°C или ±1.5%
• Спектральный диапазон: 8-14 мкм
• Время отклика: < 500 мс
• Эмиссионность: Настраиваемая (0.1-1.0)
• Лазерный целеуказатель: Да
• Питание: 9V батарея
• Память: До 99 измерений
• Интерфейс: USB"""

# Функции для отображения характеристик
def show_video_camera_spec():
    show_specifications("Видеокамера", video_camera_spec)

def show_ir_camera_spec():
    show_specifications("ИК-камера", ir_camera_spec)

def show_arduino_nano_spec():
    show_specifications("Arduino Nano 33 BLE", arduino_nano_ble_spec)

def show_stm_spec():
    show_specifications("STM32", stm_spec)

def show_ultrasonic_spec():
    show_specifications("Ультразвуковые датчики", ultrasonic_dd_spec)

def show_microwave_spec():
    show_specifications("Микроволновые датчики", microwave_dd_spec)

def show_electronic_termo_spec():
    show_specifications("Электронный термометр", electronic_termo_spec)

def show_infrared_termo_spec():
    show_specifications("Инфракрасный термометр", infrared_termo_spec)

# Создание главного меню
mainmenu = Menu(root, bg='#2c3e50', fg='white', font=("Arial", 10))
root.config(menu=mainmenu)

# Меню Файл
filemenu = Menu(mainmenu, tearoff=0, bg='#34495e', fg='white')
mainmenu.add_cascade(label="Файл", menu=filemenu)
filemenu.add_command(label="Новый проект")
filemenu.add_command(label="Открыть...")
filemenu.add_command(label="Сохранить...")
filemenu.add_separator()
filemenu.add_command(label="Выход", command=root.quit)

# Меню Изображение
picturemenu = Menu(mainmenu, tearoff=0, bg='#34495e', fg='white')
mainmenu.add_cascade(label="Изображение", menu=picturemenu)

# Подменю Камеры
camera_submenu = Menu(picturemenu, tearoff=0, bg='#34495e', fg='white')
picturemenu.add_cascade(label="Камеры", menu=camera_submenu)
camera_submenu.add_command(label="Видеокамера", command=show_camera_image)
camera_submenu.add_command(label="ИК-камера", command=show_camera_image2)

# Подменю Микроконтроллеры
mcu_submenu = Menu(picturemenu, tearoff=0, bg='#34495e', fg='white')
picturemenu.add_cascade(label="Микроконтроллеры", menu=mcu_submenu)
mcu_submenu.add_command(label="Arduino Nano 33 BLE", command=show_arduino_nano_image)
mcu_submenu.add_command(label="STM32", command=show_stm_image)

# Подменю Датчики движения
sensor_submenu = Menu(picturemenu, tearoff=0, bg='#34495e', fg='white')
picturemenu.add_cascade(label="Датчики движения", menu=sensor_submenu)
sensor_submenu.add_command(label="Ультразвуковые", command=show_dd_image)
sensor_submenu.add_command(label="Микроволновые", command=show_dd_image2)

# Подменю Термометры
thermo_submenu = Menu(picturemenu, tearoff=0, bg='#34495e', fg='white')
picturemenu.add_cascade(label="Термометры", menu=thermo_submenu)
thermo_submenu.add_command(label="Цифровой", command=show_termo_image)
thermo_submenu.add_command(label="Инфракрасный", command=show_termo_image2)

# Меню Характеристики
specificationsmenu = Menu(mainmenu, tearoff=0, bg='#34495e', fg='white')
mainmenu.add_cascade(label="Характеристики", menu=specificationsmenu)

# Подменю характеристик Камеры
camera_specs_submenu = Menu(specificationsmenu, tearoff=0, bg='#34495e', fg='white')
specificationsmenu.add_cascade(label="Камеры", menu=camera_specs_submenu)
camera_specs_submenu.add_command(label="Видеокамера", command=show_video_camera_spec)
camera_specs_submenu.add_command(label="ИК-камера", command=show_ir_camera_spec)

# Подменю характеристик Микроконтроллеры
mcu_specs_submenu = Menu(specificationsmenu, tearoff=0, bg='#34495e', fg='white')
specificationsmenu.add_cascade(label="Микроконтроллеры", menu=mcu_specs_submenu)
mcu_specs_submenu.add_command(label="Arduino Nano 33 BLE", command=show_arduino_nano_spec)
mcu_specs_submenu.add_command(label="STM32", command=show_stm_spec)

# Подменю характеристик Датчики движения
sensor_specs_submenu = Menu(specificationsmenu, tearoff=0, bg='#34495e', fg='white')
specificationsmenu.add_cascade(label="Датчики движения", menu=sensor_specs_submenu)
sensor_specs_submenu.add_command(label="Ультразвуковые", command=show_ultrasonic_spec)
sensor_specs_submenu.add_command(label="Микроволновые", command=show_microwave_spec)

# Подменю характеристик Термометры
thermo_specs_submenu = Menu(specificationsmenu, tearoff=0, bg='#34495e', fg='white')
specificationsmenu.add_cascade(label="Термометры", menu=thermo_specs_submenu)
thermo_specs_submenu.add_command(label="Цифровой", command=show_electronic_termo_spec)
thermo_specs_submenu.add_command(label="Инфракрасный", command=show_infrared_termo_spec)

# Меню Справка
helpmenu = Menu(mainmenu, tearoff=0, bg='#34495e', fg='white')
mainmenu.add_cascade(label="Справка", menu=helpmenu)
helpmenu.add_command(label="О программе")
helpmenu.add_command(label="Документация")

# Создание главного интерфейса в основном окне
main_frame = Frame(root, bg='#f0f0f0')
main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

# Заголовок
title_label = Label(main_frame,
                    text="СИСТЕМА МОНИТОРИНГА УМНОГО ДОМА",
                    font=("Arial", 20, "bold"),
                    bg='#f0f0f0',
                    fg='#2c3e50')
title_label.pack(pady=(0, 20))

# Описание
description = """
Выберите устройство из меню для просмотра изображений и технических характеристик.
Используйте меню для навигации по разделам системы.
"""
desc_label = Label(main_frame, text=description,
                   font=("Arial", 11),
                   bg='#f0f0f0',
                   fg='#34495e',
                   justify=LEFT)
desc_label.pack(pady=(0, 30))

# Фрейм для кнопок быстрого доступа
quick_access_frame = Frame(main_frame, bg='#f0f0f0')
quick_access_frame.pack(pady=10)

# Кнопки быстрого доступа к характеристикам
Label(quick_access_frame, text="Быстрый доступ к характеристикам:",
      font=("Arial", 12, "bold"),
      bg='#f0f0f0',
      fg='#2c3e50').pack(pady=(0, 10))

# Создание кнопок в сетке
buttons_grid = Frame(quick_access_frame, bg='#f0f0f0')
buttons_grid.pack()

# Первый ряд кнопок
row1 = Frame(buttons_grid, bg='#f0f0f0')
row1.pack(pady=5)

Button(row1, text="Arduino Nano 33 BLE",
       command=show_arduino_nano_spec,
       bg='#3498db', fg='white',
       font=("Arial", 10),
       padx=15, pady=8).pack(side=LEFT, padx=5)

Button(row1, text="Видеокамера",
       command=show_video_camera_spec,
       bg='#2ecc71', fg='white',
       font=("Arial", 10),
       padx=15, pady=8).pack(side=LEFT, padx=5)

Button(row1, text="Ультразвуковой датчик",
       command=show_ultrasonic_spec,
       bg='#e74c3c', fg='white',
       font=("Arial", 10),
       padx=15, pady=8).pack(side=LEFT, padx=5)

# Второй ряд кнопок
row2 = Frame(buttons_grid, bg='#f0f0f0')
row2.pack(pady=5)

Button(row2, text="ИК-камера",
       command=show_ir_camera_spec,
       bg='#9b59b6', fg='white',
       font=("Arial", 10),
       padx=15, pady=8).pack(side=LEFT, padx=5)

Button(row2, text="STM32",
       command=show_stm_spec,
       bg='#f39c12', fg='white',
       font=("Arial", 10),
       padx=15, pady=8).pack(side=LEFT, padx=5)

Button(row2, text="Цифровой термометр",
       command=show_electronic_termo_spec,
       bg='#1abc9c', fg='white',
       font=("Arial", 10),
       padx=15, pady=8).pack(side=LEFT, padx=5)

# Информационная панель
info_frame = Frame(main_frame, bg='#ecf0f1', relief=RAISED, bd=1)
info_frame.pack(fill=X, pady=30, padx=10)

info_text = """
Система включает 4 категории устройств:
1. Камеры наблюдения (видео и ИК)
2. Микроконтроллеры (Arduino Nano 33 BLE и STM32)
3. Датчики движения (ультразвуковые и микроволновые)
4. Термометры (цифровые и инфракрасные)

Для каждого устройства доступны:
• Изображение устройства
• Подробные технические характеристики
"""
info_label = Label(info_frame, text=info_text,
                   font=("Arial", 10),
                   bg='#ecf0f1',
                   fg='#2c3e50',
                   justify=LEFT)
info_label.pack(padx=20, pady=20)

# Статусная строка
status_frame = Frame(root, bg='#2c3e50', height=30)
status_frame.pack(side=BOTTOM, fill=X)

status_label = Label(status_frame,
                     text="Готово. Выберите устройство из меню",
                     bg='#2c3e50',
                     fg='white',
                     font=("Arial", 9))
status_label.pack(side=LEFT, padx=10)

# Функция для обновления статуса
def update_status(text):
    status_label.config(text=text)

# Привязка событий к обновлению статуса
root.bind_all("<<MenuSelect>>", lambda e: update_status("Меню открыто"))

root.mainloop()