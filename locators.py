register_form_input = ".//input" # Поля для ввода в форме регистрации
register_button = ".//button[text()='Зарегистрироваться']" # Кнопка Зарегистрироваться
incorrect_passwd_label = ".//p[text()='Некорректный пароль']" # Пометка Некорректный пароль
signin_form_input = ".//input" # Поля для ввода в форме входа
signin_button = ".//button[text()='Войти в аккаунт']" # Кнопка Войти в акканут
signin_button_login = ".//button[text()='Войти']" # Кнопка Войти в разделе login
order_button = ".//button[text()='Оформить заказ']" # Кнопка Оформить заказ на главной странице
account_button = ".//p[text()='Личный Кабинет']" # Кнопка Личный кабинет
signin_ref_register = ".//a[text()='Войти']" # Кнопка входа в форме регистрации (и в форме восстановления пароля)
save_button = ".//button[text()='Сохранить']" # Кнопка Сохранить в личном кабинете
constructor_button = ".//p[text()='Конструктор']/parent::*" # Кнопка Конструктор
active_constructor_link = ".//a[contains(@class, 'AppHeader_header__link_active')]" # Активная ссылка "Конструктор" (в фокусе)
logo_link = ".//div[contains(@class, 'AppHeader_header__logo')]" # Ссылка логотип
logout_button = ".//button[text()='Выход']" # Кнопка Выйти (из личного кабинета)
sause_section = ".//span[text()='Соусы']" # Раздел Соусы
sause_tab = ".//span[text()='Соусы']/parent::*" # Вкладка Соусы
bread_section = ".//span[text()='Булки']" # Раздел Булки
bread_tab = ".//span[text()='Булки']/parent::*" # Вкладка Булки
fillings_section = ".//span[text()='Начинки']" # Раздел Начинки
fillings_tab = ".//span[text()='Начинки']/parent::*" # Вкладка Начинки
spicy_sause = ".//p[text()='Соус Spicy-X']" # Карточка соуса Spicy-X
fluorescent_bread = ".//p[text()='Флюоресцентная булка R2-D3']" # Карточка флюоресцентной булочки
