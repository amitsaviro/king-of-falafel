class Constants:
    _AVAILABLE_INGREDIENTS = (
        'green salad', 'falafel', 'french fries',
        'coleslaw', 'fried eggplants', 'tachina', 'humus'
    )

    @classmethod
    def get_available_ingredients(cls):
        return cls._AVAILABLE_INGREDIENTS
