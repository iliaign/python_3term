class Clock:
    def __init__(self):
        self.chas = 0
        self.min = 0

    def tick(self, minutes):
        if not isinstance(minutes, int) or minutes < 0:
            raise ValueError("Количество минут должно быть целым неотрицательным числом")

        total_minutes = self.chas * 60 + self.min + minutes
        
        total_minutes %= 24 * 60
        
        self.chas = total_minutes // 60
        self.min = total_minutes % 60

    def get_time(self):
        return (self.chas, self.min)


c = Clock()
print(c.get_time())         # Ожидается: (0, 0)
c.tick(60 * 23 + 15)        # Добавляем 23 часа и 15 минут
print(c.get_time())         # Ожидается: (23, 15)
c.tick(50)                  # Добавляем еще 50 минут (переход через полночь)
print(c.get_time())         # Ожидается: (0, 5)