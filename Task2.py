import zipfile
def read_zip_content(path):
    """Генератор для лінивого читання вмісту zip-архіву."""
    with zipfile.ZipFile(path, 'r') as archive:
        for file_info in archive.infolist():
            with archive.open(file_info) as file:
                yield file.read().decode('utf-8'), file.name

# Приклад використання:
for content in read_zip_content('AR.zip'):
    print(content)
