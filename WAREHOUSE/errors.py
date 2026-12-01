class errors:
    def validate(WAGH, value):
        pass
class IdError(errors):

    def validate(WAGH, value):
        return value < 1
class StockError(errors):

    def validate(WAGH, value):
        return value < 0
