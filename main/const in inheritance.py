class A:
 def __init__(self):
     print("in A init")
     def feature1(self):
         print("feature1 working")
     def feature2(self):
        print("feature 2 working")
class B(A):
    def __init__(self):
        super().__init__()
        print("in B init")
    def feature1(self):
        print("features 1 is working")
    def feature4(self):
        print("feature 4 is working")
a1=B()
