class Parser:
    """Синтаксичний аналізатор константних виразів"""
    def __init__(self, text):
        self.text = text.replace(' ', '')
        self.pos = 0
    
    def current(self):
        if self.pos < len(self.text):
            return self.text[self.pos]
        return None
    
    def error(self, msg):
        print(f"Помилка на позиції {self.pos}: {msg}")
        print(f"  {self.text}")
        print(f"  {' ' * self.pos}^")
        return None
    
    def parse_number(self):
        """Парсить число: <цифра> { <цифра> }"""
        if not self.current() or not self.current().isdigit():
            return self.error("очікувалась цифра")
        
        result = 0
        while self.current() and self.current().isdigit():
            result = result * 10 + int(self.current())
            self.pos += 1
        return result
    
    def parse_operation(self):
        """Парсить знак операції: '+' | '-' | '*'"""
        ch = self.current()
        if ch in ['+', '-', '*']:
            self.pos += 1
            return ch
        return self.error(f"очікувався знак операції (+, -, *), знайдено '{ch}'")
    
    def parse_expression(self):
        """
        Парсить константний вираз:
        <константний-вираз> ::= <число> | '(' <вираз> <оп> <вираз> ')'
        """
        ch = self.current()
        
        if ch is None:
            return self.error("неочікуваний кінець виразу")
        
        # Варіант 1: число
        if ch.isdigit():
            return self.parse_number()
        
        # Варіант 2: дужковий вираз
        if ch == '(':
            self.pos += 1  # пропускаємо '('
            
            left = self.parse_expression()
            if left is None:
                return None
            
            op = self.parse_operation()
            if op is None:
                return None
            
            right = self.parse_expression()
            if right is None:
                return None
            
            if self.current() != ')':
                return self.error("очікувалась ')'")
            self.pos += 1
            
            if op == '+':
                return left + right
            elif op == '-':
                return left - right
            else:
                return left * right
        
        return self.error(f"неочікуваний символ '{ch}'")
    
    def analyze(self):
        if not self.text:
            print("Помилка: порожній вираз")
            return None
        
        result = self.parse_expression()
        
        if result is not None and self.pos < len(self.text):
            return self.error(f"зайвий символ '{self.current()}'")
        
        return result


def main():
    print("Синтаксичний аналізатор константних виразів Варіант 5")
    
    while True:
        try:
            expr = input("Вираз: ").strip()
        except EOFError:
            break
        
        if expr == 'q':
            break
        
        if not expr:
            continue
        
        parser = Parser(expr)
        result = parser.analyze()
        
        if result is not None:
            print(f"Результат: {result}")
        print()


if __name__ == "__main__":
    main()
