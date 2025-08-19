import time
from datetime import datetime

# 실습 1
def print_multiples_of_three(n):
  # range: 입력 받은 만큼 정수 배열 생성
  for i in range(1, n):
    # 3의 배수인지 아는 로직
    if i % 3 == 0:
        print(i)

print_multiples_of_three(7)

# 실습 2
def remove_vowels(s):
  # 모음(a, e, i, o, u)을 제거
  vowels = 'aeiou'
  result = ''.join([char for char in s if char not in vowels])
  print(result)
  
remove_vowels("codeit")

# 실습 3
def compare_numbers(num1, num2):
  if num1 > num2:
    print(num1)
  else:
    print(num2)

compare_numbers(10, 10)

# 실습 4
def check_string_length(string):
  # len: 원소의 갯수를 파악하는 함수 
  count = len(string)
  if count > 0:
    print(count)
  else:
    print("문자열이 비어 있습니다.")

check_string_length('Python 2222')

# 실습 5
def sum_up_to_n(n):
  # range: 입력 받은 만큼 정수 배열 생성
  # sum: 더하는 함수
  print(sum(range(1, n + 1)))

sum_up_to_n(10)

def sum_even_numbers():
  n = int(input())
  if n == 0:
      print("종료")
  
  # range: 입력 받은 만큼 정수 배열 생성
  # sum: 더하는 함수
  # 2의 배수를 알아내는 함수
  even_sum = sum(i for i in range(1, n + 1) if i % 2 == 0)
  print(f"1부터 {n}까지의 짝수 합은 {even_sum}입니다.")
        
        
sum_even_numbers()

def divide_numbers():
  try:
    a = int(input())
    b = int(input())

    # / : 실수 나눗셈
    # // : 정수 나눗셈
    print(a // b)
  except (ZeroDivisionError, ValueError):
    print("잘못된 입력입니다.")
      
divide_numbers()

def compress_string(s):
  result = ""
  count = 1
  current_char = s[0]
  
  for i in range(1, len(s)):
    if s[i] == current_char:
      count +=1
    else:
      result += current_char + str(count)
      current_char = s[i]
      count = 1
  result += current_char + str(count)
  print(result)

compress_string("aabcccccaaaaaaaa")

def add_numbers():
  while True:
    try: 
        a = int(input("첫 번째 숫자를 입력하세요: "))
        b = int(input("두 번째 숫자를 입력하세요: "))
        print(f"{a} + {b} = {sum((a, b))}")
        break  # 두 숫자가 모두 유효하면 반복 종료
    except ValueError:
      print("올바른 숫자를 입력하세요.")
      
add_numbers()

def count_down(seconds):
  print("타이머 시작!")
  for i in range(seconds, 0, -1):
    print(i)
    time.sleep(1)
  print("타이머 종료!")
  
count_down(5)

class TimeTracker:
  def start(self):
    self.start_time = datetime.now()
    print(self.start_time)
  def end(self):
    self.end_time = datetime.now()
    print(self.end_time)
  def get_elapsed_time(self):
    elapsed = self.end_time - self.start_time
    elapsed_minutes = int(elapsed.total_seconds() // 60)
    return elapsed_minutes
    
    
study_session = TimeTracker()
study_session.start()
study_session.end()
print("활동 시간:", study_session.get_elapsed_time(), "분")
 
class Contact:
  def __init__(self, name, phone, email):
    self.name = name
    self.phone = phone
    self.email = email
  
  def __str__(self):
    return f"이름: {self.name}\n전화번호: {self.phone}\n이메일: {self.email}"

    
friend = Contact("Jane Doe", "010-1234-5678", "jane@example.com")
print(friend)


class VoteSystem:
  def __init__(self):
    self.candidates = {}
    
  def add_candidate(self, name):
    if name not in self.candidates:
      self.candidates[name] = 0
      print(f"{name} 후보가 성공적으로 등록되었습니다.")
  
  def vote(self, name: str):
    if name in self.candidates:
      self.candidates[name] += 1
      print(f"{name}에게 투표하였습니다.")
      
  def get_results(self):
    print("투표 결과:")
    for name, votes in self.candidates.items():
      # 1보다 크면 복수형을 위해서 's' if votes != 1 else '' 사용
      print(f"{name}: {votes} vote{'s' if votes != 1 else ''}")
        
voting_system = VoteSystem()
voting_system.add_candidate("Alice")
voting_system.add_candidate("Bob")
voting_system.add_candidate("Charlie")
voting_system.vote("Alice")
voting_system.vote("Alice")
voting_system.vote("Bob")

voting_system.get_results()

class BankAccount:
  def __init__(self, number, name, accout):
    self.number = number
    self.name = name
    self.accout = accout
    
    print(f"{self.name}님의 계좌 {self.number}가 개설되었습니다. 초기 잔액: {self.accout}원")
  def deposit(self, accout):
    self.accout += accout
    
    print(f"{accout}원이 입금되었습니다. 현재 잔액: {self.accout}원")

  def withdraw(self, accout):
    if self.accout < accout:
      print("출금을 할 수 없어요!!")
    else:
      self.accout -= accout
      print(f"{accout}원이 출금되었습니다. 현재 잔액: {self.accout}원")
  
  def get_balance(self):
    return self.accout
  
my_account = BankAccount("123-456-789", "김철수", 100000)
my_account.deposit(50000)
my_account.withdraw(20000)
print(f"현재 잔액: {my_account.get_balance()}원")

class EmployeeManager:
  employees = []
  def __init__(self, name, salary):
    self.name = name
    self.salary = salary
    EmployeeManager.employees.append((self.name, self.salary))
    print(f"{self.name} 님이 추가되었습니다. 급여: {self.salary}원")

  @classmethod
  def calculate_average_salary(cls):
    if not cls.employees:
      print("직원이 없습니다.")
      return 0

    total_salary = sum(salary for _, salary in cls.employees)
    average_salary = total_salary // len(cls.employees)
    print(f"전체 직원의 평균 급여: {average_salary}원")
    return average_salary
  
emp1 = EmployeeManager("홍길동", 50000)
emp2 = EmployeeManager("김철수", 60000)

EmployeeManager.calculate_average_salary()

class ReservationSystem:
    def __init__(self, store_name):
        self.store_name = store_name
        self.reservations = []  # 예약 리스트: (이름, 날짜, 인원수) 형태의 튜플 저장

    def add_reservation(self, name, date, people):
        self.reservations.append((name, date, people))
        
    def list_reservations(self):
        print(f"{self.store_name} 예약 목록:")
        if not self.reservations:
            print("- 현재 예약이 없습니다.")
        else:
            for name, date, people in self.reservations:
                print(f"- {name}, {date}, {people}명")

    @classmethod
    def sum_reservations(cls, branches):
        total = 0
        for branch in branches:
            total += len(branch.reservations)
        return total
      
restaurant1 = ReservationSystem("강남점")
restaurant2 = ReservationSystem("홍대점")

restaurant1.add_reservation("홍길동", "2024-05-20", 4)
restaurant2.add_reservation("김철수", "2024-05-21", 2)

restaurant1.list_reservations()
restaurant2.list_reservations()

total = ReservationSystem.sum_reservations([restaurant1, restaurant2])
print(f"전체 레스토랑 예약 수: {total}")