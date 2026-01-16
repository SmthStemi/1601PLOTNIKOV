import sys
import os
from tkinter import *
from tkinter import scrolledtext
from tkinter import ttk

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def show_text(text):
    for widget in center_frame.winfo_children():
        widget.destroy()
    text_area = scrolledtext.ScrolledText(center_frame, wrap=WORD, width=60, height=20)
    text_area.pack(fill=BOTH, expand=True, padx=10, pady=10)
    text_area.insert(END, text)
    text_area.config(state=DISABLED)

def show_image(file_path):
    try:
        for widget in center_frame.winfo_children():
            widget.destroy()
        full_path = resource_path(file_path)
        img = PhotoImage(file=full_path)
        show_image.current_image = img
        label = Label(center_frame, image=img)
        label.pack(pady=20)
    except Exception as e:
        show_text(f"Ошибка загрузки изображения: {str(e)}")

def select_device(device_name, menu_to_open):
    reset_button_styles()
    highlight_button(device_name)

    if device_name == "zamok":
        root.after(100, lambda: show_image("images/zamok.png"))
        devicesmenu2.invoke(0)
    elif device_name == "lampa":
        root.after(100, lambda: show_image("images/lampa.png"))
        devicesmenu3.invoke(0)
    elif device_name == "topka":
        root.after(100, lambda: show_image("images/topka.png"))
        devicesmenu4.invoke(0)
    elif device_name == "poliv":
        root.after(100, lambda: show_image("images/poliv.png"))
        devicesmenu5.invoke(0)

def reset_button_styles():
    zamok_btn.config(relief=RAISED, bg='SystemButtonFace')
    lampa_btn.config(relief=RAISED, bg='SystemButtonFace')
    topka_btn.config(relief=RAISED, bg='SystemButtonFace')
    poliv_btn.config(relief=RAISED, bg='SystemButtonFace')

def highlight_button(device_name):
    if device_name == "zamok":
        zamok_btn.config(relief=SUNKEN, bg='lightblue')
    elif device_name == "lampa":
        lampa_btn.config(relief=SUNKEN, bg='lightblue')
    elif device_name == "topka":
        topka_btn.config(relief=SUNKEN, bg='lightblue')
    elif device_name == "poliv":
        poliv_btn.config(relief=SUNKEN, bg='lightblue')

def create_tooltip(widget, text):
    def enter(event):
        tooltip = Toplevel(widget)
        tooltip.wm_overrideredirect(True)
        tooltip.wm_geometry(f"+{event.x_root+10}+{event.y_root+10}")
        label = Label(tooltip, text=text, background="yellow", relief="solid", borderwidth=1)
        label.pack()
        widget.tooltip = tooltip

    def leave(event):
        if hasattr(widget, 'tooltip'):
            widget.tooltip.destroy()
            delattr(widget, 'tooltip')

    widget.bind("<Enter>", enter)
    widget.bind("<Leave>", leave)

def show_device_image():
    current_device = get_current_device()
    if current_device == "zamok":
        show_image("images/zamok.png")
    elif current_device == "lampa":
        show_image("images/lampa.png")
    elif current_device == "topka":
        show_image("images/topka.png")
    elif current_device == "poliv":
        show_image("images/poliv.png")

def show_device_characteristics():
    current_device = get_current_device()
    if current_device == "zamok":
        show_text("Электрический замок (электромеханический замок, электрозамок) — это запирающее устройство, которое сочетает механический запирающий механизм с электронным управлением. Некоторые характеристики таких замков. Способ установки; накладные, врезные")
    elif current_device == "lampa":
        show_text("Умная лампочка (смарт-лампа) — это светодиодный источник света с модулем беспроводной связи (Wi-Fi или Bluetooth), который можно подключить к смартфону или системе «умного дома». В отличие от обычной лампы, такая лампочка управляется не только выключателем, но и через мобильное приложение или голосовые команды.")
    elif current_device == "topka":
        show_text("Умная система отопления — это система управления отоплением с учётом заданных пользователем параметров, чаще всего температуры и времени. Такие системы автоматизируют работу отопительной системы, позволяют дистанционно контролировать температуру и интегрироваться с другими элементами «умного дома».")
    elif current_device == "poliv":
        show_text("Автоматический полив растений — это система орошения, которая подаёт влагу растениям без участия человека. Такие системы применяются в садах, оранжереях, цветниках, теплицах, а также для орошения больших газонов. ")

def show_device_functions():
    current_device = get_current_device()
    if current_device == "zamok":
        show_text("Контроль доступа к помещениям без использования традиционного механического ключа.")
    elif current_device == "lampa":
        show_text("Подстраивание освещённости под ситуацию, Включение и выключение в заданное время, Создание зон с более тусклым или ярким освещением, Смена яркости и теплоты света по команде.")
    elif current_device == "topka":
        show_text("Автоматизация и управление отоплением через центральный контроллер, Использование датчиков и сенсоров для оптимального контроля температуры, Возможность удалённого управления отоплением через мобильные приложения, Энергоэффективность и снижение затрат на отопление, Повышение комфорта и индивидуальные настройки температуры для каждой зоны дома.")
    elif current_device == "poliv":
        show_text("Полив без участия пользователя, Нужное количество влаги для каждого растения, Экономичное потребление воды, Контроль уровня влаги в почве.")

