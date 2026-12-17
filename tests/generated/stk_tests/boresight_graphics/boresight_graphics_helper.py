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

from test_util import *
from ansys.stk.core.utilities.colors import *
from ansys.stk.core.stkobjects import *


class BoresightGraphicsHelper(object):
    # region TestBoresightGraphicsInterface
    def TestBoresightGraphicsInterface(self, bsg: "BoresightGraphics"):
        Assert.assertIsNotNone(bsg)

        bsg.show = False
        Assert.assertFalse(bsg.show)
        bsg.show = True
        Assert.assertTrue(bsg.show)

        myColor: Color = Colors.White
        bsg.color = myColor
        Assert.assertEqual(myColor, bsg.color)
        bsg.color = Colors.Red
        Assert.assertEqual(Colors.Red, bsg.color)

        bsg.marker_style = "Star"
        Assert.assertEqual("Star", bsg.marker_style)
        bsg.marker_style = "Square"
        Assert.assertEqual("Square", bsg.marker_style)

    # endregion
