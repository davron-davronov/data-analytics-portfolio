# Аналитика данных · Даврон Давронов

Девять учебных работ на Python, SQL и Excel. Каждую можно скачать отдельно вместе с исходной таблицей. Выберите нужный ZIP в разделе [«Все работы»](#все-работы).

## С чего начать

| Проект | Бизнес-вопрос | Материалы |
| --- | --- | --- |
| [Заказы и отгрузки](https://github.com/davron-davronov/order-dispatch-sql) | Как часто заказы Same Day отправляют на следующий день? | [PDF](08_order-shipping-sql/reports/analysis.pdf) · [SQL](08_order-shipping-sql/analysis.sql) · [HTML](08_order-shipping-sql/reports/dashboard.html) |
| [Маржа и скидки](https://github.com/davron-davronov/retail-sales-analytics) | Какие товары приносят убыток при высокой выручке? | [PDF](01_retail-sales-analytics/reports/analysis.pdf) · [График](01_retail-sales-analytics/reports/chart1.png) |
| [Продажи по месяцам](https://github.com/davron-davronov/monthly-sales-excel) | Почему рост прибыли не всегда означает рост маржи? | [PDF](09_monthly-sales-excel/reports/analysis.pdf) · [Excel](09_monthly-sales-excel/reports/sales.xlsx) |

![Срок до отгрузки по способу отправки](08_order-shipping-sql/reports/chart1.png)

## Все работы

| № | Анализ | Что показывает | Скачать |
| --- | --- | --- | --- |
| 01 | [Маржа по товарным группам](https://github.com/davron-davronov/retail-sales-analytics) | Подкатегория Tables убыточна при общей марже 11,61%. | [ZIP](https://github.com/davron-davronov/retail-sales-analytics/archive/refs/heads/main.zip) |
| 02 | [Возвраты в интернет-магазине](https://github.com/davron-davronov/amazon-order-analysis) | Сравнение долей возвратов среди завершённых покупок. | [ZIP](https://github.com/davron-davronov/amazon-order-analysis/archive/refs/heads/main.zip) |
| 03 | [Сегментация покупателей RFM](https://github.com/davron-davronov/customer-rfm-analysis) | 234 из 1 590 кодов покупателей попали в группу риска. | [ZIP](https://github.com/davron-davronov/customer-rfm-analysis/archive/refs/heads/main.zip) |
| 04 | [Цена жилья за м²](https://github.com/davron-davronov/moscow-housing-analysis) | Влияние верхнего процента цен на среднее по 40 508 объектам. | [ZIP](https://github.com/davron-davronov/moscow-housing-analysis/archive/refs/heads/main.zip) |
| 05 | [Прогноз почасовой нагрузки](https://github.com/davron-davronov/energy-demand-forecasting) | На 672 часах ошибка прогноза по предыдущим суткам ниже, чем по предыдущей неделе. | [ZIP](https://github.com/davron-davronov/energy-demand-forecasting/archive/refs/heads/main.zip) |
| 06 | [Кодирование категорий](https://github.com/davron-davronov/categorical-feature-encoding) | Сравнение двух способов кодирования без использования тестовой выборки при обучении. | [ZIP](https://github.com/davron-davronov/categorical-feature-encoding/archive/refs/heads/main.zip) |
| 07 | [Аудит качества таблицы](https://github.com/davron-davronov/student-data-quality) | В 2 000 строках найден 1 841 пропуск. | [ZIP](https://github.com/davron-davronov/student-data-quality/archive/refs/heads/main.zip) |
| 08 | [Сроки отгрузки заказов](https://github.com/davron-davronov/order-dispatch-sql) | Из 1 349 заказов Same Day в день оформления отправили 1 292. | [ZIP](https://github.com/davron-davronov/order-dispatch-sql/archive/refs/heads/main.zip) |
| 09 | [Динамика продаж и прибыли](https://github.com/davron-davronov/monthly-sales-excel) | Прибыль за 2014 год выросла, а маржа снизилась с 11,95% до 11,73%. | [ZIP](https://github.com/davron-davronov/monthly-sales-excel/archive/refs/heads/main.zip) |

## Как проверить результаты

Для просмотра отчётов, графиков и кода исходные файлы не нужны. Для интерактивной панели скачайте dashboard.html и откройте в браузере. Книга Excel содержит итоговые значения и формулы.

Для пересчёта выберите ZIP нужной работы в таблице выше. Распакуйте архив. На Windows с Python 3.10 откройте run.bat или выполните команды из README выбранного проекта. Интернет нужен для установки библиотек. Исходные CSV входят в отдельные архивы. В этом общем репозитории сохранена первая версия без исходных таблиц.

Выводы относятся к учебным выборкам. Сведения об источниках приведены в data/SOURCE.md каждого проекта.

Я выбрал задачи и предоставил учебные материалы. Для подготовки кода, расчётов и отчётов использовал помощь ИИ.