def get_current_device():
    if zamok_btn.cget("relief") == SUNKEN:
        return "zamok"
    elif lampa_btn.cget("relief") == SUNKEN:
        return "lampa"
    elif topka_btn.cget("relief") == SUNKEN:
        return "topka"
    elif poliv_btn.cget("relief") == SUNKEN:
        return "poliv"
    return "zamok"

root = Tk()
root.title("Умный дом")
root.geometry("1300x900")

mainmenu = Menu(root)
root.config(menu=mainmenu)

main_container = Frame(root)
main_container.pack(fill=BOTH, expand=True, padx=5, pady=5)

center_frame = Frame(main_container, bg='white', relief=SOLID, borderwidth=1)
center_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 5))

right_panel = Frame(main_container, width=120, relief=SOLID, borderwidth=1)
right_panel.pack(side=RIGHT, fill=Y, padx=(5, 0))
right_panel.pack_propagate(False)

button_images = {}
try:
    button_images["zamok"] = PhotoImage(file=resource_path("images/zamok1.png")).subsample(3, 3)
    button_images["lampa"] = PhotoImage(file=resource_path("images/lampa1.png")).subsample(3, 3)
    button_images["topka"] = PhotoImage(file=resource_path("images/topka1.png")).subsample(3, 3)
    button_images["poliv"] = PhotoImage(file=resource_path("images/poliv1.png")).subsample(3, 3)
except:
    button_images = None

zamok_btn = Button(right_panel, image=button_images["zamok"] if button_images else None,
                   text="Замок" if not button_images else "", compound=TOP,
                   command=lambda: select_device("zamok", devicesmenu2))
zamok_btn.pack(pady=5, padx=5, fill=X)
create_tooltip(zamok_btn, "Электронный замок")

lampa_btn = Button(right_panel, image=button_images["lampa"] if button_images else None,
                   text="Лампочка" if not button_images else "", compound=TOP,
                   command=lambda: select_device("lampa", devicesmenu3))
lampa_btn.pack(pady=5, padx=5, fill=X)
create_tooltip(lampa_btn, "Умная лампочка")

topka_btn = Button(right_panel, image=button_images["topka"] if button_images else None,
                   text="Отопление" if not button_images else "", compound=TOP,
                   command=lambda: select_device("topka", devicesmenu4))
topka_btn.pack(pady=5, padx=5, fill=X)
create_tooltip(topka_btn, "Система отопления")

poliv_btn = Button(right_panel, image=button_images["poliv"] if button_images else None,
                   text="Полив" if not button_images else "", compound=TOP,
                   command=lambda: select_device("poliv", devicesmenu5))
poliv_btn.pack(pady=5, padx=5, fill=X)
create_tooltip(poliv_btn, "Автоматический полив")

bottom_panel = Frame(root, height=80, relief=SOLID, borderwidth=1)
bottom_panel.pack(side=BOTTOM, fill=X, pady=(5, 0))

bottom_panel.pack_propagate(False)

image_btn = Button(bottom_panel, text="Изображение",
                   command=show_device_image, width=20, height=2)
image_btn.pack(side=LEFT, padx=50, pady=10)
create_tooltip(image_btn, "Показать изображение устройства")

char_btn = Button(bottom_panel, text="Характеристики",
                  command=show_device_characteristics, width=20, height=2)
char_btn.pack(side=LEFT, padx=50, pady=10)
create_tooltip(char_btn, "Показать характеристики устройства")

func_btn = Button(bottom_panel, text="Функции",
                  command=show_device_functions, width=20, height=2)
func_btn.pack(side=LEFT, padx=50, pady=10)
create_tooltip(func_btn, "Показать функции устройства")

filemenu = Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Открыть")
filemenu.add_command(label="Сохранить")
filemenu.add_command(label="Выйти", command=root.quit)

devicesmenu = Menu(mainmenu, tearoff=0)

devicesmenu2 = Menu(devicesmenu, tearoff=0)
devicesmenu2.add_command(label="Изображение", command=lambda: [reset_button_styles(), highlight_button("zamok"), show_image("images/zamok.png")])
devicesmenu2.add_command(label="Характеристики", command=lambda: [reset_button_styles(), highlight_button("zamok"), show_text("Электрический замок (электромеханический замок, электрозамок) — это запирающее устройство, которое сочетает механический запирающий механизм с электронным управлением. Некоторые характеристики таких замков. Способ установки; накладные, врезные")])
devicesmenu2.add_command(label="Функции", command=lambda: [reset_button_styles(), highlight_button("zamok"), show_text("Контроль доступа к помещениям без использования традиционного механического ключа.")])

