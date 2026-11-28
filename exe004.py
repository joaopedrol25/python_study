something = input('Type something here: ')

print(type(something))
print(f'Are only spaces? {something.isspace()}')
print(f'Are a number? {something.isnumeric()}')
print(f'Are alpha? {something.isalpha()}')
print(f'Are alphanumeric? {something.isalnum()}')
print(f'Are in upper case? {something.isupper()}')
print(f'Is ascii? {something.isascii()}')
