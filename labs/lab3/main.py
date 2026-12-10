
from copy import deepcopy
from data_structures import LinkedList, Stack, Queue, HashTable


def parse_record(line, line_num, nums_list, isbns_list):
    data = line.strip().split(';')

    if len(data) != 5:
        return f'Строка {str(line_num)}: неверное количество полей'

    num, reader, isbn, section, title = data

    if num.isdigit():
        num = int(num.strip())
    else:
        return f'Строка {str(line_num)}: неверный формат номера выдачи'

    reader = reader.strip()
    isbn = isbn.strip()
    section = section.strip()
    title = title.strip()

    if num <= 0:
        return f'Строка {str(line_num)}: номер должен быть положительным'

    if num in nums_list:
        return f'Строка {str(line_num)}: повторяющийся номер выдачи'

    if reader == '' or isbn == '' or section == '' or title == '':
        return f'Строка {str(line_num)}: есть пустое обязательное поле'

    if isbn in isbns_list:
        return f'Строка {str(line_num)}: повторяющийся ISBN'

    record = {
        'num': num,
        'reader': reader,
        'isbn': isbn,
        'section': section,
        'title': title
    }

    nums_list.append(num)
    isbns_list.append(isbn)

    return record


queue_test = Queue()
queue_test.enqueue('A')
assert queue_test.dequeue() == 'A'

try:
    queue_test.dequeue()
    assert False
except IndexError:
    assert True

stack_test = Stack()
stack_test.push('A')
stack_test.push('B')
assert stack_test.pop() == 'B'
assert stack_test.pop() == 'A'

try:
    stack_test.pop()
    assert False
except IndexError:
    assert True

stack_test.push('A')
stack_test.push('B')
assert stack_test.remove_value('A') == True
assert stack_test.contains('B') == True

list_test = LinkedList()
list_test.append({'isbn': '1'})
list_test.append({'isbn': '2'})
assert [record['isbn'] for record in list_test.to_list_recursive()] == ['1', '2']
assert list_test.find_recursive('2')['isbn'] == '2'
list_test.reverse()
assert [record['isbn'] for record in list_test.to_list_recursive()] == ['2', '1']



queue = Queue()
stack = Stack()
history = LinkedList()
isbn_table = HashTable()

nums_list = []
isbns_list = []
errors = []
all_records = []
line_index = 0

try:
    with open('labs/lab3/issues.txt', 'r', encoding='utf-8') as file:
        for line in file:
            line_index += 1

            if line.strip() == '':
                continue

            record = parse_record(line, line_index, nums_list, isbns_list)

            if type(record) == dict:
                all_records.append(record)
            else:
                errors.append(record)

except FileNotFoundError:
    print('Файл issues.txt не найден')

all_records = sorted(all_records, key=lambda x: x['num'])

for record in all_records:
    queue.enqueue(record)
    isbn_table.set(record['isbn'], record)

print('Корректных записей:', len(all_records))
print('Количество ошибок:', len(errors))

for error in errors:
    print(error)


