# Конфигурация тестируемых приложений

# Sauce Demo - демо интернет-магазин (основное приложение)
SAUCEDEMO_URL = "https://www.saucedemo.com/"
SAUCEDEMO_STANDARD_USER = "standard_user"
SAUCEDEMO_PASSWORD = "secret_sauce"
SAUCEDEMO_LOCKED_USER = "locked_out_user"
SAUCEDEMO_INVALID_USER = "invalid_user"

# The Internet - демо-страницы для тестирования (iframe, окна, cookies)
HEROKUAPP_URL = "https://the-internet.herokuapp.com/"
HEROKUAPP_FRAMES = "https://the-internet.herokuapp.com/frames"
HEROKUAPP_IFRAME = "https://the-internet.herokuapp.com/iframe"
HEROKUAPP_MULTIPLE_WINDOWS = "https://the-internet.herokuapp.com/windows"
HEROKUAPP_COOKIES = "https://the-internet.herokuapp.com/"

# Таймауты (секунды)
IMPLICIT_WAIT = 10
PAGE_LOAD_TIMEOUT = 60
