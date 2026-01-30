# Scrabble

"""A, E, I, O, U, L, N, S, T, R – 1 очко;
D, G – 2 очка;
B, C, M, P – 3 очка;
F, H, V, W, Y – 4 очка;
K – 5 очков;
J, X – 8 очков;
Q, Z – 10 очков."""

# alph = {1: 'AEIOULNSTR', 2: 'DG', 3: 'BCMP', 4: 'FHVWY', 5: 'K', 8: 'JX', 9: 'QZ'}
# word = str(input('Enter word: ')).upper()
# total_score = sum([k for i in word for k, v in alph.items() if i in v])
# print(total_score)

# # Backpack
#
# things = {'lighter': 20, 'compass': 100, 'fruits': 500, 'shirt': 300,
#           'thermos': 1000, 'medical kit': 200, 'coat': 600, 'binocular': 400, 'fishing rod': 1200,
#           'napkins': 40, 'snadwiches': 820, 'tent': 5500, 'sleeping bag': 2250, 'gums': 10}
#
# weight = int(input('Enter weight you can lift in kg: ')) * 1000
# sorted_things = dict(sorted(things.items(), key=lambda x: -x[1]))
# print(sorted_things)
# for k, v in sorted_things.items():
#     if v <= weight:
#         print(k, sep='\n')
#         weight -= v


# # E-mail addresses:
#
# emails = {'mgu.edu': ['andrei_serov', 'alexander_pushkin', 'elena_belova', 'kirill_stepanov'],
#           'gmail.com': ['alena.semyonova', 'ivan.polekhin', 'marina_abrabova'],
#           'msu.edu': ['sergei.zharkov', 'julia_lyubimova', 'vitaliy.smirnoff'],
#           'yandex.ru': ['ekaterina_ivanova', 'glebova_nastya'],
#           'harvard.edu': ['john.doe', 'mark.zuckerberg', 'helen_hunt'],
#           'mail.ru': ['roman.kolosov', 'ilya_gromov', 'masha.yashkina']}
# print(*sorted({i + '@' + k for k, v in emails.items() for i in v}), sep = '\n')

# # Sales:
# """
# Напишите программу, которая подсчитывает количество единиц товаров, приобретенных покупателями онлайн-магазина.
# На вход программе подается число n – количество записей о покупках, а затем n строк вида
# «Покупатель Товар Количество». Для каждого покупателя программа должна выводить список покупок.
# Пример ввода:
# 5
# Сергей Карандаш 3
# Андрей Тетрадь 5
# Юлия Линейка 1
# Сергей Ручка 2
# Юлия Книга 4
# """
# sales = {}
# for _ in range(int(input('Number of customers and their purchases: '))):
#     name, item, count = input().split()
#     sales[name][item] = sales.setdefault(name, {}).setdefault(item, 0) + int(count)
# for key in sorted(sales):
#     print(f'{key}:')
#     for i in sorted(sales[key].items()):
#         print(*i)


# # Merge dicts
#
# dict1 = {'яблоки': 100, 'бананы': 333, 'груши': 200,
#          'апельсины': 300, 'ананасы': 45, 'лимоны': 98,
#          'сливы': 76, 'манго': 34, 'виноград': 90, 'лаймы': 230}
# dict2 = {'яблоки': 300, 'груши': 200, 'бананы': 400,
#          'малина': 777, 'ананасы': 12, 'лаймы': 123, 'черника': 111, 'арбузы': 666}
#
# new_dict = dict2 | dict1
# print(new_dict)

# Cats and owners:

# cats = [('Мартин', 5, 'Алексей', 'Егоров'),
#         ('Фродо', 3, 'Анна', 'Самохина'),
#         ('Вася', 4, 'Андрей', 'Белов'),
#         ('Муся', 7, 'Игорь', 'Бероев'),
#         ('Изольда', 2, 'Игорь', 'Бероев'),
#         ('Снейп', 1, 'Марина', 'Апраксина'),
#         ('Лютик', 4, 'Виталий', 'Соломин'),
#         ('Снежок', 3, 'Марина', 'Апраксина'),
#         ('Марта', 5, 'Сергей', 'Колесников'),
#         ('Буся', 12, 'Алена', 'Федорова'),
#         ('Джонни', 10, 'Игорь', 'Андропов'),
#         ('Мурзик', 1,'Даниил', 'Невзоров'),
#         ('Барсик', 2, 'Виталий', 'Соломин'),
#         ('Рыжик', 7, 'Владимир', 'Медведев'),
#         ('Матильда', 8, 'Андрей', 'Белов'),
#         ('Гарфилд', 3, 'Александр', 'Березуев')]
#
# result = {}
# for cat in cats:
#     temp = cat[0] + ', ' + str(cat[1])
#     result.setdefault(cat[2:], []).append(temp)
# for k, v in result.items():
#     print(' '.join(k) + ': ' + '; '.join(v))


# # Find the least used word
#
# words = {}
# for i in input('enter phrase with some repeated words: ').split():
#     i = i.strip('.,!?:;-').lower()
#     words[i] = words.get(i, 0) + 1
# print(words)
# print(min(words.items(), key=lambda x: (x[1], x[0]))[0])


# # Duplicates
#
# sp = input('insert different letters with space between them: ').split()
# result = {}
# for i in sp:
#     if i in result:
#         print(f'{i}_{result[i]}', end=' ')
#     else:
#         print(i, end=' ')
#     result[i] = result.get(i, 0) + 1

#
# # Anagramms
#
# def a(word):
#     result = {}
#     for i in word.lower():
#         if i.isalpha():
#             result[i] = result.get(i, 0) + 1
#     return result
# print("YES" if a(input('Enter phrase 1: ')) == a(input('Enter phrase 2: ')) else "NO")


# # Decryption
#
# my_dict, w = {}, {}
# sl = input('enter decrypted word: ')
# for i in sl:
#     w[i] = w.get(i, 0) + 1
# for _ in range(int(input('enter number of unique letters: '))):
#     a, b = input('enter number of each letter: ').split(': ')
#     my_dict[int(b)] = a
# for i in sl:
#     print(my_dict[w[i]], end='')


# # Request
#
# def query(args):
#     return '&'.join(sorted(f'{k}={v}' for k, v in args.items()))
# # or
#
# from urllib.parse import urlencode
# def query(args):
#     sortedpar = dict(sorted(args.items()))
#     return urlencode(sortedpar)
# print(query({'course': 'python', 'lesson': 2, 'challenge': 17}))

