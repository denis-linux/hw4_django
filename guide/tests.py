from .validation import validate


def test_valid_term():
    assert not validate('Список', 'Изменяемая коллекция.')


def test_empty_fields():
    assert validate('', 'Определение')
    assert validate('Термин', '')
    assert validate('   ', 'Определение')


def test_topic_form(client):
    response = client.get('/topics/add/')
    assert response.status_code == 200
    assert b'<form' in response.content
