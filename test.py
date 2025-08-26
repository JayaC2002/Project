class B:
    def method_a(self):
        print("Method B")
class A:
    def method_a(self):
        print("Method A")

class C(A, B):
    def __init__(self):
        print("C initialized")
c = C()
c.method_a()
# What will be the output of this code?