# Чатбот: Ukraine — AI as an Engine of Reconstruction (SBA 532, Part 5)

Мультиагентный чатбот на CrewAI с интерфейсом Streamlit. Отвечает на вопросы о нашей стратегии, считает статистику по данным Prozorro (август–ноябрь 2026) и подбирает тендеры под профиль подрядчика (демо флагмана).

## Как устроен

Три агента работают по очереди:

1. **Research Analyst** собирает факты с помощью инструментов:

   * `search_strategy`: поиск по документу стратегии и датасету из 18 инициатив (RAG на TF-IDF);
   * `tender_statistics`: расчёты pandas по тендерам Prozorro, с фильтрами по области и виду работ;
   * `find_matching_tenders`: подбор открытых тендеров под подрядчика, статус каждого перепроверяется в живом API Prozorro;
   * `web_search`: веб-поиск для общих вопросов (работает, только если задан `SERPER\\\\\\\_API\\\\\\\_KEY`).
2. **Strategy Advisor** пишет ответ для бизнес-аудитории, используя только факты аналитика.
3. **Quality Reviewer** сверяет каждую цифру с фактами и исправляет ошибки. Guardrail отправляет ответ на доработку, если он пустой или слишком длинный.

В полном режиме перед работой агентов CrewAI ещё и составляет план (`planning=True`).

**Требование задания «минимум 2 из 3»** закрыто всеми тремя пунктами:

* (1) мультиагентность: три агента с разными ролями;
* (2) инструменты помимо поиска по документам: расчёты по данным, живое API Prozorro, веб-поиск;
* (3) агентный workflow: планирование, проверка ревьюером и guardrail с повторной попыткой.

## Запуск (локально)

```bash
cd chatbot
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env      # macOS/Linux: cp .env.example .env
# откройте .env и вставьте свой API-ключ

cd /d "C:\Users\serge\OneDrive\Рабочий стол\Учеба\SBA 532 Artificial Intelligence in Business and Management FA26 (ROMANKO)\Course project\chatbot\chatbot"

python refresh_open_tenders.py
streamlit run app.py
```

Откроется браузер с чатом. В боковой панели:

* **Full mode**: три агента с планированием. Надёжнее, но медленнее, около 30–60 секунд на ответ.
* **Fast mode** (переключатель выключен): аналитик и консультант, примерно вдвое быстрее. Удобно для живых вопросов на Q\&A.
* **Show agents' work**: показывает работу каждого агента. Хорошо смотрится на демо.

## Вызов из Jupyter или Colab (для ноутбука)

```python
import os
os.environ\["ANTHROPIC\_API\_KEY"] = "..."     # или OPENAI_API_KEY + LLM_MODEL
import sys; sys.path.append("chatbot")
from crew import ask
print(ask("What share of Kharkiv reconstruction tenders had one bidder?")\\\\\\\["answer"])
```

## Данные (`knowledge/`)

|Файл|Что это|
|-|-|
|`strategy\\\\\\\_draft\\\\\\\_en.md`|Текст стратегии на английском|
|`ukraine\\\\\\\_ai\\\\\\\_reconstruction\\\\\\\_strategy.csv`|Датасет стратегии: 18 инициатив|
|`reconstruction\\\\\\\_housing\\\\\\\_tenders.csv`|Тендеры Prozorro; бот берёт только созданные с 01.08 по 30.11.2026|

Чтобы обновить данные, замените файлы с теми же именами. Период задаётся в `tools.py` (`PERIOD\\\\\\\_START`, `PERIOD\\\\\\\_END`).

## Перед презентацией

* \[ ] Прогнать 15–20 вопросов, включая неудобные: «чем вы лучше SmartTender?», «сколько это стоит?», «какое место Украины в AI-рейтингах?»
* \[ ] Проверить, какой режим быстрее отвечает на вашем ключе и в вашей сети
* \[ ] Записать демо-видео на 1–2 минуты как запасной вариант
* \[ ] 17.12 утром прогнать вопросы с Canvas

