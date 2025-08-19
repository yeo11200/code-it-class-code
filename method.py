# 인스턴스 메소드
# __init__, __str__

class Book:
  # 클래스 변수
  # 클래스 블록이 선언될 떄 클래스변수는 모든 인스턴스가 공유하는 속성
  # 상수, 설정값이나 전체 인스턴스 카운터 등을 저장하는 데 사용
  # 인스턴스마다 동일한 값이 필요할 때 효율적인 메모리 절약 가능
  wheels = 4
  
  def __init__(self, title, author, year): 
    self.title = title
    self.author = author
    self.year = year
    
  # 사용자용으로 출력, __repr__: 개발자용 출력
  # print함수, str함수
  def __str__(self):
    return f'{self.title}. {self.author}. {self.year}'
  def __repr__(self):
    return f'책이름{self.title}'
  

book1 = Book("노인과 바다", "헤밍웨이", "1997")
book2 = Book("소년이 온다", "한강", "2014")

print(repr(book1))
print(book2)

# 클래스 메소드 -> @classmethod로 정의
class User:
  # _count -> 내부 변수(비공개) : 클래스메스도를 통해서만 수정이 가능하게 하는 친구
  count = 0

  def __init__(self, name):
    self.name = name
    User.count += 1
    
  @classmethod
  def get_uer_count(cls):
    return cls.count

t1 = User('A')
t2 = User('B')
print(User.get_uer_count()) 

# 정적메소드 -> staticmethod 정의
# self, cls 같은거 없이 사용이 가능
# 스페셜메소드란 언더스코어 두개로 시작하는것
class MathUtils:
  @staticmethod
  def add(x,y):
    return x + y
  
  
# 상속이란 기존 클래스의 속성과 메서드를 물려받아 새로운 클래스를 만드는 기법
# 코드를 재사용, 계층구조 모델링, 유지보수 용이
 
 # 부모클래스
class Animal:
  def speak(self):
    print("동물이 소리를 냅니다 까악까악")
    
class Dog(Animal):
  pass
     
  