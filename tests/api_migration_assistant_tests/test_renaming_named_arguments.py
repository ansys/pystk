# Copyright (C) 2022 - 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

from runner import run


def test_rename_single_method_with_one_named_argument():
    run(
        """
        class MyClass:
            def MyMethod(self, TestArg):
                pass
        """,
        """
        {
            "NamedArgumentMappings": [
                { "ParentScope": "MyClass.MyMethod", "OldName": "TestArg", "NewName": "new_test_arg" }
            ]
        }
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethod(TestArg=5)
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethod(new_test_arg=5)
        """,
    )


def test_rename_single_method_with_multiple_named_arguments():
    run(
        """
        class MyClass:
            def MyMethod(self, TestArgOne, TestArgTwo, TestArgThree):
                pass
        """,
        """
        {
            "NamedArgumentMappings": [
                { "ParentScope": "MyClass.MyMethod", "OldName": "TestArgOne", "NewName": "new_test_arg1" },
                { "ParentScope": "MyClass.MyMethod", "OldName": "TestArgTwo", "NewName": "new_test_arg2" },
                { "ParentScope": "MyClass.MyMethod", "OldName": "TestArgThree", "NewName": "new_test_arg3" }
            ]
        }
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethod(TestArgOne=1, TestArgTwo=2, TestArgThree=3)
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethod(new_test_arg1=1, new_test_arg2=2, new_test_arg3=3)
        """,
    )


def test_rename_single_method_with_mixed_positional_and_named_arguments():
    run(
        """
        class MyClass:
            def MyMethod(self, TestArgOne, TestArgTwo, TestArgThree):
                pass
        """,
        """
        {
            "NamedArgumentMappings": [
                { "ParentScope": "MyClass.MyMethod", "OldName": "TestArgOne", "NewName": "new_test_arg1" },
                { "ParentScope": "MyClass.MyMethod", "OldName": "TestArgTwo", "NewName": "new_test_arg2" },
                { "ParentScope": "MyClass.MyMethod", "OldName": "TestArgThree", "NewName": "new_test_arg3" }
            ]
        }
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethod(1, 2, TestArgThree=3)
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethod(1, 2, new_test_arg3=3)
        """,
    )


def test_rename_chained_methods_with_mixed_positional_and_named_arguments():
    run(
        """
        class MyClass:
            def MyMethodOne(self, MyMethodOneArgOne, MyMethodOneArgTwo, MyMethodOneArgThree):
                return self
            def MyMethodTwo(self, MyMethodTwoArgOne, MyMethodTwoArgTwo):
                return self
        """,
        """
        {
            "NamedArgumentMappings": [
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgOne", "NewName": "my_method_one_arg_one" },
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgTwo", "NewName": "my_method_one_arg_two" },
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgThree", "NewName": "my_method_one_arg_three" },
                { "ParentScope": "MyClass.MyMethodTwo", "OldName": "MyMethodTwoArgOne", "NewName": "my_method_two_arg_one" }
            ]
        }
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethodOne(1, 2, MyMethodOneArgThree=3).MyMethodTwo(MyMethodTwoArgOne=4, MyMethodTwoArgTwo=5)
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethodOne(1, 2, my_method_one_arg_three=3).MyMethodTwo(my_method_two_arg_one=4, MyMethodTwoArgTwo=5)
        """,
    )


def test_rename_nested_methods_with_mixed_positional_and_named_arguments():
    run(
        """
        class MyClass:
            def MyMethodOne(self, MyMethodOneArgOne, MyMethodOneArgTwo, MyMethodOneArgThree):
                return 5
            def MyMethodTwo(self, MyMethodTwoArgOne, MyMethodTwoArgTwo):
                pass
        """,
        """
        {
            "NamedArgumentMappings": [
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgOne", "NewName": "my_method_one_arg_one" },
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgTwo", "NewName": "my_method_one_arg_two" },
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgThree", "NewName": "my_method_one_arg_three" },
                { "ParentScope": "MyClass.MyMethodTwo", "OldName": "MyMethodTwoArgOne", "NewName": "my_method_two_arg_one" },
                { "ParentScope": "MyClass.MyMethodTwo", "OldName": "MyMethodTwoArgTwo", "NewName": "my_method_two_arg_two" }
            ]
        }
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethodOne(1, 2, MyMethodOneArgThree=m.MyMethodTwo(MyMethodTwoArgOne=4, MyMethodTwoArgTwo=5))
        """,
        """
        from api import MyClass

        def main():
            m = MyClass()
            m.MyMethodOne(1, 2, my_method_one_arg_three=m.MyMethodTwo(my_method_two_arg_one=4, my_method_two_arg_two=5))
        """,
    )


def test_rename_nested_methods_with_mixed_positional_and_named_arguments_and_external_call():
    run(
        """
        class MyClass:
            def MyMethodOne(self, MyMethodOneArgOne, MyMethodOneArgTwo, MyMethodOneArgThree):
                return 1
            def MyMethodTwo(self, MyMethodTwoArgOne, MyMethodTwoArgTwo):
                return 2
        """,
        """
        {
            "NamedArgumentMappings": [
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgOne", "NewName": "my_method_one_arg_one" },
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgTwo", "NewName": "my_method_one_arg_two" },
                { "ParentScope": "MyClass.MyMethodOne", "OldName": "MyMethodOneArgThree", "NewName": "my_method_one_arg_three" },
                { "ParentScope": "MyClass.MyMethodTwo", "OldName": "MyMethodTwoArgOne", "NewName": "my_method_two_arg_one" },
                { "ParentScope": "MyClass.MyMethodTwo", "OldName": "MyMethodTwoArgTwo", "NewName": "my_method_two_arg_two" }
            ]
        }
        """,
        """
        from api import MyClass
        import math

        def main():
            m = MyClass()
            m.MyMethodOne(1, 2, MyMethodOneArgThree=math.sin(m.MyMethodTwo(MyMethodTwoArgOne=4, MyMethodTwoArgTwo=5)))
        """,
        """
        from api import MyClass
        import math

        def main():
            m = MyClass()
            m.MyMethodOne(1, 2, my_method_one_arg_three=math.sin(m.MyMethodTwo(my_method_two_arg_one=4, my_method_two_arg_two=5)))
        """,
    )
