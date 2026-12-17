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

import pytest
from test_util import *
from access_constraints.access_constraint_helper import *
from antenna.antenna_helper import *
from assertion_harness import *
from boresight_graphics.boresight_graphics_helper import *
from chain_analysis_options_helper import *
from display_times_helper import *
from interfaces.stk_objects import *
from orientation_helper import *
from stk_util_helper import *
from vehicle.vehicle_vo import *
from parameterized import *
from ansys.stk.core.utilities.colors import *

from ansys.stk.core.stkobjects import *
from ansys.stk.core.stkutil import *

from ansys.stk.core.analysis_workbench import *


# region EarlyBoundTests
class EarlyBoundTests(TestBase):
    def __init__(self, *args, **kwargs):
        super(EarlyBoundTests, self).__init__(*args, **kwargs)

    # region DataMembers
    ANTENNA_NAME: str = "AntennaTest"
    FFD_ANTENNA_NAME: str = "FfdAntennaTest"
    oSat: "ISTKObject" = None
    oAntenna: "ISTKObject" = None
    antenna: "Antenna" = None
    antennaVO: "AntennaGraphics3D" = None
    VOVector: "Graphics3DVector" = None
    antennaVolumeGraphics: "AntennaVolumeGraphics" = None
    antennaGraphics: "AntennaGraphics" = None
    antennaContourGraphics: "AntennaContourGraphics" = None
    antennaContour: "IAntennaContour" = None
    antennaContourGain: "AntennaContourGain" = None
    antennaOrientation: "IOrientation" = None
    ffdAntennaModel: "AntennaModelANSYSffdFormat" = None
    # endregion

    # region OneTimeSetUp
    @staticmethod
    def setUpClass():
        try:
            TestBase.Initialize()
            TestBase.LoadTestScenario(Path.Combine("AntennaTests", "AntennaTests.sc"))

            EarlyBoundTests.oSat = TestBase.Application.current_scenario.children["Satellite1"]
            EarlyBoundTests.oAntenna = EarlyBoundTests.oSat.children.new(
                STKObjectType.ANTENNA, EarlyBoundTests.ANTENNA_NAME
            )
            EarlyBoundTests.antenna = clr.CastAs(EarlyBoundTests.oAntenna, Antenna)
            EarlyBoundTests.antennaOrientation = EarlyBoundTests.antenna.orientation

            ffdAntennaObject: "Antenna" = clr.CastAs(
                EarlyBoundTests.oSat.children.new(STKObjectType.ANTENNA, EarlyBoundTests.FFD_ANTENNA_NAME), Antenna
            )
            ffdAntennaObject.model_component_linking.set_component("ANSYS ffd Format")
            EarlyBoundTests.ffdAntennaModel = clr.CastAs(
                ffdAntennaObject.model_component_linking.component, AntennaModelANSYSffdFormat
            )
            if not TestBase.NoGraphicsMode:
                EarlyBoundTests.antennaVO = EarlyBoundTests.antenna.graphics_3d
                EarlyBoundTests.VOVector = EarlyBoundTests.antennaVO.vector
                EarlyBoundTests.antennaVolumeGraphics = EarlyBoundTests.antennaVO.volume_graphics
                EarlyBoundTests.antennaGraphics = EarlyBoundTests.antenna.graphics
                EarlyBoundTests.antennaContourGraphics = EarlyBoundTests.antennaGraphics.contour_graphics
                EarlyBoundTests.antennaContour = EarlyBoundTests.antennaContourGraphics.contour
                EarlyBoundTests.antennaContourGain = clr.CastAs(EarlyBoundTests.antennaContour, AntennaContourGain)

        except Exception as e:
            raise e

    # endregion

    # region SetUp
    def setUp(self):
        TestBase.Application.units_preferences.set_current_unit("AngleUnit", "deg")

        # Reset model type to default
        EarlyBoundTests.antenna.model_component_linking.set_component("Gaussian")

    # endregion

    # region TearDown
    def tearDown(self):
        TestBase.Application.units_preferences.reset_units()

    # endregion

    # region OneTimeTearDown
    @staticmethod
    def tearDownClass():
        if EarlyBoundTests.oSat.children.contains(STKObjectType.ANTENNA, EarlyBoundTests.ANTENNA_NAME):
            EarlyBoundTests.oSat.children.unload(STKObjectType.ANTENNA, EarlyBoundTests.ANTENNA_NAME)

        EarlyBoundTests.oAntenna = None
        if EarlyBoundTests.oSat.children.contains(STKObjectType.ANTENNA, EarlyBoundTests.FFD_ANTENNA_NAME):
            EarlyBoundTests.oSat.children.unload(STKObjectType.ANTENNA, EarlyBoundTests.FFD_ANTENNA_NAME)

        EarlyBoundTests.ffdAntennaModel = None

        TestBase.Uninitialize()

    # endregion

    # ----------------------------------------------------------------

    # region AccessConstraints
    @category("AccessConstraints Tests")
    def test_AccessConstraints(self):
        oHelper = AccessConstraintHelper(self.Units)
        oHelper.DoTest(
            EarlyBoundTests.oAntenna.access_constraints, EarlyBoundTests.oAntenna, TestBase.TemporaryDirectory
        )

    # endregion

    # region ChainAnalysisOptions
    @category("ChainAnalysisOptions Tests")
    def test_ChainAnalysisOptions(self):
        helper = ChainAnalysisOptionsHelper()
        helper.Run(EarlyBoundTests.antenna.chain_analysis_options, False)

    # endregion

    # region STKObject
    @category("Basic Tests")
    def test_STKObject(self):
        oHelper = STKObjectHelper()
        oFac: "ISTKObject" = TestBase.Application.current_scenario.children["Facility1"]
        oAntenna: "ISTKObject" = oFac.children.new(STKObjectType.ANTENNA, "Antenna1")
        Assert.assertIsNotNone(oAntenna)
        Assert.assertEqual(STKObjectType.ANTENNA, oAntenna.class_type)

        oHelper.Run(oAntenna)
        oHelper.TestObjectFilesArray(oAntenna.object_files)
        oFac.children.unload(STKObjectType.ANTENNA, oAntenna.instance_name)

    # endregion

    # region Orientation
    def test_Orientation(self):
        oHelper = OrientationTest(TestBase.Application.units_preferences)
        oHelper.Run(EarlyBoundTests.antennaOrientation, Orientations.All)

    # endregion

    # region OrientationPositionOffset
    def test_OrientationPositionOffset(self):
        orientationPositionOffset: "IOrientationPositionOffset" = clr.CastAs(
            EarlyBoundTests.antennaOrientation, IOrientationPositionOffset
        )
        cart3Vector: "ICartesian3Vector" = orientationPositionOffset.position_offset

        cart3Vector.x = 10
        Assert.assertEqual(10, cart3Vector.x)
        cart3Vector.y = 20
        Assert.assertEqual(20, cart3Vector.y)
        cart3Vector.z = 30
        Assert.assertEqual(30, cart3Vector.z)

        arCart3Vector = cart3Vector.to_array()
        Assert.assertEqual(3, len(arCart3Vector))
        Assert.assertEqual(10, arCart3Vector[0])
        Assert.assertEqual(20, arCart3Vector[1])
        Assert.assertEqual(30, arCart3Vector[2])

        cart3Vector.set(40, 50, 60)
        x: float = 0
        y: float = 0
        z: float = 0

        (x, y, z) = cart3Vector.get()
        Assert.assertEqual(40, x)
        Assert.assertEqual(50, y)
        Assert.assertEqual(60, z)

    # endregion

    # region DisplayTimes
    @category("Graphics Tests")
    def test_DisplayTimes(self):
        oHelper = DisplayTimesHelper(TestBase.Application)
        oHelper.Run(clr.CastAs(EarlyBoundTests.antenna, IDisplayTime))

    # endregion

    # region VOVectors
    @category("VO Tests")
    def test_VOVectors(self):
        oHelper = VOVectorsHelper(self.Units, TestBase.Application)
        oHelper.Run(EarlyBoundTests.VOVector, True)

    # endregion

    # region AntennaVolumeGenerator
    def test_AntennaVolumeGenerator(self):
        helper = AntennaVolumeGeneratorHelper(TestBase.Application)
        helper.Run(clr.CastAs(EarlyBoundTests.antenna, IAntennaVolumeGeneratorFactory))

    # endregion

    @staticmethod
    def TestSupportedModels(modelArray):
        if OSHelper.IsLinux():
            # HFSS Design not available for Linux
            Assert.assertEqual(55, len(modelArray))

        else:
            Assert.assertEqual(56, len(modelArray))

        sModelName: str

        for sModelName in modelArray:
            if (
                (
                    (
                        (
                            (
                                (
                                    (
                                        (
                                            (
                                                (
                                                    (
                                                        (
                                                            (
                                                                (
                                                                    (
                                                                        (
                                                                            (
                                                                                (
                                                                                    (
                                                                                        (
                                                                                            (
                                                                                                (
                                                                                                    (
                                                                                                        (
                                                                                                            (
                                                                                                                (
                                                                                                                    (
                                                                                                                        (
                                                                                                                            (
                                                                                                                                (
                                                                                                                                    (
                                                                                                                                        (
                                                                                                                                            (
                                                                                                                                                (
                                                                                                                                                    (
                                                                                                                                                        (
                                                                                                                                                            (
                                                                                                                                                                (
                                                                                                                                                                    (
                                                                                                                                                                        (
                                                                                                                                                                            (
                                                                                                                                                                                (
                                                                                                                                                                                    (
                                                                                                                                                                                        (
                                                                                                                                                                                            (
                                                                                                                                                                                                (
                                                                                                                                                                                                    (
                                                                                                                                                                                                        (
                                                                                                                                                                                                            (
                                                                                                                                                                                                                (
                                                                                                                                                                                                                    (
                                                                                                                                                                                                                        (
                                                                                                                                                                                                                            (
                                                                                                                                                                                                                                (
                                                                                                                                                                                                                                    (
                                                                                                                                                                                                                                        (
                                                                                                                                                                                                                                            sModelName
                                                                                                                                                                                                                                            == "ANSYS ffd Format"
                                                                                                                                                                                                                                        )
                                                                                                                                                                                                                                    )
                                                                                                                                                                                                                                    or (
                                                                                                                                                                                                                                        (
                                                                                                                                                                                                                                            sModelName
                                                                                                                                                                                                                                            == "Antenna Script"
                                                                                                                                                                                                                                        )
                                                                                                                                                                                                                                    )
                                                                                                                                                                                                                                )
                                                                                                                                                                                                                                or (
                                                                                                                                                                                                                                    (
                                                                                                                                                                                                                                        sModelName
                                                                                                                                                                                                                                        == "Bessel Aperture Circular"
                                                                                                                                                                                                                                    )
                                                                                                                                                                                                                                )
                                                                                                                                                                                                                            )
                                                                                                                                                                                                                            or (
                                                                                                                                                                                                                                (
                                                                                                                                                                                                                                    sModelName
                                                                                                                                                                                                                                    == "Bessel Envelope Aperture Circular"
                                                                                                                                                                                                                                )
                                                                                                                                                                                                                            )
                                                                                                                                                                                                                        )
                                                                                                                                                                                                                        or (
                                                                                                                                                                                                                            (
                                                                                                                                                                                                                                sModelName
                                                                                                                                                                                                                                == "Cosecant Squared"
                                                                                                                                                                                                                            )
                                                                                                                                                                                                                        )
                                                                                                                                                                                                                    )
                                                                                                                                                                                                                    or (
                                                                                                                                                                                                                        (
                                                                                                                                                                                                                            sModelName
                                                                                                                                                                                                                            == "Cosine Aperture Circular"
                                                                                                                                                                                                                        )
                                                                                                                                                                                                                    )
                                                                                                                                                                                                                )
                                                                                                                                                                                                                or (
                                                                                                                                                                                                                    (
                                                                                                                                                                                                                        sModelName
                                                                                                                                                                                                                        == "Cosine Aperture Rectangular"
                                                                                                                                                                                                                    )
                                                                                                                                                                                                                )
                                                                                                                                                                                                            )
                                                                                                                                                                                                            or (
                                                                                                                                                                                                                (
                                                                                                                                                                                                                    sModelName
                                                                                                                                                                                                                    == "Cosine Pedestal Aperture Circular"
                                                                                                                                                                                                                )
                                                                                                                                                                                                            )
                                                                                                                                                                                                        )
                                                                                                                                                                                                        or (
                                                                                                                                                                                                            (
                                                                                                                                                                                                                sModelName
                                                                                                                                                                                                                == "Cosine Pedestal Aperture Rectangular"
                                                                                                                                                                                                            )
                                                                                                                                                                                                        )
                                                                                                                                                                                                    )
                                                                                                                                                                                                    or (
                                                                                                                                                                                                        (
                                                                                                                                                                                                            sModelName
                                                                                                                                                                                                            == "Cosine Squared Aperture Circular"
                                                                                                                                                                                                        )
                                                                                                                                                                                                    )
                                                                                                                                                                                                )
                                                                                                                                                                                                or (
                                                                                                                                                                                                    (
                                                                                                                                                                                                        sModelName
                                                                                                                                                                                                        == "Cosine Squared Aperture Rectangular"
                                                                                                                                                                                                    )
                                                                                                                                                                                                )
                                                                                                                                                                                            )
                                                                                                                                                                                            or (
                                                                                                                                                                                                (
                                                                                                                                                                                                    sModelName
                                                                                                                                                                                                    == "Cosine Squared Pedestal Aperture Circular"
                                                                                                                                                                                                )
                                                                                                                                                                                            )
                                                                                                                                                                                        )
                                                                                                                                                                                        or (
                                                                                                                                                                                            (
                                                                                                                                                                                                sModelName
                                                                                                                                                                                                == "Cosine Squared Pedestal Aperture Rectangular"
                                                                                                                                                                                            )
                                                                                                                                                                                        )
                                                                                                                                                                                    )
                                                                                                                                                                                    or (
                                                                                                                                                                                        (
                                                                                                                                                                                            sModelName
                                                                                                                                                                                            == "Dipole"
                                                                                                                                                                                        )
                                                                                                                                                                                    )
                                                                                                                                                                                )
                                                                                                                                                                                or (
                                                                                                                                                                                    (
                                                                                                                                                                                        sModelName
                                                                                                                                                                                        == "Elevation Azimuth Cuts"
                                                                                                                                                                                    )
                                                                                                                                                                                )
                                                                                                                                                                            )
                                                                                                                                                                            or (
                                                                                                                                                                                (
                                                                                                                                                                                    sModelName
                                                                                                                                                                                    == "External Antenna Pattern"
                                                                                                                                                                                )
                                                                                                                                                                            )
                                                                                                                                                                        )
                                                                                                                                                                        or (
                                                                                                                                                                            (
                                                                                                                                                                                sModelName
                                                                                                                                                                                == "Gaussian"
                                                                                                                                                                            )
                                                                                                                                                                        )
                                                                                                                                                                    )
                                                                                                                                                                    or (
                                                                                                                                                                        (
                                                                                                                                                                            sModelName
                                                                                                                                                                            == "Gaussian Optical"
                                                                                                                                                                        )
                                                                                                                                                                    )
                                                                                                                                                                )
                                                                                                                                                                or (
                                                                                                                                                                    (
                                                                                                                                                                        sModelName
                                                                                                                                                                        == "GIMROC Antenna Pattern"
                                                                                                                                                                    )
                                                                                                                                                                )
                                                                                                                                                            )
                                                                                                                                                            or (
                                                                                                                                                                (
                                                                                                                                                                    sModelName
                                                                                                                                                                    == "GPS FRPA"
                                                                                                                                                                )
                                                                                                                                                            )
                                                                                                                                                        )
                                                                                                                                                        or (
                                                                                                                                                            (
                                                                                                                                                                sModelName
                                                                                                                                                                == "GPS Global"
                                                                                                                                                            )
                                                                                                                                                        )
                                                                                                                                                    )
                                                                                                                                                    or (
                                                                                                                                                        (
                                                                                                                                                            sModelName
                                                                                                                                                            == "Helix"
                                                                                                                                                        )
                                                                                                                                                    )
                                                                                                                                                )
                                                                                                                                                or (
                                                                                                                                                    (
                                                                                                                                                        sModelName
                                                                                                                                                        == "Hemispherical"
                                                                                                                                                    )
                                                                                                                                                )
                                                                                                                                            )
                                                                                                                                            or (
                                                                                                                                                (
                                                                                                                                                    sModelName
                                                                                                                                                    == "HFSS Design"
                                                                                                                                                )
                                                                                                                                            )
                                                                                                                                        )
                                                                                                                                        or (
                                                                                                                                            (
                                                                                                                                                sModelName
                                                                                                                                                == "HFSS EEP Array"
                                                                                                                                            )
                                                                                                                                        )
                                                                                                                                    )
                                                                                                                                    or (
                                                                                                                                        (
                                                                                                                                            sModelName
                                                                                                                                            == "IEEE 1979"
                                                                                                                                        )
                                                                                                                                    )
                                                                                                                                )
                                                                                                                                or (
                                                                                                                                    (
                                                                                                                                        sModelName
                                                                                                                                        == "IntelSat Antenna Pattern"
                                                                                                                                    )
                                                                                                                                )
                                                                                                                            )
                                                                                                                            or (
                                                                                                                                (
                                                                                                                                    sModelName
                                                                                                                                    == "Isotropic"
                                                                                                                                )
                                                                                                                            )
                                                                                                                        )
                                                                                                                        or (
                                                                                                                            (
                                                                                                                                sModelName
                                                                                                                                == "ITU-R BO1213 Co-Polar"
                                                                                                                            )
                                                                                                                        )
                                                                                                                    )
                                                                                                                    or (
                                                                                                                        (
                                                                                                                            sModelName
                                                                                                                            == "ITU-R BO1213 Cross-Polar"
                                                                                                                        )
                                                                                                                    )
                                                                                                                )
                                                                                                                or (
                                                                                                                    (
                                                                                                                        sModelName
                                                                                                                        == "ITU-R F1245-3"
                                                                                                                    )
                                                                                                                )
                                                                                                            )
                                                                                                            or (
                                                                                                                (
                                                                                                                    sModelName
                                                                                                                    == "ITU-R S1528 1.2 Circular"
                                                                                                                )
                                                                                                            )
                                                                                                        )
                                                                                                        or (
                                                                                                            (
                                                                                                                sModelName
                                                                                                                == "ITU-R S1528 1.2 Rectangular"
                                                                                                            )
                                                                                                        )
                                                                                                    )
                                                                                                    or (
                                                                                                        (
                                                                                                            sModelName
                                                                                                            == "ITU-R S1528 1.3"
                                                                                                        )
                                                                                                    )
                                                                                                )
                                                                                                or (
                                                                                                    (
                                                                                                        sModelName
                                                                                                        == "ITU-R S465-6"
                                                                                                    )
                                                                                                )
                                                                                            )
                                                                                            or (
                                                                                                (
                                                                                                    sModelName
                                                                                                    == "ITU-R S580-6"
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                        or (
                                                                                            (
                                                                                                sModelName
                                                                                                == "ITU-R S672-4 Circular"
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                    or (
                                                                                        (
                                                                                            sModelName
                                                                                            == "ITU-R S672-4 Rectangular"
                                                                                        )
                                                                                    )
                                                                                )
                                                                                or ((sModelName == "ITU-R S731"))
                                                                            )
                                                                            or ((sModelName == "Parabolic"))
                                                                        )
                                                                        or ((sModelName == "Pencil Beam"))
                                                                    )
                                                                    or ((sModelName == "Phased Array"))
                                                                )
                                                                or ((sModelName == "Rectangular Pattern"))
                                                            )
                                                            or ((sModelName == "Remcom Uan Format"))
                                                        )
                                                        or ((sModelName == "Simple Optical"))
                                                    )
                                                    or ((sModelName == "Sinc Integer Power Aperture Circular"))
                                                )
                                                or ((sModelName == "Sinc Integer Power Aperture Rectangular"))
                                            )
                                            or ((sModelName == "Sinc Real Power Aperture Circular"))
                                        )
                                        or ((sModelName == "Sinc Real Power Aperture Rectangular"))
                                    )
                                    or ((sModelName == "Square Horn"))
                                )
                                or ((sModelName == "Ticra GRASP Format"))
                            )
                            or ((sModelName == "Uniform Aperture Circular"))
                        )
                        or ((sModelName == "Uniform Aperture Rectangular"))
                    )
                    or ((sModelName == "ITU-R F1245-1"))
                )
                or ((sModelName == "ITU-R S465-5"))
            ) or ((sModelName == "ITU-R S580-5")):
                pass
            else:
                Assert.fail(("Unknown or untested Antenna Model: " + sModelName))

    # ----------------------------------------------------------------

    # region ModelComponentLinking
    def test_ModelComponentLinking(self):
        if OSHelper.IsLinux():
            # HFSS Design not available for Linux
            STKUtilHelper.TestComponentLinking(EarlyBoundTests.antenna.model_component_linking, 55)

        else:
            STKUtilHelper.TestComponentLinking(EarlyBoundTests.antenna.model_component_linking, 56)

        EarlyBoundTests.TestSupportedModels(EarlyBoundTests.antenna.model_component_linking.supported_components)

    # endregion

    # region Model
    @parameterized.expand(
        [
            ("ANSYS ffd Format",),
            ("Antenna Script",),
            ("Bessel Aperture Circular",),
            ("Bessel Envelope Aperture Circular",),
            ("Cosecant Squared",),
            ("Cosine Aperture Circular",),
            ("Cosine Aperture Rectangular",),
            ("Cosine Pedestal Aperture Circular",),
            ("Cosine Pedestal Aperture Rectangular",),
            ("Cosine Squared Aperture Circular",),
            ("Cosine Squared Aperture Rectangular",),
            ("Cosine Squared Pedestal Aperture Circular",),
            ("Cosine Squared Pedestal Aperture Rectangular",),
            ("Dipole",),
            ("Elevation Azimuth Cuts",),
            ("External Antenna Pattern",),
            ("Gaussian",),
            ("Gaussian Optical",),
            ("GIMROC Antenna Pattern",),
            ("GPS FRPA",),
            ("GPS Global",),
            ("Helix",),
            ("Hemispherical",),
            ("HFSS Design",),
            ("HFSS EEP Array",),
            ("IEEE 1979",),
            ("IntelSat Antenna Pattern",),
            ("Isotropic",),
            ("ITU-R BO1213 Co-Polar",),
            ("ITU-R BO1213 Cross-Polar",),
            ("ITU-R F1245-3",),
            ("ITU-R S1528 1.2 Circular",),
            ("ITU-R S1528 1.2 Rectangular",),
            ("ITU-R S1528 1.3",),
            ("ITU-R S465-6",),
            ("ITU-R S580-6",),
            ("ITU-R S672-4 Circular",),
            ("ITU-R S672-4 Rectangular",),
            ("ITU-R S731",),
            ("Parabolic",),
            ("Pencil Beam",),
            ("Phased Array",),
            ("Rectangular Pattern",),
            ("Remcom Uan Format",),
            ("Simple Optical",),
            ("Sinc Integer Power Aperture Circular",),
            ("Sinc Integer Power Aperture Rectangular",),
            ("Sinc Real Power Aperture Circular",),
            ("Sinc Real Power Aperture Rectangular",),
            ("Square Horn",),
            ("Ticra GRASP Format",),
            ("Uniform Aperture Circular",),
            ("Uniform Aperture Rectangular",),
            ("ITU-R F1245-1",),
            ("ITU-R S465-5",),
            ("ITU-R S580-5",),
        ]
    )
    def test_Model(self, modelName: str):
        if OSHelper.IsLinux():
            if modelName == "HFSS Design":
                Assert.skipTest("HFSS Design not available for Linux so ignore this test case")

        with pytest.raises(Exception, match=RegexSubstringMatch("Invalid component name")):
            EarlyBoundTests.antenna.model_component_linking.set_component("bogus")
        TestBase.Application.units_preferences.set_current_unit("FrequencyUnit", "GHz")

        EarlyBoundTests.antenna.model_component_linking.set_component(modelName)
        antennaModel: "IAntennaModel" = clr.CastAs(
            EarlyBoundTests.antenna.model_component_linking.component, IAntennaModel
        )
        Assert.assertEqual(modelName, antennaModel.name)

        antennaHelper = AntennaHelper(TestBase.Application)
        antennaHelper.Run(antennaModel, modelName, True)

    # endregion

    # region FFDExport

    @staticmethod
    def SetAntennaExternalFile(antennaModel: "IAntennaModel"):
        if clr.Is(antennaModel, AntennaModelANSYSffdFormat):
            AntennaHelper.SetTestFile(AntennaModelANSYSffdFormat(antennaModel))

        elif clr.Is(antennaModel, AntennaModelScriptPlugin):
            AntennaHelper.SetTestFile2(AntennaModelScriptPlugin(antennaModel))

        elif clr.Is(antennaModel, AntennaModelExternal):
            AntennaHelper.SetTestFile3(AntennaModelExternal(antennaModel))

        elif clr.Is(antennaModel, AntennaModelGIMROC):
            AntennaHelper.SetTestFile4(AntennaModelGIMROC(antennaModel))

        elif clr.Is(antennaModel, AntennaModelIEEE1979):
            AntennaHelper.SetTestFile5(AntennaModelIEEE1979(antennaModel))

        elif clr.Is(antennaModel, AntennaModelIntelSat):
            AntennaHelper.SetTestFile6(AntennaModelIntelSat(antennaModel))

        elif clr.Is(antennaModel, AntennaModelHfssEepArray):
            AntennaHelper.SetPlanarTestFile(AntennaModelHfssEepArray(antennaModel))

        elif clr.Is(antennaModel, AntennaModelRemcomUanFormat):
            AntennaHelper.SetTestFile8(AntennaModelRemcomUanFormat(antennaModel))

        elif clr.Is(antennaModel, AntennaModelTicraGRASPFormat):
            AntennaHelper.SetTestFile9(AntennaModelTicraGRASPFormat(antennaModel))

        elif clr.Is(antennaModel, AntennaModelElevationAzimuthCuts):
            AntennaHelper.SetTestFile7(AntennaModelElevationAzimuthCuts(antennaModel))

    def test_FFDExport(self):
        TestBase.Application.units_preferences.set_current_unit("FrequencyUnit", "GHz")

        supportedAntennaModels = EarlyBoundTests.antenna.model_component_linking.supported_components
        supportedAntennaModel: str
        for supportedAntennaModel in supportedAntennaModels:
            if supportedAntennaModel == "HFSS Design":
                continue
            if (supportedAntennaModel == "Antenna Script") and (not OSHelper.SupportsScriptPlugins()):
                continue

            EarlyBoundTests.antenna.model_component_linking.set_component(supportedAntennaModel)
            antennaModel: "IAntennaFarFieldDataPatternSource" = clr.CastAs(
                EarlyBoundTests.antenna.model_component_linking.component, IAntennaFarFieldDataPatternSource
            )
            if clr.Is(EarlyBoundTests.antenna.model_component_linking.component, IAntennaModelOpticalSimple):
                Assert.assertIsNone(
                    antennaModel,
                    String.Format(
                        "{0} Assertion: Expect optical antenna model to not cast to the IAntennaFarFieldDataPatternSource interface.",
                        supportedAntennaModel,
                    ),
                )

            else:
                Assert.assertIsNotNone(
                    antennaModel,
                    String.Format(
                        "{0} Assertion: Expect antenna model to cast to the IAntennaFarFieldDataPatternSource interface.",
                        supportedAntennaModel,
                    ),
                )

                EarlyBoundTests.SetAntennaExternalFile(IAntennaModel(antennaModel))

                outputFile: str = TestBase.PathCombine(Path.GetTempPath(), "AntennaExport.ffd")
                if File.Exists(outputFile):
                    File.Delete(outputFile)

                def code1():
                    nonlocal antennaModel, outputFile
                    antennaModel.export_far_field_data_to_file(0.0, 14.5, 0.0, 1.0, 1, 181, outputFile)

                ex = ExceptionAssert.Throws(code1)
                StringAssert.Contains(
                    "Invalid clockAngleCount parameter, value must be greater than or equal to 2",
                    str(ex),
                    String.Format("{0} Assertion:  Exception message mismatch", supportedAntennaModel),
                )

                def code2():
                    nonlocal antennaModel, outputFile
                    antennaModel.export_far_field_data_to_file(0.0, 14.5, 0.0, 1.0, 361, 1, outputFile)

                ex = ExceptionAssert.Throws(code2)
                StringAssert.Contains(
                    "Invalid coneAngleCount parameter, value must be greater than or equal to 2",
                    str(ex),
                    String.Format("{0} Assertion:  Exception message mismatch", supportedAntennaModel),
                )

                def code3():
                    nonlocal antennaModel, outputFile
                    antennaModel.export_far_field_data_to_file(0.0, 0.0, 0.0, 1.0, 361, 181, outputFile)

                ex = ExceptionAssert.Throws(code3)
                StringAssert.Contains(
                    "Invalid frequency parameter, value must be greater than 0.0 Hz",
                    str(ex),
                    String.Format("{0} Assertion:  Exception message mismatch", supportedAntennaModel),
                )

                def code4():
                    nonlocal antennaModel, outputFile
                    antennaModel.export_far_field_data_to_file(0.0, 14.5, 0.0, -0.5, 361, 181, outputFile)

                ex = ExceptionAssert.Throws(code4)
                StringAssert.Contains(
                    "Invalid polarizationAxialRatio parameter. Value must be greater than 1.0 or less than -1.0.",
                    str(ex),
                    String.Format("{0} Assertion:  Exception message mismatch", supportedAntennaModel),
                )

                def code5():
                    nonlocal antennaModel, outputFile
                    antennaModel.export_far_field_data_to_file(0.0, 14.5, 0.0, 0.5, 361, 181, outputFile)

                ex = ExceptionAssert.Throws(code5)
                StringAssert.Contains(
                    "Invalid polarizationAxialRatio parameter. Value must be greater than 1.0 or less than -1.0.",
                    str(ex),
                    String.Format("{0} Assertion:  Exception message mismatch", supportedAntennaModel),
                )

                def code6():
                    nonlocal antennaModel, outputFile
                    antennaModel.export_far_field_data_to_file(0.0, 14.5, -0.1, 1.0, 361, 181, outputFile)

                ex = ExceptionAssert.Throws(code6)
                StringAssert.Contains(
                    "Invalid polarizationTiltAngle parameter. Value outside valid range of 0 to 180 degrees",
                    str(ex),
                    String.Format("{0} Assertion:  Exception message mismatch", supportedAntennaModel),
                )

                def code7():
                    nonlocal antennaModel, outputFile
                    antennaModel.export_far_field_data_to_file(0.0, 14.5, 181, 1.0, 361, 181, outputFile)

                ex = ExceptionAssert.Throws(code7)
                StringAssert.Contains(
                    "Invalid polarizationTiltAngle parameter. Value outside valid range of 0 to 180 degrees",
                    str(ex),
                    String.Format("{0} Assertion:  Exception message mismatch", supportedAntennaModel),
                )

                def code8():
                    nonlocal antennaModel
                    antennaModel.export_far_field_data_to_file(0.0, 14.5, 0.0, 1.0, 361, 181, String.Empty)

                ex = ExceptionAssert.Throws(code8)
                StringAssert.Contains(
                    "Error opening ffd file",
                    str(ex),
                    String.Format("{0} Assertion:  Exception message mismatch", supportedAntennaModel),
                )

                try:
                    antennaModel.export_far_field_data_to_file(0.0, 14.5, 0.0, 1.0, 361, 181, outputFile)
                    Assert.assertTrue(File.Exists(outputFile))

                    # Load the exported FFD file back into the "Ansys ffd Format" antenna to make sure it is valid file.
                    EarlyBoundTests.ffdAntennaModel.filename = outputFile

                except Exception as exportEx:
                    raise Exception(String.Format("{0} Assertion: {1}", supportedAntennaModel, str(exportEx)))

                File.Delete(outputFile)

    # endregion

    # ----------------------------------------------------------------

    # region IAgAntennaGraphics_ShowBoresight
    @category("Graphics Tests")
    def test_IAgAntennaGraphics_ShowBoresight(self):
        EarlyBoundTests.antennaGraphics.show_boresight = True
        Assert.assertTrue(EarlyBoundTests.antennaGraphics.show_boresight)
        EarlyBoundTests.antennaGraphics.show_boresight = False
        Assert.assertFalse(EarlyBoundTests.antennaGraphics.show_boresight)

    # endregion

    # region IAgAntennaGraphics_BoresightColor
    @category("Graphics Tests")
    def test_IAgAntennaGraphics_BoresightColor(self):
        EarlyBoundTests.antennaGraphics.boresight_color = Colors.Red
        Assert.assertEqual(Colors.Red, EarlyBoundTests.antennaGraphics.boresight_color)
        EarlyBoundTests.antennaGraphics.boresight_color = Colors.Blue
        Assert.assertEqual(Colors.Blue, EarlyBoundTests.antennaGraphics.boresight_color)

    # endregion

    # region IAgAntennaGraphics_BoresightMarkerStyle
    @category("Graphics Tests")
    def test_IAgAntennaGraphics_BoresightMarkerStyle(self):
        EarlyBoundTests.antennaGraphics.boresight_marker_style = "Star"
        Assert.assertEqual("Star", EarlyBoundTests.antennaGraphics.boresight_marker_style)
        EarlyBoundTests.antennaGraphics.boresight_marker_style = "Square"
        Assert.assertEqual("Square", EarlyBoundTests.antennaGraphics.boresight_marker_style)

        with pytest.raises(Exception, match=RegexSubstringMatch("must be in")):
            EarlyBoundTests.antennaGraphics.boresight_marker_style = "Bogus"

    # endregion

    # region IAgAntennaGraphics_Show
    @category("Graphics Tests")
    def test_IAgAntennaGraphics_Show(self):
        EarlyBoundTests.antennaGraphics.show = True
        Assert.assertTrue(EarlyBoundTests.antennaGraphics.show)
        EarlyBoundTests.antennaGraphics.show = False
        Assert.assertFalse(EarlyBoundTests.antennaGraphics.show)

    # endregion

    # region IAgAntenna_BoresightGraphicsInterface
    @category("Graphics Tests")
    def test_IAgAntenna_BoresightGraphicsInterface(self):
        bsg: "BoresightGraphics" = clr.CastAs(EarlyBoundTests.antenna.graphics.boresight_graphics, BoresightGraphics)
        helper = BoresightGraphicsHelper()
        helper.TestBoresightGraphicsInterface(bsg)

        ag: "AntennaGraphics" = clr.CastAs(EarlyBoundTests.antenna.graphics, AntennaGraphics)
        ag.show_boresight = True
        Assert.assertTrue(bsg.show)
        ag.show_boresight = False
        Assert.assertFalse(bsg.show)

        bsg.show = True
        Assert.assertTrue(ag.show_boresight)
        bsg.show = False
        Assert.assertFalse(ag.show_boresight)

    # endregion

    # ----------------------------------------------------------------

    # region IAgAntennaContourGraphics_Show
    @category("Graphics Tests")
    def test_IAgAntennaContourGraphics_Show(self):
        EarlyBoundTests.antennaContourGraphics.show = True
        Assert.assertTrue(EarlyBoundTests.antennaContourGraphics.show)
        EarlyBoundTests.antennaContourGraphics.show = False
        Assert.assertFalse(EarlyBoundTests.antennaContourGraphics.show)

    # endregion

    # region IAgAntennaContourGraphics_SupportedContourTypes
    @category("Graphics Tests")
    def test_IAgAntennaContourGraphics_SupportedContourTypes(self):
        arSupportedContourTypes = EarlyBoundTests.antennaContourGraphics.supported_contour_types
        Assert.assertEqual(1, len(arSupportedContourTypes))
        Assert.assertEqual(AntennaContourType.GAIN, AntennaContourType(int(arSupportedContourTypes[0][0])))
        Assert.assertEqual("Antenna Gain", arSupportedContourTypes[0][1])

    # endregion

    # region IAgAntennaContourGraphics_IsContourTypeSupported
    @category("Graphics Tests")
    def test_IAgAntennaContourGraphics_IsContourTypeSupported(self):
        contourType: "AntennaContourType"
        for contourType in Enum.GetValues(clr.TypeOf(AntennaContourType)):
            if EarlyBoundTests.antennaContourGraphics.is_contour_type_supported(contourType):
                EarlyBoundTests.antennaContourGraphics.set_contour_type(contourType)
                Assert.assertEqual(contourType, EarlyBoundTests.antennaContourGraphics.contour.type)

            else:
                with pytest.raises(Exception, match=RegexSubstringMatch("is not supported")):
                    EarlyBoundTests.antennaContourGraphics.set_contour_type(contourType)

    # endregion

    # ----------------------------------------------------------------

    # region IAgAntennaContour_Type
    @category("Graphics Tests")
    def test_IAgAntennaContour_Type(self):
        Assert.assertEqual(AntennaContourType.GAIN, EarlyBoundTests.antennaContour.type)

    # endregion

    # region IAgAntennaContour_Altitude
    @category("Graphics Tests")
    def test_IAgAntennaContour_Altitude(self):
        EarlyBoundTests.antennaContour.show_at_altitude = True
        Assert.assertTrue(EarlyBoundTests.antennaContour.show_at_altitude)

        EarlyBoundTests.antennaContour.altitude = 100
        Assert.assertEqual(100, EarlyBoundTests.antennaContour.altitude)

        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            EarlyBoundTests.antennaContour.altitude = -100

        EarlyBoundTests.antennaContour.show_at_altitude = False
        Assert.assertFalse(EarlyBoundTests.antennaContour.show_at_altitude)

        with pytest.raises(Exception, match=RegexSubstringMatch("read only")):
            EarlyBoundTests.antennaContour.altitude = 100

    # endregion

    # region IAgAntennaContour_RelativeToMaxGain
    @category("Graphics Tests")
    def test_IAgAntennaContour_RelativeToMaxGain(self):
        EarlyBoundTests.antennaContour.relative_to_maximum_gain = True
        Assert.assertTrue(EarlyBoundTests.antennaContour.relative_to_maximum_gain)
        EarlyBoundTests.antennaContour.relative_to_maximum_gain = False
        Assert.assertFalse(EarlyBoundTests.antennaContour.relative_to_maximum_gain)

    # endregion

    # region IAgAntennaContour_Levels
    @category("Graphics Tests")
    def test_IAgAntennaContour_Levels(self):
        levelCollection: "AntennaContourLevelCollection" = clr.CastAs(
            EarlyBoundTests.antennaContour.levels, AntennaContourLevelCollection
        )
        Assert.assertEqual(0, levelCollection.count)

        levelCollection.add(2.0)
        Assert.assertEqual(1, levelCollection.count)
        Assert.assertTrue(levelCollection.contains(2.0))
        Assert.assertFalse(levelCollection.contains(4.0))
        Assert.assertFalse(levelCollection.contains(6.0))

        levelCollection.add(4.0)
        Assert.assertEqual(2, levelCollection.count)
        Assert.assertTrue(levelCollection.contains(2.0))
        Assert.assertTrue(levelCollection.contains(4.0))
        Assert.assertFalse(levelCollection.contains(6.0))

        levelCollection.add(6.0)
        Assert.assertEqual(3, levelCollection.count)
        Assert.assertTrue(levelCollection.contains(2.0))
        Assert.assertTrue(levelCollection.contains(4.0))
        Assert.assertTrue(levelCollection.contains(6.0))

        with pytest.raises(Exception, match=RegexSubstringMatch("already exists")):
            levelCollection.add(4.0)

        level: "AntennaContourLevel"

        for level in levelCollection:
            Assert.assertIsNotNone(level)

        i: int = 0
        while i < levelCollection.count:
            level: "AntennaContourLevel" = levelCollection[i]
            Assert.assertIsNotNone(level)

            i += 1

        with pytest.raises(Exception, match=RegexSubstringMatch("out of range")):
            level: "AntennaContourLevel" = levelCollection[5]

        level4: "AntennaContourLevel" = levelCollection.get_level(4.0)
        Assert.assertEqual(4.0, level4.value)
        level4.line_style = LineStyle.DASH_DOT_DOTTED
        Assert.assertEqual(LineStyle.DASH_DOT_DOTTED, level4.line_style)
        EarlyBoundTests.antennaContour.color_method = FigureOfMeritGraphics2DColorMethod.EXPLICIT
        level4.color = Colors.Red
        Assert.assertEqual(Colors.Red, level4.color)
        EarlyBoundTests.antennaContour.color_method = FigureOfMeritGraphics2DColorMethod.COLOR_RAMP
        color: Color = level4.color
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            level4.color = Colors.Red
        with pytest.raises(Exception, match=RegexSubstringMatch("Unable to find")):
            level8: "AntennaContourLevel" = levelCollection.get_level(8.0)

        levelCollection.remove_at(1)
        Assert.assertEqual(2, levelCollection.count)
        Assert.assertTrue(levelCollection.contains(2.0))
        Assert.assertFalse(levelCollection.contains(4.0))
        Assert.assertTrue(levelCollection.contains(6.0))

        levelCollection.remove(6.0)
        Assert.assertEqual(1, levelCollection.count)
        Assert.assertTrue(levelCollection.contains(2.0))
        Assert.assertFalse(levelCollection.contains(4.0))
        Assert.assertFalse(levelCollection.contains(6.0))

        levelCollection.clear()
        Assert.assertEqual(0, levelCollection.count)
        Assert.assertFalse(levelCollection.contains(2.0))
        Assert.assertFalse(levelCollection.contains(4.0))
        Assert.assertFalse(levelCollection.contains(6.0))

    # endregion

    # region IAgAntennaContour_Labels
    @category("Graphics Tests")
    def test_IAgAntennaContour_Labels(self):
        EarlyBoundTests.antennaContour.show_labels = True
        Assert.assertTrue(EarlyBoundTests.antennaContour.show_labels)

        EarlyBoundTests.antennaContour.number_of_label_decimal_digits = 0
        Assert.assertEqual(0, EarlyBoundTests.antennaContour.number_of_label_decimal_digits)
        EarlyBoundTests.antennaContour.number_of_label_decimal_digits = 12
        Assert.assertEqual(12, EarlyBoundTests.antennaContour.number_of_label_decimal_digits)

        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            EarlyBoundTests.antennaContour.number_of_label_decimal_digits = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            EarlyBoundTests.antennaContour.number_of_label_decimal_digits = 13

        EarlyBoundTests.antennaContour.show_labels = False
        Assert.assertFalse(EarlyBoundTests.antennaContour.show_labels)

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            EarlyBoundTests.antennaContour.number_of_label_decimal_digits = 1

    # endregion

    # region IAgAntennaContour_LineWidth
    @category("Graphics Tests")
    def test_IAgAntennaContour_LineWidth(self):
        EarlyBoundTests.antennaContour.line_width = LineWidth.WIDTH1
        Assert.assertEqual(LineWidth.WIDTH1, EarlyBoundTests.antennaContour.line_width)
        EarlyBoundTests.antennaContour.line_width = LineWidth.WIDTH5
        Assert.assertEqual(LineWidth.WIDTH5, EarlyBoundTests.antennaContour.line_width)

        with pytest.raises(Exception, match=RegexSubstringMatch("maximum value")):
            EarlyBoundTests.antennaContour.line_width = LineWidth.WIDTH6

    # endregion

    # region IAgAntennaContour_Colors
    @category("Graphics Tests")
    def test_IAgAntennaContour_Colors(self):
        EarlyBoundTests.antennaContour.color_method = FigureOfMeritGraphics2DColorMethod.COLOR_RAMP
        Assert.assertEqual(FigureOfMeritGraphics2DColorMethod.COLOR_RAMP, EarlyBoundTests.antennaContour.color_method)

        EarlyBoundTests.antennaContour.start_color = Colors.Red
        Assert.assertEqual(Colors.Red, EarlyBoundTests.antennaContour.start_color)
        EarlyBoundTests.antennaContour.stop_color = Colors.Blue
        Assert.assertEqual(Colors.Blue, EarlyBoundTests.antennaContour.stop_color)

        EarlyBoundTests.antennaContour.color_method = FigureOfMeritGraphics2DColorMethod.EXPLICIT
        Assert.assertEqual(FigureOfMeritGraphics2DColorMethod.EXPLICIT, EarlyBoundTests.antennaContour.color_method)

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            EarlyBoundTests.antennaContour.start_color = Colors.Red
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            EarlyBoundTests.antennaContour.stop_color = Colors.Red

    # endregion

    # ----------------------------------------------------------------

    # region IAgAntennaContourGain_SetNumPoints
    @parameterized.expand(
        [
            (-180, 180, 50, 7.347, 0, 90, 50, 1.837),
            (-180, 180, 3, 180, 0, 90, 50, 1.837),
            (-180, 180, 100000, 0.004, 0, 90, 50, 1.837),
            (-90, 90, 25, 7.5, 0, 90, 50, 1.837),
            (-180, 180, 50, 7.347, 0, 90, 2, 90),
            (-180, 180, 50, 7.347, 0, 90, 100000, 0),
            (-180, 180, 50, 7.347, -45, 45, 25, 3.75),
        ]
    )
    @category("Graphics Tests")
    def test_IAgAntennaContourGain_SetNumPoints(
        self,
        azStart: float,
        azStop: float,
        azNumPoints: int,
        azExpectedRes: float,
        elStart: float,
        elStop: float,
        elNumPoints: int,
        elExpectedRes: float,
    ):
        EarlyBoundTests.antennaContourGain.set_number_of_points(
            azStart, azStop, azNumPoints, elStart, elStop, elNumPoints
        )

        Assert.assertEqual(azStart, EarlyBoundTests.antennaContourGain.azimuth_start)
        Assert.assertEqual(azStop, EarlyBoundTests.antennaContourGain.azimuth_stop)
        Assert.assertEqual(azNumPoints, EarlyBoundTests.antennaContourGain.azimuth_number_of_points)
        Assert.assertAlmostEqual(azExpectedRes, EarlyBoundTests.antennaContourGain.azimuth_resolution, delta=0.001)

        Assert.assertEqual(elStart, EarlyBoundTests.antennaContourGain.elevation_start)
        Assert.assertEqual(elStop, EarlyBoundTests.antennaContourGain.elevation_stop)
        Assert.assertEqual(elNumPoints, EarlyBoundTests.antennaContourGain.elevation_number_of_points)
        Assert.assertAlmostEqual(elExpectedRes, EarlyBoundTests.antennaContourGain.elevation_resolution, delta=0.001)

        # Set back to defaults so other tests are not affected
        EarlyBoundTests.antennaContourGain.set_number_of_points(-180, 180, 50, 0, 90, 50)

    # endregion

    # region IAgAntennaContourGain_SetNumPoints_ExpectedException
    @parameterized.expand(
        [
            (-181, 180, 50, 0, 90, 50),
            (173, 180, 50, 0, 90, 50),
            (-180, -173, 50, 0, 90, 50),
            (-180, 181, 50, 0, 90, 50),
            (-180, 180, 1, 0, 90, 50),
            (-180, 180, 50, -181, 90, 50),
            (-180, 180, 50, 89, 90, 50),
            (-180, 180, 50, 0, 1, 50),
            (-180, 180, 50, 0, 181, 50),
            (-180, 180, 50, 0, 90, 1),
        ]
    )
    @category("Graphics Tests")
    def test_IAgAntennaContourGain_SetNumPoints_ExpectedException(
        self, azStart: float, azStop: float, azNumPoints: int, elStart: float, elStop: float, elNumPoints: int
    ):
        def code9():
            EarlyBoundTests.antennaContourGain.set_number_of_points(
                azStart, azStop, azNumPoints, elStart, elStop, elNumPoints
            )

        ex = ExceptionAssert.Throws(code9)
        StringAssert.Contains("is invalid", str(ex), "Exception message mismatch")

    # endregion

    # region IAgAntennaContourGain_SetNumPoints_ExpectedException2
    @parameterized.expand([(-180, 180, 1000001, 0, 90, 50), (-180, 180, 50, 0, 90, 1000001)])
    @category("Graphics Tests")
    def test_IAgAntennaContourGain_SetNumPoints_ExpectedException2(
        self, azStart: float, azStop: float, azNumPoints: int, elStart: float, elStop: float, elNumPoints: int
    ):
        def code10():
            EarlyBoundTests.antennaContourGain.set_number_of_points(
                azStart, azStop, azNumPoints, elStart, elStop, elNumPoints
            )

        ex = ExceptionAssert.Throws(code10)
        StringAssert.Contains("16 million", str(ex), "Exception message mismatch")

    # endregion

    # region IAgAntennaContourGain_SetResolution
    @parameterized.expand(
        [
            (-180, 180, 50, 7.347, 0, 90, 50, 1.837),
            (-180, 180, 3, 180, 0, 90, 50, 1.837),
            (-180, 180, 90001, 0.004, 0, 90, 50, 1.837),
            (-90, 90, 25, 7.5, 0, 90, 50, 1.837),
            (-180, 180, 50, 7.347, 0, 90, 2, 90),
            (-180, 180, 50, 7.347, 0, 90, 90001, 0.001),
            (-180, 180, 50, 7.347, -45, 45, 25, 3.75),
        ]
    )
    @category("Graphics Tests")
    def test_IAgAntennaContourGain_SetResolution(
        self,
        azStart: float,
        azStop: float,
        azExpectedNumPoints: float,
        azRes: float,
        elStart: float,
        elStop: float,
        elExpectedNumPoints: float,
        elRes: float,
    ):
        EarlyBoundTests.antennaContourGain.set_resolution(azStart, azStop, azRes, elStart, elStop, elRes)

        Assert.assertEqual(azStart, EarlyBoundTests.antennaContourGain.azimuth_start)
        Assert.assertEqual(azStop, EarlyBoundTests.antennaContourGain.azimuth_stop)
        Assert.assertAlmostEqual(azRes, EarlyBoundTests.antennaContourGain.azimuth_resolution, delta=0.001)
        Assert.assertAlmostEqual(
            azExpectedNumPoints, EarlyBoundTests.antennaContourGain.azimuth_number_of_points, delta=3.0
        )

        Assert.assertEqual(elStart, EarlyBoundTests.antennaContourGain.elevation_start)
        Assert.assertEqual(elStop, EarlyBoundTests.antennaContourGain.elevation_stop)
        Assert.assertAlmostEqual(elRes, EarlyBoundTests.antennaContourGain.elevation_resolution, delta=0.001)
        Assert.assertAlmostEqual(
            elExpectedNumPoints, EarlyBoundTests.antennaContourGain.elevation_number_of_points, delta=2.0
        )

        # Set back to defaults so other tests are not affected
        EarlyBoundTests.antennaContourGain.set_resolution(-180, 180, 50, 0, 90, 50)

    # endregion

    # region IAgAntennaContourGain_SetResolution_ExpectedException
    @parameterized.expand(
        [
            (-181, 180, 7.347, 0, 90, 1.837),
            (173, 180, 7.347, 0, 90, 1.837),
            (-180, -173, 7.347, 0, 90, 1.837),
            (-180, 181, 7.347, 0, 90, 1.837),
            (-180, 180, 0, 0, 90, 1.837),
            (-180, 180, 1000001, 0, 90, 1.837),
            (-180, 180, 50, -181, 90, 50),
            (-180, 180, 50, 89, 90, 50),
            (-180, 180, 50, 0, 1, 50),
            (-180, 180, 50, 0, 181, 50),
            (-180, 180, 7.347, 0, 90, 0),
            (-180, 180, 7.347, 0, 90, 1000001),
        ]
    )
    @category("Graphics Tests")
    def test_IAgAntennaContourGain_SetResolution_ExpectedException(
        self, azStart: float, azStop: float, azRes: float, elStart: float, elStop: float, elRes: float
    ):
        def code11():
            EarlyBoundTests.antennaContourGain.set_resolution(azStart, azStop, azRes, elStart, elStop, elRes)

        ex = ExceptionAssert.Throws(code11)
        StringAssert.Contains("is invalid", str(ex), "Exception message mismatch")

    # endregion

    # ----------------------------------------------------------------

    # region IAgAntennaVO_ShowBoreSight
    @category("VO Tests")
    def test_IAgAntennaVO_ShowBoreSight(self):
        EarlyBoundTests.antennaVO.show_boresight = True
        Assert.assertTrue(EarlyBoundTests.antennaVO.show_boresight)
        EarlyBoundTests.antennaVO.show_boresight = False
        Assert.assertFalse(EarlyBoundTests.antennaVO.show_boresight)

    # endregion

    # region IAgAntennaVO_ShowContours
    @category("VO Tests")
    def test_IAgAntennaVO_ShowContours(self):
        EarlyBoundTests.antennaVO.show_contours = True
        Assert.assertTrue(EarlyBoundTests.antennaVO.show_contours)
        EarlyBoundTests.antennaVO.show_contours = False
        Assert.assertFalse(EarlyBoundTests.antennaVO.show_contours)

    # endregion

    # ----------------------------------------------------------------

    # region IAgAntennaVolumeGraphics_Show
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_Show(self):
        EarlyBoundTests.antennaVolumeGraphics.show = False
        Assert.assertFalse(EarlyBoundTests.antennaVolumeGraphics.show)
        EarlyBoundTests.antennaVolumeGraphics.show = True
        Assert.assertTrue(EarlyBoundTests.antennaVolumeGraphics.show)

    # endregion

    # region IAgAntennaVolumeGraphics_Wireframe
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_Wireframe(self):
        EarlyBoundTests.antennaVolumeGraphics.show = False

        with pytest.raises(Exception, match=RegexSubstringMatch("Cannot modify read-only")):
            EarlyBoundTests.antennaVolumeGraphics.wireframe = True

        EarlyBoundTests.antennaVolumeGraphics.show = True

        EarlyBoundTests.antennaVolumeGraphics.wireframe = False
        Assert.assertFalse(EarlyBoundTests.antennaVolumeGraphics.wireframe)
        EarlyBoundTests.antennaVolumeGraphics.wireframe = True
        Assert.assertTrue(EarlyBoundTests.antennaVolumeGraphics.wireframe)

    # endregion

    # region IAgAntennaVolumeGraphics_GainScale
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_GainScale(self):
        EarlyBoundTests.antennaVolumeGraphics.show = False

        with pytest.raises(Exception, match=RegexSubstringMatch("Cannot modify a read only")):
            EarlyBoundTests.antennaVolumeGraphics.gain_scale = 1

        EarlyBoundTests.antennaVolumeGraphics.show = True

        EarlyBoundTests.antennaVolumeGraphics.gain_scale = 1
        Assert.assertEqual(1, EarlyBoundTests.antennaVolumeGraphics.gain_scale)
        EarlyBoundTests.antennaVolumeGraphics.gain_scale = 10000.0
        Assert.assertEqual(10000.0, EarlyBoundTests.antennaVolumeGraphics.gain_scale)
        with pytest.raises(Exception, match=RegexSubstringMatch("is invalid")):
            EarlyBoundTests.antennaVolumeGraphics.gain_scale = 0
        with pytest.raises(Exception, match=RegexSubstringMatch("is invalid")):
            EarlyBoundTests.antennaVolumeGraphics.gain_scale = 10001.0

    # endregion

    # region IAgAntennaVolumeGraphics_MinimumDisplayedGain
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_MinimumDisplayedGain(self):
        EarlyBoundTests.antennaVolumeGraphics.show = False

        with pytest.raises(Exception, match=RegexSubstringMatch("Cannot modify a read only")):
            EarlyBoundTests.antennaVolumeGraphics.minimum_displayed_gain = 1

        EarlyBoundTests.antennaVolumeGraphics.show = True

        EarlyBoundTests.antennaVolumeGraphics.minimum_displayed_gain = -100
        Assert.assertEqual(-100, EarlyBoundTests.antennaVolumeGraphics.minimum_displayed_gain)
        EarlyBoundTests.antennaVolumeGraphics.minimum_displayed_gain = 200
        Assert.assertEqual(200, EarlyBoundTests.antennaVolumeGraphics.minimum_displayed_gain)
        with pytest.raises(Exception, match=RegexSubstringMatch("is invalid")):
            EarlyBoundTests.antennaVolumeGraphics.minimum_displayed_gain = -101
        with pytest.raises(Exception, match=RegexSubstringMatch("is invalid")):
            EarlyBoundTests.antennaVolumeGraphics.minimum_displayed_gain = 201

    # endregion

    # region IAgAntennaVolumeGraphics_SetNumPoints
    @parameterized.expand(
        [
            (-180, 180, 50, 7.347, 0, 90, 50, 1.837),
            (-180, 180, 3, 180, 0, 90, 50, 1.837),
            (-180, 180, 100000, 0.004, 0, 90, 50, 1.837),
            (-90, 90, 25, 7.5, 0, 90, 50, 1.837),
            (-180, 180, 50, 7.347, 0, 90, 2, 90),
            (-180, 180, 50, 7.347, 0, 90, 100000, 0),
            (-180, 180, 50, 7.347, -45, 45, 25, 3.75),
        ]
    )
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_SetNumPoints(
        self,
        azStart: float,
        azStop: float,
        azNumPoints: int,
        azExpectedRes: float,
        elStart: float,
        elStop: float,
        elNumPoints: int,
        elExpectedRes: float,
    ):
        EarlyBoundTests.antennaVolumeGraphics.set_number_of_points(
            azStart, azStop, azNumPoints, elStart, elStop, elNumPoints
        )

        Assert.assertEqual(azStart, EarlyBoundTests.antennaVolumeGraphics.azimuth_start)
        Assert.assertEqual(azStop, EarlyBoundTests.antennaVolumeGraphics.azimuth_stop)
        Assert.assertEqual(azNumPoints, EarlyBoundTests.antennaVolumeGraphics.azimuth_number_of_points)
        Assert.assertAlmostEqual(azExpectedRes, EarlyBoundTests.antennaVolumeGraphics.azimuth_resolution, delta=0.001)

        Assert.assertEqual(elStart, EarlyBoundTests.antennaVolumeGraphics.elevation_start)
        Assert.assertEqual(elStop, EarlyBoundTests.antennaVolumeGraphics.elevation_stop)
        Assert.assertEqual(elNumPoints, EarlyBoundTests.antennaVolumeGraphics.elevation_number_of_points)
        Assert.assertAlmostEqual(elExpectedRes, EarlyBoundTests.antennaVolumeGraphics.elevation_resolution, delta=0.001)

        # Set back to defaults so other tests are not affected
        EarlyBoundTests.antennaVolumeGraphics.set_number_of_points(-180, 180, 50, 0, 90, 50)

    # endregion

    # region IAgAntennaVolumeGraphics_SetNumPoints_ExpectedException
    @parameterized.expand(
        [
            (-181, 180, 50, 0, 90, 50),
            (173, 180, 50, 0, 90, 50),
            (-180, -173, 50, 0, 90, 50),
            (-180, 181, 50, 0, 90, 50),
            (-180, 180, 1, 0, 90, 50),
            (-180, 180, 50, -181, 90, 50),
            (-180, 180, 50, 89, 90, 50),
            (-180, 180, 50, 0, 1, 50),
            (-180, 180, 50, 0, 181, 50),
            (-180, 180, 50, 0, 90, 1),
        ]
    )
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_SetNumPoints_ExpectedException(
        self, azStart: float, azStop: float, azNumPoints: int, elStart: float, elStop: float, elNumPoints: int
    ):
        def code12():
            EarlyBoundTests.antennaVolumeGraphics.set_number_of_points(
                azStart, azStop, azNumPoints, elStart, elStop, elNumPoints
            )

        ex = ExceptionAssert.Throws(code12)
        StringAssert.Contains("is invalid", str(ex), "Exception message mismatch")

    # endregion

    # region IAgAntennaVolumeGraphics_SetNumPoints_ExpectedException2
    @parameterized.expand([(-180, 180, 1000001, 0, 90, 50), (-180, 180, 50, 0, 90, 1000001)])
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_SetNumPoints_ExpectedException2(
        self, azStart: float, azStop: float, azNumPoints: int, elStart: float, elStop: float, elNumPoints: int
    ):
        def code13():
            EarlyBoundTests.antennaVolumeGraphics.set_number_of_points(
                azStart, azStop, azNumPoints, elStart, elStop, elNumPoints
            )

        ex = ExceptionAssert.Throws(code13)
        StringAssert.Contains("16 million", str(ex), "Exception message mismatch")

    # endregion

    # region IAgAntennaVolumeGraphics_SetResolution
    @parameterized.expand(
        [
            (-180, 180, 50, 7.347, 0, 90, 50, 1.837),
            (-180, 180, 3, 180, 0, 90, 50, 1.837),
            (-180, 180, 90001, 0.004, 0, 90, 50, 1.837),
            (-90, 90, 25, 7.5, 0, 90, 50, 1.837),
            (-180, 180, 50, 7.347, 0, 90, 2, 90),
            (-180, 180, 50, 7.347, 0, 90, 90001, 0.001),
            (-180, 180, 50, 7.347, -45, 45, 25, 3.75),
        ]
    )
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_SetResolution(
        self,
        azStart: float,
        azStop: float,
        azExpectedNumPoints: float,
        azRes: float,
        elStart: float,
        elStop: float,
        elExpectedNumPoints: float,
        elRes: float,
    ):
        EarlyBoundTests.antennaVolumeGraphics.set_resolution(azStart, azStop, azRes, elStart, elStop, elRes)

        Assert.assertEqual(azStart, EarlyBoundTests.antennaVolumeGraphics.azimuth_start)
        Assert.assertEqual(azStop, EarlyBoundTests.antennaVolumeGraphics.azimuth_stop)
        Assert.assertAlmostEqual(azRes, EarlyBoundTests.antennaVolumeGraphics.azimuth_resolution, delta=0.001)
        Assert.assertAlmostEqual(
            azExpectedNumPoints, EarlyBoundTests.antennaVolumeGraphics.azimuth_number_of_points, delta=2.0
        )

        Assert.assertEqual(elStart, EarlyBoundTests.antennaVolumeGraphics.elevation_start)
        Assert.assertEqual(elStop, EarlyBoundTests.antennaVolumeGraphics.elevation_stop)
        Assert.assertAlmostEqual(elRes, EarlyBoundTests.antennaVolumeGraphics.elevation_resolution, delta=0.001)
        Assert.assertAlmostEqual(
            elExpectedNumPoints, EarlyBoundTests.antennaVolumeGraphics.elevation_number_of_points, delta=2.0
        )

        # Set back to defaults so other tests are not affected
        EarlyBoundTests.antennaVolumeGraphics.set_resolution(-180, 180, 50, 0, 90, 50)

    # endregion

    # region IAgAntennaVolumeGraphics_SetResolution_ExpectedException
    @parameterized.expand(
        [
            (-181, 180, 7.347, 0, 90, 1.837),
            (173, 180, 7.347, 0, 90, 1.837),
            (-180, -173, 7.347, 0, 90, 1.837),
            (-180, 181, 7.347, 0, 90, 1.837),
            (-180, 180, 0, 0, 90, 1.837),
            (-180, 180, 1000001, 0, 90, 1.837),
            (-180, 180, 50, -181, 90, 50),
            (-180, 180, 50, 89, 90, 50),
            (-180, 180, 50, 0, 1, 50),
            (-180, 180, 50, 0, 181, 50),
            (-180, 180, 7.347, 0, 90, 0),
            (-180, 180, 7.347, 0, 90, 1000001),
        ]
    )
    @category("Graphics Tests")
    def test_IAgAntennaVolumeGraphics_SetResolution_ExpectedException(
        self, azStart: float, azStop: float, azRes: float, elStart: float, elStop: float, elRes: float
    ):
        def code14():
            EarlyBoundTests.antennaVolumeGraphics.set_resolution(azStart, azStop, azRes, elStart, elStop, elRes)

        ex = ExceptionAssert.Throws(code14)
        StringAssert.Contains("is invalid", str(ex), "Exception message mismatch")

    # endregion

    # ----------------------------------------------------------------

    # region IAgAntenna_UseRefractionInAccess
    def test_IAgAntenna_UseRefractionInAccess(self):
        EarlyBoundTests.antenna.use_refraction_in_access = True
        Assert.assertTrue(EarlyBoundTests.antenna.use_refraction_in_access)
        EarlyBoundTests.antenna.use_refraction_in_access = False
        Assert.assertFalse(EarlyBoundTests.antenna.use_refraction_in_access)

    # endregion

    # region IAgAntenna_RefractionSupportedTypes
    def test_IAgAntenna_RefractionSupportedTypes(self):
        arRefrSuppTypes = EarlyBoundTests.antenna.refraction_supported_types
        Assert.assertEqual(3, len(arRefrSuppTypes))
        i: int = 0
        while i < len(arRefrSuppTypes):
            if (
                (
                    (
                        SensorRefractionType(int(arRefrSuppTypes[1][0]))
                        == SensorRefractionType.EARTH_FOUR_THIRDS_RADIUS_METHOD
                    )
                )
                or ((SensorRefractionType(int(arRefrSuppTypes[1][0])) == SensorRefractionType.ITU_R_P834_4))
            ) or ((SensorRefractionType(int(arRefrSuppTypes[1][0])) == SensorRefractionType.SCF_METHOD)):
                pass
            else:
                Assert.fail("Unknown or untested Refraction Type")

            i += 1

    # endregion

    # region RefractionModel Interface tests
    def Test_IAgRfModelEffectiveRadiusMethod(self, EffectiveRadiusMethod: "RefractionModelEffectiveRadiusMethod"):
        EffectiveRadiusMethod.effective_radius = 0.1
        Assert.assertEqual(0.1, EffectiveRadiusMethod.effective_radius)
        EffectiveRadiusMethod.effective_radius = 100
        Assert.assertEqual(100, EffectiveRadiusMethod.effective_radius)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            EffectiveRadiusMethod.effective_radius = 0.0
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            EffectiveRadiusMethod.effective_radius = 101.0

        EffectiveRadiusMethod.ceiling = 0.0
        Assert.assertEqual(0.0, EffectiveRadiusMethod.ceiling)
        EffectiveRadiusMethod.ceiling = 1000000000
        Assert.assertEqual(1000000000, EffectiveRadiusMethod.ceiling)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            EffectiveRadiusMethod.ceiling = -1.0

        EffectiveRadiusMethod.maximum_target_altitude = 0.0
        Assert.assertEqual(0.0, EffectiveRadiusMethod.maximum_target_altitude)
        EffectiveRadiusMethod.maximum_target_altitude = 1000000000
        Assert.assertEqual(1000000000, EffectiveRadiusMethod.maximum_target_altitude)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            EffectiveRadiusMethod.maximum_target_altitude = -1.0

        EffectiveRadiusMethod.use_extrapolation = True
        Assert.assertTrue(EffectiveRadiusMethod.use_extrapolation)
        EffectiveRadiusMethod.use_extrapolation = False
        Assert.assertFalse(EffectiveRadiusMethod.use_extrapolation)

        holdUnit: str = TestBase.Application.units_preferences.get_current_unit_abbrv("DistanceUnit")
        TestBase.Application.units_preferences.set_current_unit("DistanceUnit", "ft")

        EffectiveRadiusMethod.ceiling2 = 1
        Assert.assertEqual(1, EffectiveRadiusMethod.ceiling2)

        EffectiveRadiusMethod.max_target_altitude2 = 2
        Assert.assertEqual(2, EffectiveRadiusMethod.max_target_altitude2)

        TestBase.Application.units_preferences.set_current_unit("DistanceUnit", holdUnit)

    def Test_IAgRfModelITURP8344(self, ITURP8344: "RefractionModelITURP8344"):
        ITURP8344.ceiling = 0.0
        Assert.assertEqual(0.0, ITURP8344.ceiling)
        ITURP8344.ceiling = 1000000000
        Assert.assertEqual(1000000000, ITURP8344.ceiling)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            ITURP8344.ceiling = -1.0

        ITURP8344.atmosphere_altitude = 0.0
        Assert.assertEqual(0.0, ITURP8344.atmosphere_altitude)
        ITURP8344.atmosphere_altitude = 1000000000
        Assert.assertEqual(1000000000, ITURP8344.atmosphere_altitude)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            ITURP8344.atmosphere_altitude = -1.0

        ITURP8344.knee_bend_factor = 0.0
        Assert.assertEqual(0.0, ITURP8344.knee_bend_factor)
        ITURP8344.knee_bend_factor = 1.0
        Assert.assertEqual(1.0, ITURP8344.knee_bend_factor)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            ITURP8344.knee_bend_factor = -0.1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            ITURP8344.knee_bend_factor = 1.1

    def Test_IAgRfModelSCFMethod(self, SCFMethod: "RefractionModelSCFMethod"):
        SCFMethod.use_refraction_index = True
        Assert.assertTrue(SCFMethod.use_refraction_index)

        SCFMethod.refraction_index = 1.0
        Assert.assertEqual(1.0, SCFMethod.refraction_index)
        SCFMethod.refraction_index = 10000.0
        Assert.assertEqual(10000.0, SCFMethod.refraction_index)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            SCFMethod.refraction_index = 0.0
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            SCFMethod.refraction_index = 10001.0

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c0 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c1 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c2 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c3 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c4 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c5 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c6 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c7 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c8 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c9 = 1.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.coefficients.c10 = 1.0

        SCFMethod.use_refraction_index = False
        Assert.assertFalse(SCFMethod.use_refraction_index)

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            SCFMethod.refraction_index = 1.0

        SCFMethod.coefficients.c0 = 1.0
        Assert.assertEqual(1.0, SCFMethod.coefficients.c0)
        SCFMethod.coefficients.c1 = 1.0
        Assert.assertEqual(1.0, SCFMethod.coefficients.c1)
        SCFMethod.coefficients.c2 = 2.0
        Assert.assertEqual(2.0, SCFMethod.coefficients.c2)
        SCFMethod.coefficients.c3 = 3.0
        Assert.assertEqual(3.0, SCFMethod.coefficients.c3)
        SCFMethod.coefficients.c4 = 4.0
        Assert.assertEqual(4.0, SCFMethod.coefficients.c4)
        SCFMethod.coefficients.c5 = 5.0
        Assert.assertEqual(5.0, SCFMethod.coefficients.c5)
        SCFMethod.coefficients.c6 = 6.0
        Assert.assertEqual(6.0, SCFMethod.coefficients.c6)
        SCFMethod.coefficients.c7 = 7.0
        Assert.assertEqual(7.0, SCFMethod.coefficients.c7)
        SCFMethod.coefficients.c8 = 8.0
        Assert.assertEqual(8.0, SCFMethod.coefficients.c8)
        SCFMethod.coefficients.c9 = 9.0
        Assert.assertEqual(9.0, SCFMethod.coefficients.c9)
        SCFMethod.coefficients.c10 = 10.0
        Assert.assertEqual(10.0, SCFMethod.coefficients.c10)

        SCFMethod.ceiling = 0.0
        Assert.assertEqual(0.0, SCFMethod.ceiling)
        SCFMethod.ceiling = 1000000000
        Assert.assertEqual(1000000000, SCFMethod.ceiling)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            SCFMethod.ceiling = -1.0

        SCFMethod.atmosphere_altitude = 0.0
        Assert.assertEqual(0.0, SCFMethod.atmosphere_altitude)
        SCFMethod.atmosphere_altitude = 1000000000
        Assert.assertEqual(1000000000, SCFMethod.atmosphere_altitude)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            SCFMethod.atmosphere_altitude = -1.0

        SCFMethod.knee_bend_factor = 0.0
        Assert.assertEqual(0.0, SCFMethod.knee_bend_factor)
        SCFMethod.knee_bend_factor = 1.0
        Assert.assertEqual(1.0, SCFMethod.knee_bend_factor)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            SCFMethod.knee_bend_factor = -0.1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            SCFMethod.knee_bend_factor = 1.1

        SCFMethod.minimum_target_altitude = 0.0
        Assert.assertEqual(0.0, SCFMethod.minimum_target_altitude)
        SCFMethod.minimum_target_altitude = 1000000000
        Assert.assertEqual(1000000000, SCFMethod.minimum_target_altitude)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            SCFMethod.minimum_target_altitude = -1.0

        SCFMethod.use_extrapolation = True
        Assert.assertTrue(SCFMethod.use_extrapolation)
        SCFMethod.use_extrapolation = False
        Assert.assertFalse(SCFMethod.use_extrapolation)

        holdUnit: str = TestBase.Application.units_preferences.get_current_unit_abbrv("DistanceUnit")
        TestBase.Application.units_preferences.set_current_unit("DistanceUnit", "ft")

        SCFMethod.ceiling2 = 1
        Assert.assertEqual(1, SCFMethod.ceiling2)

        SCFMethod.atmosphere_altitude2 = 2
        Assert.assertEqual(2, SCFMethod.atmosphere_altitude2)

        SCFMethod.min_target_altitude2 = 3
        Assert.assertEqual(3, SCFMethod.min_target_altitude2)

        TestBase.Application.units_preferences.set_current_unit("DistanceUnit", holdUnit)

    # endregion

    # region IAgAntenna_Refraction
    @parameterized.expand(
        [
            (SensorRefractionType.EARTH_FOUR_THIRDS_RADIUS_METHOD,),
            (SensorRefractionType.ITU_R_P834_4,),
            (SensorRefractionType.SCF_METHOD,),
        ]
    )
    def test_IAgAntenna_Refraction(self, eSnRefractionType: "SensorRefractionType"):
        if EarlyBoundTests.antenna.is_refraction_type_supported(eSnRefractionType):
            EarlyBoundTests.antenna.refraction = eSnRefractionType
            Assert.assertEqual(eSnRefractionType, EarlyBoundTests.antenna.refraction)
            if eSnRefractionType == SensorRefractionType.EARTH_FOUR_THIRDS_RADIUS_METHOD:
                self.Test_IAgRfModelEffectiveRadiusMethod(
                    clr.CastAs(EarlyBoundTests.antenna.refraction_model, RefractionModelEffectiveRadiusMethod)
                )
            elif eSnRefractionType == SensorRefractionType.ITU_R_P834_4:
                self.Test_IAgRfModelITURP8344(
                    clr.CastAs(EarlyBoundTests.antenna.refraction_model, RefractionModelITURP8344)
                )
            elif eSnRefractionType == SensorRefractionType.SCF_METHOD:
                self.Test_IAgRfModelSCFMethod(
                    clr.CastAs(EarlyBoundTests.antenna.refraction_model, RefractionModelSCFMethod)
                )

        else:
            with pytest.raises(Exception, match=RegexSubstringMatch("deprecated")):
                EarlyBoundTests.antenna.refraction = eSnRefractionType

    # endregion

    # ----------------------------------------------------------------

    # region Laser_Environment_AtmosphericLoss_BBLL
    def test_Laser_Environment_AtmosphericLoss_BBLL(self):
        helper = LaserEnvAtmosLossBBLLHelper()
        helper.Run(EarlyBoundTests.antenna.laser_environment)

    # endregion

    # region Laser_Environment_AtmosphericLoss_Modtran
    def test_Laser_Environment_AtmosphericLoss_Modtran(self):
        helper = LaserEnvAtmosLossModtranHelper()
        helper.Run(EarlyBoundTests.antenna.laser_environment)

    # endregion

    # region Laser_Environment_TroposphericScintillationLoss
    def test_Laser_Environment_TroposphericScintillationLoss(self):
        helper = LaserEnvTropoScintLossHelper()
        helper.Run(EarlyBoundTests.antenna.laser_environment)

    # endregion

    # ----------------------------------------------------------------

    # region RF_Environment_EnvironmentalData
    def test_RF_Environment_EnvironmentalData(self):
        helper = RFPropagationChannelHelper(
            EarlyBoundTests.antenna.rf_environment.propagation_channel, TestBase.Application
        )
        helper.RunITU618Section2p5()

    # endregion

    # region RF_Environment_RainCloudFog_RainModel
    def test_RF_Environment_RainCloudFog_RainModel(self):
        helper = RFPropagationChannelHelper(
            EarlyBoundTests.antenna.rf_environment.propagation_channel, TestBase.Application
        )
        helper.RunRain()

    # endregion

    # region RF_Environment_RainCloudFog_CloudsAndFogModel
    def test_RF_Environment_RainCloudFog_CloudsAndFogModel(self):
        helper = RFPropagationChannelHelper(
            EarlyBoundTests.antenna.rf_environment.propagation_channel, TestBase.Application
        )
        helper.RunCloudsFog()

    # endregion

    # region RF_Environment_AtmosphericAbsorption
    def test_RF_Environment_AtmosphericAbsorption(self):
        helper = RFPropagationChannelHelper(
            EarlyBoundTests.antenna.rf_environment.propagation_channel, TestBase.Application
        )
        helper.RunAtmosphericAbsorption()

    # endregion

    # region RF_Environment_UrbanAndTerrestrial
    def test_RF_Environment_UrbanAndTerrestrial(self):
        helper = RFPropagationChannelHelper(
            EarlyBoundTests.antenna.rf_environment.propagation_channel, TestBase.Application
        )
        helper.RunUrbanTerrestrial(False)

    # endregion

    # region RF_Environment_TropoScintillation
    def test_RF_Environment_TropoScintillation(self):
        helper = RFPropagationChannelHelper(
            EarlyBoundTests.antenna.rf_environment.propagation_channel, TestBase.Application
        )
        helper.RunTroposphericScintillation()

    # endregion

    # region RF_Environment_CustomModels
    def test_RF_Environment_CustomModels(self):
        helper = RFPropagationChannelHelper(
            EarlyBoundTests.antenna.rf_environment.propagation_channel, TestBase.Application
        )
        helper.RunCustomModels()

    # endregion

    # ----------------------------------------------------------------

    # region DP_PreData_Unit
    def test_DP_PreData_Unit(self):
        holdAngle: str = TestBase.Application.units_preferences.get_current_unit_abbrv("Angle")

        try:
            TestBase.Application.units_preferences.set_current_unit("Angle", "DMS")

            satelliteObj: "ISTKObject" = clr.CastAs(
                TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "SatellitePreDataTest"),
                ISTKObject,
            )
            satellite: "Satellite" = clr.CastAs(satelliteObj, Satellite)
            satellite.set_propagator_type(PropagatorType.TWO_BODY)
            satelliteProp: "PropagatorTwoBody" = clr.CastAs(satellite.propagator, PropagatorTwoBody)
            ephemInterval: "TimeToolTimeIntervalSmartInterval" = clr.CastAs(
                satelliteProp.ephemeris_interval, TimeToolTimeIntervalSmartInterval
            )
            ephemInterval.set_explicit_interval("1 Jan 2022 10:00:00.000", "2 Jan 2022 10:00:00.000")
            satelliteProp.propagate()
            antenna: "Antenna" = clr.CastAs(
                satelliteObj.children.new(STKObjectType.ANTENNA, "AntennaPreDataTest"), Antenna
            )

            dp: "IDataProvider" = clr.CastAs(
                (clr.CastAs(antenna, ISTKObject)).data_providers["Antenna Gain"], IDataProvider
            )
            dpFixed: "DataProviderFixed" = clr.CastAs(dp, DataProviderFixed)
            dp.pre_data = "GainCutType Elevation MinAzimuth '-90:00:00.0000' MaxAzimuth '90:00:00.0000' AzimuthStep '01:00:00.0000' ElevationValue '01:00:00.0000' Time '1 Jan 2022 10:00:00.000'"
            result: "DataProviderResult" = dpFixed.execute()
            Assert.assertEqual("OK", str(result.message.messages[0]))

            dp = clr.CastAs((clr.CastAs(antenna, ISTKObject)).data_providers["Antenna Gain Matrix"], IDataProvider)
            dpFixed = clr.CastAs(dp, DataProviderFixed)
            dp.pre_data = "MinAzimuth '-90:00:00.0000' MaxAzimuth '90:00:00.0000' AzimuthStep '01:00:00.0000' ElevationStep '01:00:00.0000' MinElevation '-90:00:00.0000' MaxElevation '90:00:00.0000' Time '1 Jan 2022 10:00:00.000'"
            result = dpFixed.execute()
            Assert.assertEqual("OK", str(result.message.messages[0]))

            dp.pre_data = "BogusMinAzimuth '-90:00:00.0000' MaxAzimuth '90:00:00.0000' AzimuthStep '01:00:00.0000' ElevationStep '01:00:00.0000' MinElevation '-90:00:00.0000' MaxElevation '90:00:00.0000' Time '1 Jan 2022 10:00:00.000'"
            result = dpFixed.execute()
            Assert.assertEqual("No Data", str(result.message.messages[0]))

        finally:
            TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "SatellitePreDataTest")
            TestBase.Application.units_preferences.set_current_unit("Angle", holdAngle)

    # endregion


# endregion