while True:
    print()
    print('МЕНЮ')
    print('1. Показать очередь выдач')
    print('2. Выдать книгу')
    print('3. Вернуть книгу по ISBN')
    print('4. Отменить последнюю выдачу')
    print('5. Показать историю выдач')
    print('6. Развернуть историю')
    print('7. Показать статистику')
    print('8. Найти книгу по ISBN')
    print('9. Сохранить отчёт')
    print('0. Завершить программу')

    choice = input('Выберите пункт меню: ')
    choice = choice.strip()

    if choice == '1':
        waiting = queue.to_list()

        if len(waiting) == 0:
            print('Очередь выдач пуста')
        else:
            for record in waiting:
                print(record['num'], record['reader'], record['isbn'],
                      record['section'], record['title'])

    elif choice == '2':
        if len(queue) > 0:
            record = queue.dequeue()
            history.append(deepcopy(record))
            stack.push(record['isbn'])

            print('Книга выдана:')
            print(record['num'], record['reader'], record['isbn'],
                  record['section'], record['title'])
        else:
            print('Очередь выдач пуста')

    elif choice == '3':
        isbn = input('Введите ISBN возвращаемой книги: ')
        isbn = isbn.strip()

        if stack.remove_value(isbn):
            print('Книга возвращена')
        else:
            print('Книга не найдена среди выданных')

    elif choice == '4':
        if stack.size > 0:
            isbn = stack.pop()
            print('Последняя выдача отменена. ISBN:', isbn)
        else:
            print('Стек возвратов пуст')

    elif choice == '5':
        history_records = history.to_list_recursive()

        if len(history_records) == 0:
            print('История выдач пуста')
        else:
            for record in history_records:
                print(record['num'], record['reader'], record['isbn'],
                      record['section'], record['title'])

    elif choice == '6':
        history.reverse()
        print('История развёрнута')

        history_records = history.to_list_recursive()
        for record in history_records:
            print(record['num'], record['reader'], record['isbn'],
                  record['section'], record['title'])

    elif choice == '7':
        statistics = {}
        for record in all_records:
            section = record['section']

            if section not in statistics:
                statistics[section] = {
                    'count': 0,
                    'not_returned': 0,
                    'latest_num': record['num'],
                    'max_num': record['num']
                }

            statistics[section]['count'] += 1

            if stack.contains(record['isbn']):
                statistics[section]['not_returned'] += 1

            if record['num'] > statistics[section]['latest_num']:
                statistics[section]['latest_num'] = record['num']

            if record['num'] > statistics[section]['max_num']:
                statistics[section]['max_num'] = record['num']

        if len(statistics) == 0:
            print('Нет данных для статистики')
        else:
            for section in sorted(statistics):
                print()
                print('Раздел:', section)
                print('Количество выдач:', statistics[section]['count'])
                print('Не возвращено:', statistics[section]['not_returned'])
                print('Номер самой поздней выдачи:', statistics[section]['latest_num'])
                print('Максимальный номер выдачи:', statistics[section]['max_num'])

        unique_sections = set()
        for record in all_records:
            unique_sections.add(record['section'])

        print()
        print('Уникальные разделы:')
        for section in sorted(unique_sections):
            print(section)

    elif choice == '8':
        isbn = input('Введите ISBN: ').strip()
        record = isbn_table.get(isbn)

        if record is None:
            print('Книга не найдена')
        else:
            print(record['num'], record['reader'], record['isbn'],
                  record['section'], record['title'])

            history_record = history.find_recursive(isbn)
            if history_record is not None:
                print('Книга есть в истории выдач')

    elif choice == '9':
        unique_sections = set()
        for record in all_records:
            unique_sections.add(record['section'])

        statistics = {}
        for record in all_records:
            section = record['section']

            if section not in statistics:
                statistics[section] = {
                    'count': 0,
                    'not_returned': 0,
                    'latest_num': record['num'],
                    'max_num': record['num']
                }

            statistics[section]['count'] += 1

            if stack.contains(record['isbn']):
                statistics[section]['not_returned'] += 1

            if record['num'] > statistics[section]['latest_num']:
                statistics[section]['latest_num'] = record['num']

            if record['num'] > statistics[section]['max_num']:
                statistics[section]['max_num'] = record['num']

        with open('labs/lab3/issues_report.txt', 'w', encoding='utf-8') as file:
            file.write('Количество корректных записей: ' + str(len(all_records)) + '\n')
            file.write('Количество некорректных записей: ' + str(len(errors)) + '\n')

            file.write('\nУникальные разделы:\n')
            for section in sorted(unique_sections):
                file.write(section + '\n')

            file.write('\nСтатистика по разделам:\n')
            for section in sorted(statistics):
                file.write('\nРаздел: ' + section + '\n')
                file.write('Количество выдач: ' + str(statistics[section]['count']) + '\n')
                file.write('Не возвращено: ' + str(statistics[section]['not_returned']) + '\n')
                file.write('Номер самой поздней выдачи: ' + str(statistics[section]['latest_number']) + '\n')
                file.write('Максимальный номер выдачи: ' + str(statistics[section]['max_number']) + '\n')

            file.write('\nСписок выданных книг:\n')
            history_records = history.to_list_recursive()

            if len(history_records) == 0:
                file.write('Выдач пока нет\n')

            for record in history_records:
                if stack.contains(record['isbn']):
                    status = 'не возвращена'
                else:
                    status = 'возвращена или выдача отменена'

                file.write(str(record['number']) + '; ' + record['reader'] + '; ' +
                           record['isbn'] + '; ' + record['section'] + '; ' +
                           record['title'] + '; ' + status + '\n')

            file.write('\nОшибки входных данных:\n')
            if len(errors) == 0:
                file.write('Ошибок нет\n')

            for error in errors:
                file.write(error + '\n')

        print('Отчёт сохранён в файл issues_report.txt')

    else:
        print('Программа завершена')
        break
