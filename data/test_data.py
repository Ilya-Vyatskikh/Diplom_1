
class BurgerTestData:
    """Данные для проверки цены"""
    BUN_PR = [
        (100, [100, 100], 400),
        (200, [200, 200], 800),
        (300, [300, 300], 1200),
        (200, [300, 200], 900),
        (300, [300, 100], 1000)
    ]

    """Данные для проверки чека"""
    RECEIPT_DATA = [
        (
            'black bun', 100,
            [('FILLING', 'cutlet', 100)],
            "(==== black bun ====)\n= filling cutlet =\n(==== black bun ====)\n\nPrice: 300"
        ),
        (
            'white bun', 200,
            [('SAUCE', 'sourcream', 200)],
            "(==== white bun ====)\n= sauce sourcream =\n(==== white bun ====)\n\nPrice: 600"
        ),
        (
            'red bun', 300,
            [('FILLANG', 'sausage', 300), ('SAUCE', 'chilisauce', 300)],
            "(==== red bun ====)\n= fillang sausage =\n= sauce chilisauce =\n(==== red bun ====)\n\nPrice: 1200"
        )
    ]