class Test(object):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

    # def __repr__(self):
    #     return f"Test({self.name!r})"

    def __or__(self, other):
        #return [self, other]       这种不能a|b|c,因为a|b是list型，没有定义|
        return MySequence(self, other)

class MySequence(object):
    def __init__(self, *args):
        self.sequence = []
        #   *args是可变参数，表示传几个参数都可以
        for arg in args:
            self.sequence.append(arg)

    def __or__(self, other):
        self.sequence.append(other)
        return self

    def run(self):
        for arg in self.sequence:
            print(arg)

if __name__ == "__main__":
    a = Test("a")
    b = Test("b")
    c = Test("c")

    d = a | b | c
    d.run()
    print(d.sequence)
    print(type(d))