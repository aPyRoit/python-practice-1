class CoffeeOrder:
  BASE_PRICES: dict[str, float] = {
    "espresso": 200.0,
    "americano": 250.0,
    "latte": 300.0,
    "cappuccino": 320.0,
  }
  
  SIZE_MULTIPLIERS: dict[str, float] = {
    "small": 1.0,
    "medium": 1.2,
    "large": 1.4,
  }
  
  MILK_PRICES: dict[str, float] = {
    "none": 0.0,
    "whole": 30.0,
    "skim": 30.0,
    "oat": 60.0,
    "soy": 50.0,
  }
  
  SYRUP_PRICE: float = 40.0
  ICE_PRICE: float = 0.2
  
  MAX_SUGAR: int = 5
  MAX_SYRUPS: int = 4
  
  VALID_BASES: frozenset[str] = frozenset(BASE_PRICES.keys())
  VALID_SIZES: frozenset[str] = frozenset(SIZE_MULTIPLIERS.keys())
  VALID_MILK: frozenset[str] = frozenset(MILK_PRICES.keys())
  
  def __init__(
    self,
    base: str,
    size: str,
    milk: str = "none",
    syrups: tuple[str, ...] = (),
    sugar: int = 0,
    iced: bool = False,
  ) -> None:
    self._validate_base(base)
    self._validate_size(size)
    self._validate_milk(milk)
    self._validate_syrups(syrups)
    self._validate_sugar(sugar)
    self._validate_ice(iced)
    
    self.base: str = base
    self.size: str = size
    self.milk: str = milk
    self.syrups: tuple[str, ...] = tuple(syrups)
    self.sugar: int = sugar
    self.iced: bool = iced
    
    self._price = self._calculate_price()
    self._description = self._generate_description()
  
  def _validate_base(self, base: str) -> None:
    if not base or base not in self.VALID_BASES:
      raise ValueError(
        f"Недопустимая основа: '{base}'. "
        f"Допустимые значения: {', '.join(sorted(self.VALID_BASES))}"
      )
  
  def _validate_size(self, size: str) -> None:
    if not size or size not in self.VALID_SIZES:
      raise ValueError(
        f"Недопустимый размер: '{size}'. "
        f"Допустимые значения: {', '.join(sorted(self.VALID_SIZES))}"
      )
  
  def _validate_milk(self, milk: str) -> None:
    if milk not in self.VALID_MILK:
      raise ValueError(
        f"Недопустимый тип молока: '{milk}'. "
        f"Допустимые значения: {', '.join(sorted(self.VALID_MILK))}"
      )
  
  def _validate_syrups(self, syrups: tuple[str, ...]) -> None:
    if len(syrups) > self.MAX_SYRUPS:
      raise ValueError(
        f"Превышено максимальное количество сиропов "
        f"({len(syrups)} > {self.MAX_SYRUPS})"
      )
  
  def _validate_sugar(self, sugar: int) -> None:
    if not (0 <= sugar <= self.MAX_SUGAR):
      raise ValueError(
        f"Недопустимое количество сахара: {sugar}. "
        f"Должно быть от 0 до {self.MAX_SUGAR}"
      )

  def _validate_ice(self, iced: bool) -> None:
    if type(iced) is not bool:
      raise ValueError(
        f"Недопустимое значение ice: {iced}. "
        f"ice должен быть True или False"
      )
  
  def _calculate_price(self) -> float:
    base_price = self.BASE_PRICES[self.base]
    size_multiplier = self.SIZE_MULTIPLIERS[self.size]
    total = base_price * size_multiplier
    total += self.MILK_PRICES[self.milk]
    total += len(self.syrups) * self.SYRUP_PRICE
    if self.iced:
      total += self.ICE_PRICE
    return round(total, 2)
  
  def _generate_description(self) -> str:
    parts = [self.size.capitalize(), self.base]
    
    if self.milk != "none":
      parts.append(f"with {self.milk} milk")
    
    if self.syrups:
      syrups_str = ", ".join(self.syrups)
      parts.append(f"+{syrups_str}")
    
    if self.iced:
      parts.append("(iced)")
    
    if self.sugar > 0:
      if self.sugar == 1:
        tsp_word = "tsp"
      else:
        tsp_word = "tsps"
      parts.append(f"{self.sugar} {tsp_word} sugar")
    
    return " ".join(parts)
  
  def __str__(self) -> str:
    if self._description:
      return f"{self._description} - {self._price:.2f}₽"
    return f"Coffee order - {self._price:.2f}₽"


def main() -> None:
# Демонстрация работы
  print("=============== Тестирование CoffeeOrder ===============")
  
  print("1. Базовый заказ:")
  order1 = CoffeeOrder(base="latte", size="medium")
  print(f"   {order1}")
  print(f"   Типы: base={type(order1.base)}, size={type(order1.size)}, price={type(order1._price)}")
  print(f"   Проверка опций: milk={order1.milk}, syrups={order1.syrups}, sugar={order1.sugar}, iced={order1.iced}")
  
  print("2. Заказ с дополнительными опциями:")
  order2 = CoffeeOrder(
    base="cappuccino",
    size="large",
    milk="oat",
    syrups=("vanilla", "caramel"),
    sugar=2,
    iced=True
  )
  print(f"   {order2}")
  
  print("3. Тест валидации:")
  try:
    invalid_order = CoffeeOrder(base="raf", size="medium")
  except ValueError as e:
    print(f"   {e}")
  
  try:
    invalid_order = CoffeeOrder(base="latte", size="small", sugar=10)
  except ValueError as e:
    print(f"   {e}")
  
  print("=============== Все тесты пройдены ===============")


if __name__ == "__main__":
  main()