devicesmenu3 = Menu(devicesmenu, tearoff=0)
devicesmenu3.add_command(label="Изображение", command=lambda: [reset_button_styles(), highlight_button("lampa"), show_image("images/lampa.png")])
devicesmenu3.add_command(label="Характеристики", command=lambda: [reset_button_styles(), highlight_button("lampa"), show_text("Умная лампочка (смарт-лампа) — это светодиодный источник света с модулем беспроводной связи (Wi-Fi или Bluetooth), который можно подключить к смартфону или системе «умного дома». В отличие от обычной лампы, такая лампочка управляется не только выключателем, но и через мобильное приложение или голосовые команды.")])
devicesmenu3.add_command(label="Функции", command=lambda: [reset_button_styles(), highlight_button("lampa"), show_text("Подстраивание освещённости под ситуацию, Включение и выключение в заданное время, Создание зон с более тусклым или ярким освещением, Смена яркости и теплоты света по команде.")])

devicesmenu4 = Menu(devicesmenu, tearoff=0)
devicesmenu4.add_command(label="Изображение", command=lambda: [reset_button_styles(), highlight_button("topka"), show_image("images/topka.png")])
devicesmenu4.add_command(label="Характеристики", command=lambda: [reset_button_styles(), highlight_button("topka"), show_text("Умная система отопления — это система управления отоплением с учётом заданных пользователем параметров, чаще всего температуры и времени. Такие системы автоматизируют работу отопительной системы, позволяют дистанционно контролировать температуру и интегрироваться с другими элементами «умного дома».")])
devicesmenu4.add_command(label="Функции", command=lambda: [reset_button_styles(), highlight_button("topka"), show_text("Автоматизация и управление отоплением через центральный контроллер, Использование датчиков и сенсоров для оптимального контроля температуры, Возможность удалённого управления отоплением через мобильные приложения, Энергоэффективность и снижение затрат на отопление, Повышение комфорта и индивидуальные настройки температуры для каждой зоны дома.")])

devicesmenu5 = Menu(devicesmenu, tearoff=0)
devicesmenu5.add_command(label="Изображение", command=lambda: [reset_button_styles(), highlight_button("poliv"), show_image("images/poliv.png")])
devicesmenu5.add_command(label="Характеристики", command=lambda: [reset_button_styles(), highlight_button("poliv"), show_text("Автоматический полив растений — это система орошения, которая подаёт влагу растениям без участия человека. Такие системы применяются в садах, оранжереях, цветниках, теплицах, а также для орошения больших газонов. ")])
devicesmenu5.add_command(label="Функции", command=lambda: [reset_button_styles(), highlight_button("poliv"), show_text("Полив без участия пользователя, Нужное количество влаги для каждого растения, Экономичное потребление воды, Контроль уровня влаги в почве.")])

devicesmenu.add_cascade(label="Эл.замок", menu=devicesmenu2)
devicesmenu.add_cascade(label="Умная лампочка", menu=devicesmenu3)
devicesmenu.add_cascade(label="Система отопления", menu=devicesmenu4)
devicesmenu.add_cascade(label="Автоматический полив растений", menu=devicesmenu5)

instrmenu = Menu(mainmenu, tearoff=0)
instrmenu.add_command(label="Эл.замок", command=lambda: [reset_button_styles(), highlight_button("zamok"), show_text("Вводи код и нажимай #, прикладывай ключ-таблетку или карту к считывателю, дождись звукового сигнала и зеленого света, затем открывай дверь ручкой; закрывай — замок заблокируется сам; следи за зарядом батареи и не передавай свой код.")])
instrmenu.add_command(label="Умная лампочка", command=lambda: [reset_button_styles(), highlight_button("lampa"), show_text("Вкрути лампочку в патрон, скачай приложение производителя, подключись к Wi-Fi лампы через настройки телефона, добав её в приложение, создай сценарии, управляй голосом или со смартфона.")])
instrmenu.add_command(label="Система отопления", command=lambda: [reset_button_styles(), highlight_button("topka"), show_text("Настрой термостат или котел на нужную температуру, используй расписание по времени суток и дням недели для экономии, для удалённого управления подключи систему к Wi-Fi через приложение, регулируй отопление со смартфона из любой точки.")])
instrmenu.add_command(label="Автоматический полив растений", command=lambda: [reset_button_styles(), highlight_button("poliv"), show_text("Установи контроллер полива, подключи шланги и капельницы или дождеватели, задай расписание (время, длительность, дни), для умного управления подключи Wi-Fi-модуль, регулируй полив удалённо через приложение, учитывая погоду.")])

helpmenu = Menu(mainmenu, tearoff=0)

mainmenu.add_cascade(label="Файл", menu=filemenu)
mainmenu.add_cascade(label="Устройства", menu=devicesmenu)
mainmenu.add_cascade(label="Инструкция", menu=instrmenu)
mainmenu.add_cascade(label="Помощь", menu=helpmenu)

root.mainloop()
