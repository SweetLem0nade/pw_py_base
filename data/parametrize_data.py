from dataclasses import dataclass


@dataclass(kw_only=True)
class Params:
    argnames: str
    argvalues: list
    ids: list


two_customers_args_login_password = Params(
    argnames='login, password',
    argvalues=[
        ('testoos@yandex.ru', '12345678WorK'),
        ('rg_zak20@gmail.ru', 'Zak12345')
    ],
    ids=[
        'auth with: testoos@yandex.ru', 'auth with: rg_zak20@gmail.ru'
    ]
)
