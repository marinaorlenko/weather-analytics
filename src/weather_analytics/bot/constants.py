"""Константы Telegram-бота Stormy."""

from datetime import date

# Буквы русского алфавита для определения кириллических названий.
# Используются при нормализации географических названий.
CYRILLIC_LETTERS = frozenset('абвгдеёжзийклмнопрстуфхцчшщъыьэюя')

# Грамматические теги OpenCorpora, используемые библиотекой pymorphy3.
GEOGRAPHICAL_TAG = 'Geox'  # Geographical name — географическое название.
ADJECTIVE_TAG = 'ADJF'  # Adjective Full — полная форма прилагательного.
MASCULINE_GENDER = 'masc'  # Masculine gender — мужской род.
NOMINATIVE_CASE = 'nomn'  # Nominative case — именительный падеж.

# Настройки приблизительного поиска населённых пунктов.
MIN_PREFIX_LENGTH = 3
PREFIX_TRIM_LENGTH = 3
PREFIX_DIVISOR = 2
MIN_SIMILARITY = 0.55
SUGGESTION_LIMIT = 5

# Максимальное количество дополнительных запросов
# при поиске населённых пунктов с опечатками.
MAX_FUZZY_REQUESTS = 12

# Максимальная разница в коэффициенте сходства,
# при которой население может влиять на порядок результатов.
SIMILARITY_TOLERANCE = 0.15

# Если найденный город малонаселённый, проверяем,
# не является ли его название опечаткой.
MIN_EXACT_CITY_POPULATION = 100_000

# Максимальное количество городов в клавиатуре Telegram.
CITY_SELECTION_LIMIT = 5

# Возможные замены букв в русских названиях.
COMMON_REPLACEMENTS = {
    'а': 'о',
    'о': 'а',
    'е': 'и',
    'и': 'е',
    'ё': 'е',
}

# Максимальная длина погодного сообщения с запасом до лимита Telegram.
MAX_MESSAGE_LENGTH = 3900

# Количество последних лет, предлагаемых кнопками при выборе года.
YEAR_SELECTION_COUNT = 4

# Високосный опорный год для проверки дат без указанного года.
LEAP_REFERENCE_YEAR = 2000

# Количество календарных дней в недельном прогнозе.
WEEK_FORECAST_DAYS = 7

# Числительные для определения продолжительности прогноза.
# Поддерживаем русские и английские запросы, включая падежные формы:
# «на три дня», «в ближайшие три дня», «в течение трех дней», «for three days».
# Числительные больше семи также распознаются, чтобы сервис мог сообщить
# об ограничении прогноза.
# Буква «ё» заменяется на «е» при нормализации запроса.
FORECAST_NUMBER_WORDS: dict[str, int] = {
    'один': 1,
    'одного': 1,
    'два': 2,
    'двух': 2,
    'три': 3,
    'трех': 3,
    'четыре': 4,
    'четырех': 4,
    'пять': 5,
    'пяти': 5,
    'шесть': 6,
    'шести': 6,
    'семь': 7,
    'семи': 7,
    'восемь': 8,
    'восьми': 8,
    'девять': 9,
    'девяти': 9,
    'десять': 10,
    'десяти': 10,
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
    'six': 6,
    'seven': 7,
    'eight': 8,
    'nine': 9,
    'ten': 10,
}
# Номера выходных дней по datetime.weekday().
SATURDAY_WEEKDAY = 5
SUNDAY_WEEKDAY = 6

# Самая ранняя дата, разрешённая для исторических запросов.
MIN_HISTORICAL_DATE = date(1940, 1, 1)

# Количество минут в одном часе.
MINUTES_PER_HOUR = 60

# Коды грозы в классификации WMO, используемой Open-Meteo.
THUNDERSTORM_CODES = frozenset({95, 96, 97, 99})

# Ориентировочные пороги интенсивности дождя (мм/ч).
RAIN_INTENSITY_THRESHOLDS = (2.5, 7.5)

# Ориентировочные пороги интенсивности снегопада (см/ч).
SNOW_INTENSITY_THRESHOLDS = (0.5, 2.0)

# Полный круг в градусах для определения направления ветра.
FULL_CIRCLE_DEGREES = 360

# Ширина одного из восьми секторов направления ветра.
WIND_SECTOR_DEGREES = 45

# Периоды местных суток: начало, конец, название на русском и английском.
# Границы включаются в расчёт средней температуры.
DAY_PERIODS = (
    (0, 5, '  Ночью', '  Night'),
    (6, 11, '  Утром', '  Morning'),
    (12, 17, '  Днём', '  Afternoon'),
    (18, 23, '  Вечером', '  Evening'),
)

# Анимированные стикеры
STORMY_STICKER_IDS = {
    'welcome': (
        'CAACAgIAAxkBAAFXosxq9eFceQlPPwcbReKwsQPTZv8mSAACHKYAAjsjqEvY7493cEucWD0E'
    ),
    'thinking': (
        'CAACAgIAAxkBAAFXospq9eFSuxDcZr2pScy4QSrnnrf0_QACc7MAAv9PsUv8H-7HkMocyT0E'
    ),
    'sunny': (
        'CAACAgIAAxkBAAFXosZq9eFITzd3LQdnXDa4sFhU9kdDZwAC57AAAigqsEsp6F13TcY8Kz0E'
    ),
    'rain': (
        'CAACAgIAAxkBAAFXor5q9eEeEVl2_HHnp4obko6vJ_XCsgACia4AAuLWsUs6ChVDvm4fMj0E'
    ),
    'snow': (
        'CAACAgIAAxkBAAFXosJq9eE08YMmrD9ZbMp-vF6U08sZ3gACDKoAApnMsEuQVTZ5ib6wVz0E'
    ),
    'thunderstorm': (
        'CAACAgIAAxkBAAFXosRq9eE-wYcIsHbY4O4XSG7rSDYqswACFrIAAvngsEtDVyYZ8ExSPD0E'
    ),
}
