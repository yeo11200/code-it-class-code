# - 클래스: 객체의 설계도(타입). '무엇을 가질지(속성), 무엇을 할지(메서드)' 정의.
# - 인스턴스: 클래스로부터 실제로 만들어진 개별 객체(실물).
# - 속성: 객체가 '가지고 있는 데이터'(인스턴스 속성) 또는 클래스가 공유하는 값(클래스 속성).
# - 객체: 메모리에 존재하는 모든 값. 파이썬에 존재하는 모든 값은 객체이며, 어떤 클래스(타입)에 속함.
# - self: "지금 이 인스턴스 자신"을 가리키는 첫 번째 매개변수 이름(관례).

# 1) 클래스(Class) 정의와 인스턴스(Instance) 생성
class Dog:
    # (1) 클래스 속성(class attribute): 모든 인스턴스가 공유
    species = "Canis familiaris"

    # (2) 생성자: 인스턴스가 만들어질 때 호출, 'self'는 만들어지는 그 객체 자신
    def __init__(self, name, age):
        # (3) 인스턴스 속성(instance attribute): 각 인스턴스마다 다를 수 있음
        self.name = name
        self.age = age

    # (4) 인스턴스 메서드: 인스턴스 상태(self.*)를 읽거나 변경
    def bark(self):
        return f"{self.name}가 멍멍!"

    def get_human_age(self):
        # 그냥 예시: 개 나이 * 7
        return self.age * 7

# 인스턴스(객체) 만들기
dog1 = Dog("바둑이", 3)
dog2 = Dog("초코", 5)

print(dog1.bark())                   # "바둑이가 멍멍!"
print(dog2.get_human_age())          # 35
print(dog1.species, dog2.species)    # 공통 클래스 속성 접근

class MathUtil:
    scale = 10

    # 인스턴스 메서드: self 필요(인스턴스 상태 사용)
    def times_scale(self, x):
        return x * self.scale

    # 클래스 메서드: cls로 클래스 자체를 받음(클래스 속성 다룰 때)
    @classmethod
    def update_scale(cls, new_scale):
        cls.scale = new_scale

    # 정적 메서드: self/cls 불필요. 관련 함수 묶어두는 용도
    @staticmethod
    def is_even(x):
        return x % 2 == 0

m = MathUtil()
print(m.times_scale(3))    # 30
MathUtil.update_scale(5)
print(m.times_scale(3))    # 15  (클래스 속성이 바뀌어 영향)
print(MathUtil.is_even(4)) # True