# Лабораторная работа № 2 «Обработка числовых рядов»

К решателю из первой работы добавлены статистика, суммирование рядов и численное интегрирование.

## Запуск

Нужен Python 3.12 или новее. Выполняйте команды из этой папки.

```text
python mathtool.py --help
python mathtool.py solve -c 2 -a 1 -b -3
python mathtool.py stats --input numbers.txt
python mathtool.py series --func sqplus --eps 0.0001
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
```

Для ввода коэффициентов с клавиатуры выполните `python mathtool.py solve`. Команда `stats` без файла читает стандартный ввод до EOF. В Windows при ручном вводе нажмите Ctrl+Z и Enter.

## Проверка

В `tests.txt` записаны команды, входные данные, ожидаемые потоки вывода и коды возврата.
