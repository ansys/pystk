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
from assert_extension import *
from assertion_harness import *
from logger import *
from math2 import *
from ansys.stk.core.utilities.colors import *
from ansys.stk.core.stkobjects import *
from ansys.stk.core.stkutil import *


class FOMHelper(object):
    def __init__(self, oRoot: "STKObjectRoot"):
        self.m_logger = Logger.Instance
        Assert.assertIsNotNone(oRoot)
        self.m_oRoot: "STKObjectRoot" = oRoot

    # region Definition
    def Definition(
        self,
        oDefinition: "IFigureOfMeritDefinition",
        eType: "FigureOfMeritDefinitionType",
        assets: "CoverageAssetListCollection",
    ):
        Assert.assertIsNotNone(oDefinition)

        # Satisfaction
        self.Satisfaction(oDefinition.satisfaction, eType)
        if eType == FigureOfMeritDefinitionType.ACCESS_CONSTRAINT:
            # Compute
            self.Compute(clr.CastAs(oDefinition, IFigureOfMeritDefinitionCompute))
            # AccessConstraint
            oConstraint: "FigureOfMeritDefinitionAccessConstraint" = clr.CastAs(
                oDefinition, FigureOfMeritDefinitionAccessConstraint
            )
            Assert.assertIsNotNone(oConstraint)
            # AcrossAssets
            self.m_logger.WriteLine6("\t\t\tThe current AcrossAssets is: {0}", oConstraint.across_assets)
            oConstraint.across_assets = FigureOfMeritAcrossAssets.AVERAGE
            self.m_logger.WriteLine6("\t\t\tThe new AcrossAssets is: {0}", oConstraint.across_assets)
            Assert.assertEqual(FigureOfMeritAcrossAssets.AVERAGE, oConstraint.across_assets)
            oConstraint.across_assets = FigureOfMeritAcrossAssets.MAXIMUM
            self.m_logger.WriteLine6("\t\t\tThe new AcrossAssets is: {0}", oConstraint.across_assets)
            Assert.assertEqual(FigureOfMeritAcrossAssets.MAXIMUM, oConstraint.across_assets)
            oConstraint.across_assets = FigureOfMeritAcrossAssets.MINIMUM
            self.m_logger.WriteLine6("\t\t\tThe new AcrossAssets is: {0}", oConstraint.across_assets)
            Assert.assertEqual(FigureOfMeritAcrossAssets.MINIMUM, oConstraint.across_assets)
            with pytest.raises(Exception):
                oConstraint.across_assets = FigureOfMeritAcrossAssets.UNKNOWN

            # TimeStep
            self.m_logger.WriteLine6("\t\t\tThe current TimeStep is: {0}", oConstraint.time_step)
            oConstraint.time_step = 123.456
            self.m_logger.WriteLine6("\t\t\tThe new TimeStep is: {0}", oConstraint.time_step)
            Assert.assertEqual(123.456, oConstraint.time_step)
            oConstraint.time_step = 315576000  # max. 10 years
            with pytest.raises(Exception):
                oConstraint.time_step = 315576001
            oConstraint.time_step = 0.1  # min. 0.1
            with pytest.raises(Exception):
                oConstraint.time_step = 0.0099

            holdUnit: str = self.m_oRoot.units_preferences.get_current_unit_abbrv("TimeUnit")
            self.m_oRoot.units_preferences.set_current_unit("TimeUnit", "min")
            oConstraint.time_step2 = 2
            Assert.assertEqual(2, oConstraint.time_step2)
            self.m_oRoot.units_preferences.set_current_unit("TimeUnit", holdUnit)
            # System.Windows.Forms.MessageBox.Show("A");

            # ConstraintName and Constraint
            oConstraint.constraint = "AngularRate"
            Assert.assertEqual("AngularRate", oConstraint.constraint)

            self.m_logger.WriteLine6("\t\t\tThe current ConstraintName is: {0}", oConstraint.constraint_name)
            oConstraint.constraint_name = FigureOfMeritConstraintName.ALTITUDE
            self.m_logger.WriteLine6("\t\t\tThe new ConstraintName is: {0}", oConstraint.constraint_name)
            Assert.assertEqual(FigureOfMeritConstraintName.ALTITUDE, oConstraint.constraint_name)
            with pytest.raises(Exception):
                oConstraint.constraint_name = FigureOfMeritConstraintName.UNKNOWN
        elif (
            (
                (
                    ((eType == FigureOfMeritDefinitionType.ACCESS_DURATION))
                    or ((eType == FigureOfMeritDefinitionType.COVERAGE_TIME))
                )
                or ((eType == FigureOfMeritDefinitionType.N_ASSET_COVERAGE))
            )
            or ((eType == FigureOfMeritDefinitionType.NUMBER_OF_ACCESSES))
        ) or ((eType == FigureOfMeritDefinitionType.NUMBER_OF_GAPS)):
            # Compute
            self.Compute(clr.CastAs(oDefinition, IFigureOfMeritDefinitionCompute))
        elif eType == FigureOfMeritDefinitionType.ACCESS_SEPARATION:
            oSeparation: "FigureOfMeritDefinitionAccessSeparation" = clr.CastAs(
                oDefinition, FigureOfMeritDefinitionAccessSeparation
            )
            Assert.assertIsNotNone(oSeparation)
            # MinMaxData
            self.DataMinMax(oSeparation.minimum_maximum_data)
        elif eType == FigureOfMeritDefinitionType.DILUTION_OF_PRECISION:
            # Compute
            self.Compute(clr.CastAs(oDefinition, IFigureOfMeritDefinitionCompute))
            # DilutionOfPrecision
            self.DilutionOfPrecision(clr.CastAs(oDefinition, IFigureOfMeritDefinitionDilutionOfPrecision))
        elif eType == FigureOfMeritDefinitionType.NAVIGATION_ACCURACY:
            # Compute
            self.Compute(clr.CastAs(oDefinition, IFigureOfMeritDefinitionCompute))
            # DilutionOfPrecision
            self.DilutionOfPrecision(clr.CastAs(oDefinition, IFigureOfMeritDefinitionDilutionOfPrecision))
            # NavigationAccuracy
            oNA: "FigureOfMeritDefinitionNavigationAccuracy" = clr.CastAs(
                oDefinition, FigureOfMeritDefinitionNavigationAccuracy
            )
            Assert.assertIsNotNone(oNA)
            # Uncertainties
            oUncertainties: "FigureOfMeritUncertainties" = oNA.uncertainties
            Assert.assertIsNotNone(oUncertainties)
            # ReceiverRange
            self.m_logger.WriteLine6("\t\t\tThe current ReceiverRange is: {0}", oUncertainties.receiver_range)
            oUncertainties.receiver_range = 123.456
            self.m_logger.WriteLine6("\t\t\tThe new ReceiverRange is: {0}", oUncertainties.receiver_range)
            Assert.assertEqual(123.456, oUncertainties.receiver_range)
            with pytest.raises(Exception):
                oUncertainties.receiver_range = -1.2
            # AssetList (empty)
            assets.remove_all()
            Assert.assertEqual(0, assets.count)
            oList: "FigureOfMeritAssetListCollection" = oUncertainties.asset_list
            Assert.assertIsNotNone(oList)
            self.m_logger.WriteLine3("\t\t\tThe current AssetList collection contains: {0} elements", oList.count)
            Assert.assertEqual(0, oList.count)
            #
            arAssets = assets.available_assets
            Assert.assertTrue((Array.Length(arAssets) > 0))
            assets.add(str(arAssets[0]))
            Assert.assertEqual(1, assets.count)
            # AssetList
            oList = oUncertainties.asset_list
            Assert.assertIsNotNone(oList)
            self.m_logger.WriteLine3("\t\t\tThe new AssetList collection contains: {0} elements", oList.count)
            Assert.assertEqual(1, oList.count)
            # _NewEnum
            oElem: "FigureOfMeritAssetListElement"
            # _NewEnum
            for oElem in oList:
                self.m_logger.WriteLine7(
                    "\t\t\t\tElement: Asset = {0}, MethodType = {1}", oElem.asset, oElem.method_type
                )

            # Item
            assetListElement: "FigureOfMeritAssetListElement" = oList[0]
            Assert.assertIsNotNone(assetListElement)
            # MethodType
            self.m_logger.WriteLine6("\t\t\tThe current MethodType is: {0}", assetListElement.method_type)
            # SetMethodType (CONSTANT)
            assetListElement.method_type = FigureOfMeritNavigationAccuracyMethod.CONSTANT
            self.m_logger.WriteLine6("\t\t\tThe new MethodType is: {0}", assetListElement.method_type)
            Assert.assertEqual(FigureOfMeritNavigationAccuracyMethod.CONSTANT, assetListElement.method_type)
            # Method
            oMC: "FigureOfMeritNavigationAccuracyMethodConstant" = clr.CastAs(
                assetListElement.method, FigureOfMeritNavigationAccuracyMethodConstant
            )
            Assert.assertIsNotNone(oMC)
            # Value
            self.m_logger.WriteLine6("\t\t\t\tThe current Value is: {0}", oMC.value)
            oMC.value = 12.34
            self.m_logger.WriteLine6("\t\t\t\tThe new Value is: {0}", oMC.value)
            Assert.assertEqual(12.34, oMC.value)
            with pytest.raises(Exception):
                oMC.value = -1.2
            # SetMethodType (CONSTANT)
            assetListElement.method_type = FigureOfMeritNavigationAccuracyMethod.ELEVATION_ANGLE
            self.m_logger.WriteLine6("\t\t\tThe new MethodType is: {0}", assetListElement.method_type)
            Assert.assertEqual(FigureOfMeritNavigationAccuracyMethod.ELEVATION_ANGLE, assetListElement.method_type)
            # Method
            oMEA: "FigureOfMeritNavigationAccuracyMethodElevationAngle" = clr.CastAs(
                assetListElement.method, FigureOfMeritNavigationAccuracyMethodElevationAngle
            )
            Assert.assertIsNotNone(oMEA)
            # Filename
            self.m_logger.WriteLine5("\t\t\t\tThe current Filename is: {0}", oMEA.filename)
            oMEA.filename = "fom.re"
            self.m_logger.WriteLine5("\t\t\t\tThe new Filename is: {0}", oMEA.filename)
            Assert.assertEqual("fom.re", oMEA.filename)
            Assert.assertEqual(TestBase.GetScenarioFile(oMEA.filename), oMEA.file_path)
            with pytest.raises(Exception):
                oMEA.filename = ""
            with pytest.raises(Exception):
                oMEA.filename = "InvalidFile.Name"
        elif eType == FigureOfMeritDefinitionType.RESPONSE_TIME:
            # Compute
            self.Compute(clr.CastAs(oDefinition, IFigureOfMeritDefinitionCompute))
            # ResponseTime
            oTime: "IFigureOfMeritDefinitionResponseTime" = clr.CastAs(
                oDefinition, IFigureOfMeritDefinitionResponseTime
            )
            Assert.assertIsNotNone(oTime)
            # MinAssets
            self.m_logger.WriteLine3("\t\t\tThe current MinAssets is: {0}", oTime.minimum_assets)
            oTime.minimum_assets = 123
            self.m_logger.WriteLine3("\t\t\tThe new MinAssets is: {0}", oTime.minimum_assets)
            Assert.assertEqual(123, oTime.minimum_assets)
        elif eType == FigureOfMeritDefinitionType.REVISIT_TIME:
            # Compute
            self.Compute(clr.CastAs(oDefinition, IFigureOfMeritDefinitionCompute))
            # RevisitTime
            oTime: "FigureOfMeritDefinitionRevisitTime" = clr.CastAs(oDefinition, FigureOfMeritDefinitionRevisitTime)
            Assert.assertIsNotNone(oTime)
            # MinAssets
            self.m_logger.WriteLine3("\t\t\tThe current MinAssets is: {0}", oTime.minimum_assets)
            oTime.minimum_assets = 123
            self.m_logger.WriteLine3("\t\t\tThe new MinAssets is: {0}", oTime.minimum_assets)
            Assert.assertEqual(123, oTime.minimum_assets)
            # EndGapOption
            self.m_logger.WriteLine6("\t\t\tThe current EndGapOption is: {0}", oTime.end_gap_option)
            oTime.end_gap_option = FigureOfMeritEndGapOption.IGNORE
            self.m_logger.WriteLine6("\t\t\tThe new EndGapOption is: {0}", oTime.end_gap_option)
            Assert.assertEqual(FigureOfMeritEndGapOption.IGNORE, oTime.end_gap_option)
            oTime.end_gap_option = FigureOfMeritEndGapOption.INCLUDE
            self.m_logger.WriteLine6("\t\t\tThe new EndGapOption is: {0}", oTime.end_gap_option)
            Assert.assertEqual(FigureOfMeritEndGapOption.INCLUDE, oTime.end_gap_option)
        elif ((eType == FigureOfMeritDefinitionType.SIMPLE_COVERAGE)) or (
            (eType == FigureOfMeritDefinitionType.TIME_AVERAGE_GAP)
        ):
            pass
        elif eType == FigureOfMeritDefinitionType.SYSTEM_RESPONSE_TIME:
            # Compute
            self.Compute(clr.CastAs(oDefinition, IFigureOfMeritDefinitionCompute))

            # SystemResponseTime
            srt: "FigureOfMeritDefinitionSystemResponseTime" = clr.CastAs(
                oDefinition, FigureOfMeritDefinitionSystemResponseTime
            )
            Assert.assertIsNotNone(srt)

            srt.allow_forward_crosslink = True
            Assert.assertTrue(srt.allow_forward_crosslink)
            srt.allow_forward_crosslink = False
            Assert.assertFalse(srt.allow_forward_crosslink)

            srt.collection_time = 10
            Assert.assertEqual(10, srt.collection_time)
            with pytest.raises(Exception):
                srt.collection_time = -10

            srt.commanding_time = 20
            Assert.assertEqual(20, srt.commanding_time)
            with pytest.raises(Exception):
                srt.commanding_time = -10

            srt.command_preparation_time = 30
            Assert.assertEqual(30, srt.command_preparation_time)
            with pytest.raises(Exception):
                srt.command_preparation_time = -10

            srt.command_station_path = (
                r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name
            ) + "/Satellite/Satellite1"
            Assert.assertEqual(
                (
                    (r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name)
                    + "/Satellite/Satellite1"
                ),
                srt.command_station_path,
            )

            srt.command_station_path = r"NONE"
            Assert.assertEqual(r"", srt.command_station_path)

            with pytest.raises(Exception):
                srt.command_station_path = r"bogus"

            srt.downlink_time = 40
            Assert.assertEqual(40, srt.downlink_time)
            with pytest.raises(Exception):
                srt.downlink_time = -10

            srt.post_collection_time = 50
            Assert.assertEqual(50, srt.post_collection_time)
            with pytest.raises(Exception):
                srt.post_collection_time = -10

            srt.pre_collection_time = 60
            Assert.assertEqual(60, srt.pre_collection_time)
            with pytest.raises(Exception):
                srt.pre_collection_time = -10

            srt.receive_station_path = (
                r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name
            ) + "/Satellite/Satellite1"
            Assert.assertEqual(
                (
                    (r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name)
                    + "/Satellite/Satellite1"
                ),
                srt.receive_station_path,
            )

            srt.receive_station_path = r"NONE"
            Assert.assertEqual(r"", srt.receive_station_path)

            with pytest.raises(Exception):
                srt.receive_station_path = r"bogus"

            srt.time_step = 60
            Assert.assertEqual(60, srt.time_step)
            with pytest.raises(Exception):
                srt.time_step = -10

            hold: str = self.m_oRoot.units_preferences.get_current_unit_abbrv("TimeUnit")
            self.m_oRoot.units_preferences.set_current_unit("TimeUnit", "min")

            srt.command_prep_time2 = 1
            Assert.assertEqual(1, srt.command_prep_time2)

            srt.commanding_time2 = 2
            Assert.assertEqual(2, srt.commanding_time2)

            srt.pre_collection_time2 = 3
            Assert.assertEqual(3, srt.pre_collection_time2)

            srt.collection_time2 = 4
            Assert.assertEqual(4, srt.collection_time2)

            srt.post_collection_time2 = 5
            Assert.assertEqual(5, srt.post_collection_time2)

            srt.downlink_time2 = 6
            Assert.assertEqual(6, srt.downlink_time2)

            srt.time_step2 = 7
            Assert.assertEqual(7, srt.time_step2)

            # System.Windows.Forms.MessageBox.Show("A");
            self.m_oRoot.units_preferences.set_current_unit("TimeUnit", hold)
        elif eType == FigureOfMeritDefinitionType.AGE_OF_DATA:
            # Compute
            self.Compute(clr.CastAs(oDefinition, FigureOfMeritDefinitionAgeOfData))

            # AgeOfData
            aod: "FigureOfMeritDefinitionAgeOfData" = clr.CastAs(oDefinition, FigureOfMeritDefinitionAgeOfData)
            Assert.assertIsNotNone(aod)

            aod.minimum_assets = 1
            Assert.assertEqual(1, aod.minimum_assets)
            aod.minimum_assets = 9999
            Assert.assertEqual(9999, aod.minimum_assets)
            with pytest.raises(Exception):
                aod.minimum_assets = 0
            with pytest.raises(Exception):
                aod.minimum_assets = 10000
        elif eType == FigureOfMeritDefinitionType.SCALAR_CALCULATION:
            # Compute
            self.Compute(clr.CastAs(oDefinition, FigureOfMeritDefinitionScalarCalculation))

            # Scalar Calculation
            sd: "FigureOfMeritDefinitionScalarCalculation" = clr.CastAs(
                oDefinition, FigureOfMeritDefinitionScalarCalculation
            )
            Assert.assertIsNotNone(sd)

            sd.calculation_scalar = "CentralBody/Earth ElapsedTimeFromStart"
            Assert.assertEqual("CentralBody/Earth ElapsedTimeFromStart", sd.calculation_scalar)
            with pytest.raises(Exception):
                sd.calculation_scalar = "Bogus"

            sd.should_update_accesses = True
            Assert.assertTrue(sd.should_update_accesses)
            sd.should_update_accesses = False
            Assert.assertFalse(sd.should_update_accesses)

            sd.time_step = 60
            Assert.assertEqual(60, sd.time_step)

            holdUnit: str = self.m_oRoot.units_preferences.get_current_unit_abbrv("TimeUnit")
            self.m_oRoot.units_preferences.set_current_unit("TimeUnit", "min")
            sd.time_step2 = 2
            Assert.assertEqual(2, sd.time_step2)
            self.m_oRoot.units_preferences.set_current_unit("TimeUnit", holdUnit)
        elif eType == FigureOfMeritDefinitionType.SYSTEM_AGE_OF_DATA:
            # Compute
            self.Compute(clr.CastAs(oDefinition, IFigureOfMeritDefinitionCompute))

            # SystemAgeOfData
            saod: "FigureOfMeritDefinitionSystemAgeOfData" = clr.CastAs(
                oDefinition, FigureOfMeritDefinitionSystemAgeOfData
            )
            Assert.assertIsNotNone(saod)

            saod.command_station_path = (
                r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name
            ) + "/Satellite/Satellite1"
            Assert.assertEqual(
                (
                    (r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name)
                    + "/Satellite/Satellite1"
                ),
                saod.command_station_path,
            )
            saod.command_station_path = r"NONE"
            Assert.assertEqual(r"", saod.command_station_path)
            with pytest.raises(Exception, match=RegexSubstringMatch("must be in")):
                saod.command_station_path = (
                    r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name
                ) + "/Satellite/Bogus"

            saod.receive_station_path = (
                r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name
            ) + "/Satellite/Satellite1"
            Assert.assertEqual(
                (
                    (r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name)
                    + "/Satellite/Satellite1"
                ),
                saod.receive_station_path,
            )
            saod.receive_station_path = r"NONE"
            Assert.assertEqual(r"", saod.receive_station_path)
            with pytest.raises(Exception, match=RegexSubstringMatch("must be in")):
                saod.receive_station_path = (
                    r"/Application/STK/Scenario/" + self.m_oRoot.current_scenario.instance_name
                ) + "/Satellite/Bogus"

            saod.command_preparation_time = 0
            Assert.assertEqual(0, saod.command_preparation_time)
            saod.command_preparation_time = 10
            Assert.assertEqual(10, saod.command_preparation_time)
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                saod.command_preparation_time = -10

            saod.commanding_time = 0
            Assert.assertEqual(0, saod.commanding_time)
            saod.commanding_time = 20
            Assert.assertEqual(20, saod.commanding_time)
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                saod.commanding_time = -10

            saod.pre_collection_time = 0
            Assert.assertEqual(0, saod.pre_collection_time)
            saod.pre_collection_time = 30
            Assert.assertEqual(30, saod.pre_collection_time)
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                saod.pre_collection_time = -10

            saod.collection_time = 0
            Assert.assertEqual(0, saod.collection_time)
            saod.collection_time = 40
            Assert.assertEqual(40, saod.collection_time)
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                saod.collection_time = -10

            saod.post_collection_time = 0
            Assert.assertEqual(0, saod.post_collection_time)
            saod.post_collection_time = 50
            Assert.assertEqual(50, saod.post_collection_time)
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                saod.post_collection_time = -10

            saod.downlink_time = 0
            Assert.assertEqual(0, saod.downlink_time)
            saod.downlink_time = 60
            Assert.assertEqual(60, saod.downlink_time)
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                saod.downlink_time = -10

            saod.allow_forward_crosslink = False
            Assert.assertFalse(saod.allow_forward_crosslink)
            saod.allow_forward_crosslink = True
            Assert.assertTrue(saod.allow_forward_crosslink)

            saod.time_step = 1
            Assert.assertEqual(1, saod.time_step)
            saod.time_step = 3600
            Assert.assertEqual(3600, saod.time_step)
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                saod.time_step = 0
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                saod.time_step = 3601

            hold: str = self.m_oRoot.units_preferences.get_current_unit_abbrv("TimeUnit")
            self.m_oRoot.units_preferences.set_current_unit("TimeUnit", "min")

            saod.command_prep_time2 = 1
            Assert.assertEqual(1, saod.command_prep_time2)

            saod.commanding_time2 = 2
            Assert.assertEqual(2, saod.commanding_time2)

            saod.pre_collection_time2 = 3
            Assert.assertEqual(3, saod.pre_collection_time2)

            saod.collection_time2 = 4
            Assert.assertEqual(4, saod.collection_time2)

            saod.post_collection_time2 = 5
            Assert.assertEqual(5, saod.post_collection_time2)

            saod.downlink_time2 = 6
            Assert.assertEqual(6, saod.downlink_time2)

            saod.time_step2 = 7
            Assert.assertEqual(7, saod.time_step2)

            # System.Windows.Forms.MessageBox.Show("A");
            self.m_oRoot.units_preferences.set_current_unit("TimeUnit", hold)
        else:
            Assert.fail("Invalid definition type - {0}", eType)

    # endregion

    # region Compute
    def Compute(self, oCompute: "IFigureOfMeritDefinitionCompute"):
        Assert.assertIsNotNone(oCompute)
        # ComputeType
        self.m_logger.WriteLine6("\t\t\tThe current ComputeType is: {0}", oCompute.compute_type)
        # ComputeSupportedTypes
        arTypes = oCompute.compute_supported_types
        self.m_logger.WriteLine3("\t\t\tThe Compute supports: {0} types", Array.Length(arTypes))
        iIndex: int = 0
        while iIndex < Array.Length(arTypes):
            eComputeType: "FigureOfMeritCompute" = FigureOfMeritCompute(int(arTypes[iIndex]))
            if not oCompute.is_compute_type_supported(eComputeType):
                Assert.fail("The {0} Compute Type should be supported!", eComputeType)

            # SetComputeType
            oCompute.set_compute_type(eComputeType)
            self.m_logger.WriteLine6("\t\t\t\tThe new ComputeType is: {0}", oCompute.compute_type)
            Assert.assertEqual(eComputeType, oCompute.compute_type)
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
                                                                        ((eComputeType == FigureOfMeritCompute.AVERAGE))
                                                                        or (
                                                                            (
                                                                                eComputeType
                                                                                == FigureOfMeritCompute.MAXIMUM
                                                                            )
                                                                        )
                                                                    )
                                                                    or ((eComputeType == FigureOfMeritCompute.MINIMUM))
                                                                )
                                                                or (
                                                                    (eComputeType == FigureOfMeritCompute.STD_DEVIATION)
                                                                )
                                                            )
                                                            or ((eComputeType == FigureOfMeritCompute.MAXIMUM_PER_DAY))
                                                        )
                                                        or (
                                                            (
                                                                eComputeType
                                                                == FigureOfMeritCompute.MAXIMUM_PERCENT_PER_DAY
                                                            )
                                                        )
                                                    )
                                                    or ((eComputeType == FigureOfMeritCompute.MINIMUM_PER_DAY))
                                                )
                                                or ((eComputeType == FigureOfMeritCompute.MINIMUM_PERCENT_PER_DAY))
                                            )
                                            or ((eComputeType == FigureOfMeritCompute.PER_DAY))
                                        )
                                        or ((eComputeType == FigureOfMeritCompute.PER_DAY_STANDARD_DEVIATION))
                                    )
                                    or ((eComputeType == FigureOfMeritCompute.PERCENT))
                                )
                                or ((eComputeType == FigureOfMeritCompute.PERCENT_PER_DAY))
                            )
                            or ((eComputeType == FigureOfMeritCompute.PERCENT_PER_DAY_STANDARD_DEVIATION))
                        )
                        or ((eComputeType == FigureOfMeritCompute.TOTAL))
                    )
                    or ((eComputeType == FigureOfMeritCompute.AVERAGE_PER_DAY))
                )
                or ((eComputeType == FigureOfMeritCompute.SUM))
            ) or ((eComputeType == FigureOfMeritCompute.UNIQUE)):
                with pytest.raises(Exception):
                    definitionData: "IFigureOfMeritDefinitionData" = oCompute.compute
            elif ((eComputeType == FigureOfMeritCompute.PERCENT_TIME_ABOVE)) or (
                (eComputeType == FigureOfMeritCompute.TOTAL_TIME_ABOVE)
            ):
                # FigureOfMeritDefinitionDataMinimumNumberOfAssets
                dataMinAssets: "FigureOfMeritDefinitionDataMinimumNumberOfAssets" = clr.CastAs(
                    oCompute.compute, FigureOfMeritDefinitionDataMinimumNumberOfAssets
                )
                Assert.assertIsNotNone(dataMinAssets)
                # MinAssets
                self.m_logger.WriteLine3("\t\t\t\t\tThe current MinAssets is: {0}", dataMinAssets.minimum_assets)
                dataMinAssets.minimum_assets = 123
                self.m_logger.WriteLine3("\t\t\t\t\tThe new MinAssets is: {0}", dataMinAssets.minimum_assets)
                Assert.assertEqual(123, dataMinAssets.minimum_assets)
                with pytest.raises(Exception):
                    dataMinAssets.minimum_assets = 1234
            elif ((eComputeType == FigureOfMeritCompute.IN_SPAN)) or (
                (eComputeType == FigureOfMeritCompute.IN_SPAN_PER_DAY)
            ):
                self.DataMinMax(clr.CastAs(oCompute.compute, FigureOfMeritDefinitionDataMinimumMaximum))
            elif (
                (
                    ((eComputeType == FigureOfMeritCompute.PERCENT_ABOVE))
                    or ((eComputeType == FigureOfMeritCompute.PERCENT_BELOW))
                )
                or ((eComputeType == FigureOfMeritCompute.PERCENT_BELOW_GAPS_ONLY))
            ) or ((eComputeType == FigureOfMeritCompute.NUMBER_PERCENT_BELOW)):
                dataPercentLevel: "FigureOfMeritDefinitionDataPercentLevel" = clr.CastAs(
                    oCompute.compute, FigureOfMeritDefinitionDataPercentLevel
                )
                Assert.assertIsNotNone(dataPercentLevel)
                # PercentLevel
                self.m_logger.WriteLine6("\t\t\t\t\tThe current PercentLevel is: {0}", dataPercentLevel.percent_level)
                dataPercentLevel.percent_level = 23.45
                self.m_logger.WriteLine6("\t\t\t\t\tThe new PercentLevel is: {0}", dataPercentLevel.percent_level)
                Assert.assertEqual(23.45, dataPercentLevel.percent_level)
                with pytest.raises(Exception):
                    dataPercentLevel.percent_level = 123.456
            else:
                Assert.fail("Invalid definition type - {0}", eComputeType)

            iIndex += 1

    # endregion

    # region Satisfaction
    def Satisfaction(self, oSatisfaction: "FigureOfMeritSatisfaction", eType: "FigureOfMeritDefinitionType"):
        Assert.assertIsNotNone(oSatisfaction)

        bReadOnly: bool = False
        if (eType == FigureOfMeritDefinitionType.ACCESS_SEPARATION) or (
            eType == FigureOfMeritDefinitionType.SIMPLE_COVERAGE
        ):
            bReadOnly = True

        if bReadOnly:
            # EnableSatisfaction
            with pytest.raises(Exception):
                oSatisfaction.enable_satisfaction = True
            # SatisfactionType
            with pytest.raises(Exception):
                oSatisfaction.satisfaction_type = FigureOfMeritSatisfactionType.AT_LEAST
            # SatisfactionThreshold
            with pytest.raises(Exception):
                oSatisfaction.satisfaction_threshold = 123.456
            # InvalidDataIndicator
            with pytest.raises(Exception):
                oSatisfaction.invalid_data_indicator = 1.2
            # UseValueRangeCheck
            with pytest.raises(Exception):
                oSatisfaction.use_value_range_check = True
            # MinValueRange
            with pytest.raises(Exception):
                oSatisfaction.minimum_value_range = 1.2
            # MaxValueRange
            with pytest.raises(Exception):
                oSatisfaction.maximum_value_range = 1.2
            # ExcludeValueRange
            with pytest.raises(Exception):
                oSatisfaction.exclude_value_range = True

        else:
            # EnableSatisfaction (false)
            self.m_logger.WriteLine4("\t\t\tThe current EnableSatisfaction is: {0}", oSatisfaction.enable_satisfaction)
            oSatisfaction.enable_satisfaction = False
            self.m_logger.WriteLine4("\t\t\tThe new EnableSatisfaction is: {0}", oSatisfaction.enable_satisfaction)
            Assert.assertFalse(oSatisfaction.enable_satisfaction)
            # SatisfactionType
            with pytest.raises(Exception):
                oSatisfaction.satisfaction_type = FigureOfMeritSatisfactionType.AT_LEAST
            # SatisfactionThreshold
            with pytest.raises(Exception):
                oSatisfaction.satisfaction_threshold = 123.456
            # EnableSatisfaction (true)
            oSatisfaction.enable_satisfaction = True
            self.m_logger.WriteLine4("\t\t\tThe new EnableSatisfaction is: {0}", oSatisfaction.enable_satisfaction)
            Assert.assertTrue(oSatisfaction.enable_satisfaction)
            # SatisfactionType
            self.m_logger.WriteLine6("\t\t\t\tThe current SatisfactionType is: {0}", oSatisfaction.satisfaction_type)
            oSatisfaction.satisfaction_type = FigureOfMeritSatisfactionType.AT_LEAST
            self.m_logger.WriteLine6("\t\t\t\tThe new SatisfactionType is: {0}", oSatisfaction.satisfaction_type)
            Assert.assertEqual(FigureOfMeritSatisfactionType.AT_LEAST, oSatisfaction.satisfaction_type)
            # SatisfactionThreshold
            self.m_logger.WriteLine6(
                "\t\t\t\tThe current SatisfactionThreshold is: {0}", oSatisfaction.satisfaction_threshold
            )
            if (
                (eType == FigureOfMeritDefinitionType.N_ASSET_COVERAGE)
                or (eType == FigureOfMeritDefinitionType.NUMBER_OF_ACCESSES)
            ) or (eType == FigureOfMeritDefinitionType.NUMBER_OF_GAPS):
                oSatisfaction.satisfaction_threshold = 12
                self.m_logger.WriteLine6(
                    "\t\t\t\tThe new SatisfactionThreshold is: {0}", oSatisfaction.satisfaction_threshold
                )
                Assert.assertEqual(12, oSatisfaction.satisfaction_threshold)

            else:
                oSatisfaction.satisfaction_threshold = 12.34
                self.m_logger.WriteLine6(
                    "\t\t\t\tThe new SatisfactionThreshold is: {0}", oSatisfaction.satisfaction_threshold
                )
                Assert.assertEqual(12.34, oSatisfaction.satisfaction_threshold)

            if eType == FigureOfMeritDefinitionType.COVERAGE_TIME:
                with pytest.raises(Exception):
                    oSatisfaction.satisfaction_threshold = 123.456

            # InvalidDataIndicator
            self.m_logger.WriteLine6(
                "\t\t\t\tThe current InvalidDataIndicator is: {0}", oSatisfaction.invalid_data_indicator
            )
            if (
                (
                    (
                        (
                            (eType == FigureOfMeritDefinitionType.ACCESS_CONSTRAINT)
                            or (eType == FigureOfMeritDefinitionType.DILUTION_OF_PRECISION)
                        )
                        or (eType == FigureOfMeritDefinitionType.NAVIGATION_ACCURACY)
                    )
                    or (eType == FigureOfMeritDefinitionType.SCALAR_CALCULATION)
                )
                or (eType == FigureOfMeritDefinitionType.SYSTEM_RESPONSE_TIME)
            ) or (eType == FigureOfMeritDefinitionType.SYSTEM_AGE_OF_DATA):
                oSatisfaction.invalid_data_indicator = 12.34
                self.m_logger.WriteLine6(
                    "\t\t\t\tThe new InvalidDataIndicator is: {0}", oSatisfaction.invalid_data_indicator
                )
                Assert.assertEqual(12.34, oSatisfaction.invalid_data_indicator)
                # UseValueRangeCheck (false)
                self.m_logger.WriteLine4(
                    "\t\t\t\tThe current UseValueRangeCheck is: {0}", oSatisfaction.use_value_range_check
                )
                oSatisfaction.use_value_range_check = False
                self.m_logger.WriteLine4(
                    "\t\t\t\tThe new UseValueRangeCheck is: {0}", oSatisfaction.use_value_range_check
                )
                Assert.assertFalse(oSatisfaction.use_value_range_check)
                # MinValueRange
                with pytest.raises(Exception):
                    oSatisfaction.minimum_value_range = 1.2
                # MaxValueRange
                with pytest.raises(Exception):
                    oSatisfaction.maximum_value_range = 1.2
                # ExcludeValueRange
                with pytest.raises(Exception):
                    oSatisfaction.exclude_value_range = True
                # UseValueRangeCheck (true)
                oSatisfaction.use_value_range_check = True
                self.m_logger.WriteLine4(
                    "\t\t\t\tThe new UseValueRangeCheck is: {0}", oSatisfaction.use_value_range_check
                )
                Assert.assertTrue(oSatisfaction.use_value_range_check)
                # MinValueRange
                self.m_logger.WriteLine6("\t\t\t\tThe current MinValueRange is: {0}", oSatisfaction.minimum_value_range)
                oSatisfaction.minimum_value_range = 1
                self.m_logger.WriteLine6("\t\t\t\tThe new MinValueRange is: {0}", oSatisfaction.minimum_value_range)
                Assert.assertEqual(1, oSatisfaction.minimum_value_range)
                # MaxValueRange
                self.m_logger.WriteLine6("\t\t\t\tThe current MaxValueRange is: {0}", oSatisfaction.maximum_value_range)
                oSatisfaction.maximum_value_range = 3
                self.m_logger.WriteLine6("\t\t\t\tThe new MaxValueRange is: {0}", oSatisfaction.maximum_value_range)
                Assert.assertEqual(3, oSatisfaction.maximum_value_range)
                # ExcludeValueRange
                self.m_logger.WriteLine4(
                    "\t\t\t\tThe current ExcludeValueRange is: {0}", oSatisfaction.exclude_value_range
                )
                oSatisfaction.exclude_value_range = True
                self.m_logger.WriteLine4("\t\t\t\tThe new ExcludeValueRange is: {0}", oSatisfaction.exclude_value_range)
                Assert.assertTrue(oSatisfaction.exclude_value_range)
                oSatisfaction.exclude_value_range = False
                self.m_logger.WriteLine4("\t\t\t\tThe new ExcludeValueRange is: {0}", oSatisfaction.exclude_value_range)
                Assert.assertFalse(oSatisfaction.exclude_value_range)

            else:
                with pytest.raises(Exception):
                    oSatisfaction.invalid_data_indicator = 1.2
                # UseValueRangeCheck
                with pytest.raises(Exception):
                    oSatisfaction.use_value_range_check = True
                # MinValueRange
                with pytest.raises(Exception):
                    oSatisfaction.minimum_value_range = 1.2
                # MaxValueRange
                with pytest.raises(Exception):
                    oSatisfaction.maximum_value_range = 1.2
                # ExcludeValueRange
                with pytest.raises(Exception):
                    oSatisfaction.exclude_value_range = True

    # endregion

    # region DataMinMax
    def DataMinMax(self, dataMinMax: "FigureOfMeritDefinitionDataMinimumMaximum"):
        Assert.assertIsNotNone(dataMinMax)
        # MinValue
        min: float = dataMinMax.minimum_value
        max: float = dataMinMax.maximum_value
        self.m_logger.WriteLine6("\t\t\tThe current MinValue is: {0}", min)
        if (min == 0) and (max == 0):
            dataMinMax.maximum_value = 200
            Assert.assertEqual(200, dataMinMax.maximum_value)

        dataMinMax.minimum_value = 123.456
        self.m_logger.WriteLine6("\t\t\tThe new MinValue is: {0}", dataMinMax.minimum_value)
        Assert.assertEqual(123.456, dataMinMax.minimum_value)
        # MaxValue
        self.m_logger.WriteLine6("\t\t\tThe current MaxValue is: {0}", dataMinMax.maximum_value)
        dataMinMax.maximum_value = 456.123
        self.m_logger.WriteLine6("\t\t\tThe new MaxValue is: {0}", dataMinMax.maximum_value)
        Assert.assertEqual(456.123, dataMinMax.maximum_value)
        with pytest.raises(Exception):
            dataMinMax.minimum_value = 1234.56
        with pytest.raises(Exception):
            dataMinMax.maximum_value = 45.6123

    # endregion

    # region DilutionOfPrecision
    def DilutionOfPrecision(self, oDOP: "IFigureOfMeritDefinitionDilutionOfPrecision"):
        Assert.assertIsNotNone(oDOP)
        # Method
        self.m_logger.WriteLine6("\t\t\tThe current Method is: {0}", oDOP.method)
        # SupportedMethods
        arMethods = oDOP.supported_methods
        self.m_logger.WriteLine3("\t\t\tThe DilutionOfPrecision supports: {0} methods", Array.Length(arMethods))
        iIndex: int = 0
        while iIndex < Array.Length(arMethods):
            eMethod: "FigureOfMeritMethod" = FigureOfMeritMethod(int(arMethods[iIndex]))
            if not oDOP.is_method_supported(eMethod):
                Assert.fail("The {0} Method should be supported!", eMethod)

            # SetMethod
            oDOP.set_method(eMethod)
            self.m_logger.WriteLine6("\t\t\t\tThe new Method is: {0}", oDOP.method)
            Assert.assertEqual(eMethod, oDOP.method)

            iIndex += 1

        # Type
        self.m_logger.WriteLine6("\t\t\tThe current Type is: {0}", oDOP.type)
        # SupportedTypes
        arTypes = oDOP.supported_types
        self.m_logger.WriteLine3("\t\t\tThe DilutionOfPrecision supports: {0} types", Array.Length(arTypes))
        iIndex: int = 0
        while iIndex < Array.Length(arTypes):
            eType: "FigureOfMeritNavigationComputeType" = FigureOfMeritNavigationComputeType(int(arTypes[iIndex]))
            if not oDOP.is_type_supported(eType):
                Assert.fail("The {0} Type should be supported!", eType)

            # SetType
            oDOP.set_type(eType)
            self.m_logger.WriteLine6("\t\t\t\tThe new Type is: {0}", oDOP.type)
            Assert.assertEqual(eType, oDOP.type)
            if ((eType == FigureOfMeritNavigationComputeType.BEST_4_ACCURACY)) or (
                (eType == FigureOfMeritNavigationComputeType.OVER_DETERMINED)
            ):
                with pytest.raises(Exception):
                    definitionData: "IFigureOfMeritDefinitionData" = oDOP.type_data
            elif eType == FigureOfMeritNavigationComputeType.BEST_4:
                definitionData: "IFigureOfMeritDefinitionData" = clr.CastAs(
                    oDOP.type_data, IFigureOfMeritDefinitionData
                )
                oBest4: "FigureOfMeritDefinitionDataBest4" = clr.CastAs(
                    definitionData, FigureOfMeritDefinitionDataBest4
                )
                Assert.assertIsNotNone(oBest4)
                # BestN
                self.m_logger.WriteLine6("\t\t\t\t\tThe current Best4 metric is: {0}", oBest4.best_4_metric)
                oBest4.best_4_metric = FigureOfMeritMethod.NDOP
                self.m_logger.WriteLine6("\t\t\t\t\tThe new Best4 metric is: {0}", oBest4.best_4_metric)
                supportedTypes = oBest4.best_4_metric_supported_types
                omethod: typing.Any
                for omethod in supportedTypes:
                    method: "FigureOfMeritMethod" = FigureOfMeritMethod(int(omethod))
                    Assert.assertTrue(oBest4.is_best_4_metric_supported(method))
                    oBest4.best_4_metric = method
                    Assert.assertEqual(method, oBest4.best_4_metric)

                Assert.assertFalse(oBest4.is_best_4_metric_supported(FigureOfMeritMethod.HDOP3))
                with pytest.raises(Exception):
                    oBest4.best_4_metric = FigureOfMeritMethod.HDOP3
            elif ((eType == FigureOfMeritNavigationComputeType.BEST_N)) or (
                (eType == FigureOfMeritNavigationComputeType.BEST_N_ACCURACY)
            ):
                oBestN: "FigureOfMeritDefinitionDataBestN" = clr.CastAs(
                    oDOP.type_data, FigureOfMeritDefinitionDataBestN
                )
                Assert.assertIsNotNone(oBestN)
                # BestN
                self.m_logger.WriteLine3("\t\t\t\t\tThe current BestN is: {0}", oBestN.best_n)
                oBestN.best_n = 12
                self.m_logger.WriteLine3("\t\t\t\t\tThe new BestN is: {0}", oBestN.best_n)
                Assert.assertEqual(12, oBestN.best_n)
                with pytest.raises(Exception):
                    oBestN.best_n = 123
                supportedTypes = oBestN.best_n_metric_supported_types
                omethod: typing.Any
                for omethod in supportedTypes:
                    method: "FigureOfMeritMethod" = FigureOfMeritMethod(int(omethod))
                    Assert.assertTrue(oBestN.is_best_n_metric_supported(method))
                    oBestN.best_n_metric = method
                    Assert.assertEqual(method, oBestN.best_n_metric)

                Assert.assertFalse(oBestN.is_best_n_metric_supported(FigureOfMeritMethod.HDOP3))
                with pytest.raises(Exception):
                    oBestN.best_n_metric = FigureOfMeritMethod.HDOP3
            else:
                Assert.fail("Invalid Type - {0}!", eType)

            iIndex += 1

        # Invalid Value Action
        oDOP.invalid_value_action = FigureOfMeritInvalidValueActionType.IGNORE
        Assert.assertEqual(FigureOfMeritInvalidValueActionType.IGNORE, oDOP.invalid_value_action)
        oDOP.invalid_value_action = FigureOfMeritInvalidValueActionType.INCLUDE
        Assert.assertEqual(FigureOfMeritInvalidValueActionType.INCLUDE, oDOP.invalid_value_action)

        # TimeStep
        self.m_logger.WriteLine6("\t\t\tThe current TimeStep is: {0}", oDOP.time_step)
        oDOP.time_step = 12.34
        self.m_logger.WriteLine6("\t\t\tThe new TimeStep is: {0}", oDOP.time_step)
        Assert.assertEqual(12.34, oDOP.time_step)
        with pytest.raises(Exception):
            oDOP.time_step = 12345.67

        # TimeStep2
        dop2: "IFigureOfMeritDefinitionDilutionOfPrecision2" = clr.CastAs(
            oDOP, IFigureOfMeritDefinitionDilutionOfPrecision2
        )
        holdUnit: str = self.m_oRoot.units_preferences.get_current_unit_abbrv("TimeUnit")
        self.m_oRoot.units_preferences.set_current_unit("TimeUnit", "min")
        dop2.time_step2 = 2
        Assert.assertEqual(2, dop2.time_step2)
        self.m_oRoot.units_preferences.set_current_unit("TimeUnit", holdUnit)

    # endregion

    # region GfxAttributes
    def GfxAttributes(self, oAttributes: "IFigureOfMeritGraphics2DAttributes", bReadOnly: bool):
        self.m_logger.WriteLine4("----- GRAPHICS ATTRIBUTES TEST (ReadOnly = {0}) ----- BEGIN -----", bReadOnly)
        Assert.assertIsNotNone(oAttributes)
        if bReadOnly:
            # IsVisible
            with pytest.raises(Exception):
                oAttributes.show_graphics = True
            # FillPoints
            with pytest.raises(Exception):
                oAttributes.fill_points = True
            # MarkerStyle
            with pytest.raises(Exception):
                oAttributes.marker_style = "X"
            # Color
            with pytest.raises(Exception):
                oAttributes.color = Colors.from_argb(1122867)

        else:
            # IsVisible (false)
            self.m_logger.WriteLine4("\tThe current IsVisible is: {0}", oAttributes.show_graphics)
            oAttributes.show_graphics = False
            self.m_logger.WriteLine4("\tThe new IsVisible is: {0}", oAttributes.show_graphics)
            Assert.assertFalse(oAttributes.show_graphics)
            # FillPoints (readonly)
            with pytest.raises(Exception):
                oAttributes.fill_points = True
            # MarkerStyle (readonly)
            with pytest.raises(Exception):
                oAttributes.marker_style = "X"
            # Color (readonly)
            with pytest.raises(Exception):
                oAttributes.color = Colors.from_argb(1122867)
            # IsVisible (true)
            oAttributes.show_graphics = True
            self.m_logger.WriteLine4("\tThe new IsVisible is: {0}", oAttributes.show_graphics)
            Assert.assertTrue(oAttributes.show_graphics)
            # FillPoints
            self.m_logger.WriteLine4("\tThe current FillPoints is: {0}", oAttributes.fill_points)
            oAttributes.fill_points = True
            self.m_logger.WriteLine4("\tThe new FillPoints is: {0}", oAttributes.fill_points)
            Assert.assertTrue(oAttributes.fill_points)

            oAttributes.fill_translucency = 55.0
            Assert.assertAlmostEqual(55.0, oAttributes.fill_translucency, delta=Math2.Epsilon12)

            with pytest.raises(Exception):
                oAttributes.marker_style = "X"
            oAttributes.fill_points = False
            self.m_logger.WriteLine4("\tThe new FillPoints is: {0}", oAttributes.fill_points)
            Assert.assertFalse(oAttributes.fill_points)

            # MarkerStyle
            self.m_logger.WriteLine5("\tThe current MarkerStyle is: {0}", oAttributes.marker_style)
            oAttributes.marker_style = "Square"
            self.m_logger.WriteLine5("\tThe new MarkerStyle is: {0}", oAttributes.marker_style)
            Assert.assertEqual("Square", oAttributes.marker_style)
            # Color
            self.m_logger.WriteLine6("\tThe current Color is: 0x{0:X}", oAttributes.color)
            oAttributes.color = Colors.from_argb(1122867)
            self.m_logger.WriteLine6("\tThe new Color is: 0x{0:X}", oAttributes.color)
            AssertEx.AreEqual(Colors.from_argb(1122867), oAttributes.color)

        self.m_logger.WriteLine("----- GRAPHICS ATTRIBUTES TEST ----- END -----")

    # endregion

    # region GfxAnimationAttributes
    def GfxAnimationAttributes(self, oAttributes: "FigureOfMeritGraphics2DAttributesAnimation", bReadOnly: bool):
        self.m_logger.WriteLine4(
            "----- GRAPHICS ATTRIBUTES ANIMATION TEST (ReadOnly = {0}) ----- BEGIN -----", bReadOnly
        )
        Assert.assertIsNotNone(oAttributes)
        if bReadOnly:
            # base class properties test
            self.GfxAttributes(clr.CastAs(oAttributes, IFigureOfMeritGraphics2DAttributes), bReadOnly)
            # Accumulation (readonly)
            with pytest.raises(Exception):
                oAttributes.accumulation = FigureOfMeritGraphics2DAccumulation.NOT_CURRENT

        else:
            klass: "FigureOfMeritGraphics2DAttributesAnimation" = clr.CastAs(
                oAttributes, FigureOfMeritGraphics2DAttributesAnimation
            )
            dispatch: "FigureOfMeritGraphics2DAttributesAnimation" = clr.CastAs(
                oAttributes, FigureOfMeritGraphics2DAttributesAnimation
            )
            # Verify that the color is accessible through the managed class
            cr: Color = klass.color
            AssertEx.AreEqual(cr, klass.color)
            AssertEx.AreEqual(cr, dispatch.color)
            # base class properties test
            self.GfxAttributes(clr.CastAs(oAttributes, IFigureOfMeritGraphics2DAttributes), bReadOnly)
            # Accumulation
            self.m_logger.WriteLine6("\tThe current Accumulation is: {0}", oAttributes.accumulation)
            oAttributes.accumulation = FigureOfMeritGraphics2DAccumulation.CURRENT_TIME
            self.m_logger.WriteLine6("\tThe new Accumulation is: {0}", oAttributes.accumulation)
            Assert.assertEqual(FigureOfMeritGraphics2DAccumulation.CURRENT_TIME, oAttributes.accumulation)
            oAttributes.accumulation = FigureOfMeritGraphics2DAccumulation.NOT_CURRENT
            self.m_logger.WriteLine6("\tThe new Accumulation is: {0}", oAttributes.accumulation)
            Assert.assertEqual(FigureOfMeritGraphics2DAccumulation.NOT_CURRENT, oAttributes.accumulation)
            oAttributes.accumulation = FigureOfMeritGraphics2DAccumulation.NOT_UP_TO_CURRENT
            self.m_logger.WriteLine6("\tThe new Accumulation is: {0}", oAttributes.accumulation)
            Assert.assertEqual(FigureOfMeritGraphics2DAccumulation.NOT_UP_TO_CURRENT, oAttributes.accumulation)
            oAttributes.accumulation = FigureOfMeritGraphics2DAccumulation.UP_TO_CURRENT
            self.m_logger.WriteLine6("\tThe new Accumulation is: {0}", oAttributes.accumulation)
            Assert.assertEqual(FigureOfMeritGraphics2DAccumulation.UP_TO_CURRENT, oAttributes.accumulation)

            oAttributes.fill_points = True
            oAttributes.fill_translucency = 55.0
            Assert.assertAlmostEqual(55.0, oAttributes.fill_translucency, delta=Math2.Epsilon12)

        self.m_logger.WriteLine("----- GRAPHICS ATTRIBUTES ANIMATION TEST ----- END -----")

    # endregion

    # region GfxContours
    def GfxContours(self, oContours: "IFigureOfMeritGraphics2DContours", bReadOnly: bool, bIsVisibleReadOnly: bool):
        self.m_logger.WriteLine4("----- GRAPHICS CONTOURS TEST (ReadOnly = {0})----- BEGIN -----", bReadOnly)
        Assert.assertIsNotNone(oContours)
        if bReadOnly:
            if bIsVisibleReadOnly:
                with pytest.raises(Exception):
                    oContours.show_graphics = True

            # ContourType (readonly)
            with pytest.raises(Exception):
                oContours.contour_type = FigureOfMeritGraphics2DContourType.BLOCK_FILL
            # ColorMethod (readonly)
            with pytest.raises(Exception):
                oContours.color_method = FigureOfMeritGraphics2DColorMethod.EXPLICIT
            # RampColor (readonly)
            self.GfxRampColor(oContours.ramp_color, bReadOnly)
            # LevelAttributes (readonly)
            self.GfxLevelAttributes(oContours.level_attributes, oContours.color_method, bReadOnly)
            # Legend (readonly)
            self.GfxLegend(oContours.legend, bReadOnly, bIsVisibleReadOnly)

        else:
            # IsVisible (false)
            self.m_logger.WriteLine4("\tThe current IsVisible is: {0}", oContours.show_graphics)
            oContours.show_graphics = False
            self.m_logger.WriteLine4("\tThe new IsVisible is: {0}", oContours.show_graphics)
            Assert.assertFalse(oContours.show_graphics)
            # ContourType (readonly)
            with pytest.raises(Exception):
                oContours.contour_type = FigureOfMeritGraphics2DContourType.BLOCK_FILL
            # ColorMethod (readonly)
            with pytest.raises(Exception):
                oContours.color_method = FigureOfMeritGraphics2DColorMethod.EXPLICIT
            # IsVisible (true)
            oContours.show_graphics = True
            self.m_logger.WriteLine4("\tThe new IsVisible is: {0}", oContours.show_graphics)
            Assert.assertTrue(oContours.show_graphics)
            # ContourType
            self.m_logger.WriteLine6("\tThe current ContourType is: {0}", oContours.contour_type)
            oContours.contour_type = FigureOfMeritGraphics2DContourType.BLOCK_FILL
            self.m_logger.WriteLine6("\tThe new ContourType is: {0}", oContours.contour_type)
            Assert.assertEqual(FigureOfMeritGraphics2DContourType.BLOCK_FILL, oContours.contour_type)
            oContours.contour_type = FigureOfMeritGraphics2DContourType.SMOOTH_FILL
            self.m_logger.WriteLine6("\tThe new ContourType is: {0}", oContours.contour_type)
            Assert.assertEqual(FigureOfMeritGraphics2DContourType.SMOOTH_FILL, oContours.contour_type)
            # ColorMethod
            self.m_logger.WriteLine6("\tThe current ColorMethod is: {0}", oContours.color_method)
            oContours.color_method = FigureOfMeritGraphics2DColorMethod.EXPLICIT
            self.m_logger.WriteLine6("\tThe new ColorMethod is: {0}", oContours.color_method)
            Assert.assertEqual(FigureOfMeritGraphics2DColorMethod.EXPLICIT, oContours.color_method)
            # LevelAttributes
            self.GfxLevelAttributes(oContours.level_attributes, oContours.color_method, bReadOnly)
            oContours.color_method = FigureOfMeritGraphics2DColorMethod.COLOR_RAMP
            self.m_logger.WriteLine6("\tThe new ColorMethod is: {0}", oContours.color_method)
            Assert.assertEqual(FigureOfMeritGraphics2DColorMethod.COLOR_RAMP, oContours.color_method)
            # RampColor
            self.GfxRampColor(oContours.ramp_color, bReadOnly)
            # LevelAttributes
            self.GfxLevelAttributes(oContours.level_attributes, oContours.color_method, bReadOnly)
            # Legend
            self.GfxLegend(oContours.legend, bReadOnly, bIsVisibleReadOnly)

            # Show up to max only option
            oContours.show_up_to_maximum_only = True
            Assert.assertTrue(oContours.show_up_to_maximum_only)
            oContours.show_up_to_maximum_only = False
            Assert.assertFalse(oContours.show_up_to_maximum_only)

        self.m_logger.WriteLine("----- GRAPHICS CONTOURS TEST ----- END -----")

    # endregion

    # region GfxContours
    def GfxContourLines(self, oContours: "IFigureOfMeritGraphics2DContours", bReadOnly: bool):
        self.m_logger.WriteLine4("----- GRAPHICS CONTOUR LiNES TEST (ReadOnly = {0})----- BEGIN -----", bReadOnly)
        Assert.assertIsNotNone(oContours)
        if bReadOnly:
            # ShowContourLines (readonly)
            with pytest.raises(Exception):
                oContours.show_contour_lines = True
            # LineWidth (readonly)
            with pytest.raises(Exception):
                oContours.line_width = 3

        else:
            # Show contour lines
            oContours.show_contour_lines = True
            Assert.assertTrue(oContours.show_contour_lines)
            oContours.show_contour_lines = False
            Assert.assertFalse(oContours.show_contour_lines)

            # Show contour lines
            oContours.show_contour_lines = True
            oContours.line_width = 5
            Assert.assertEqual(5, oContours.line_width)
            oContours.line_width = 1
            Assert.assertEqual(1, oContours.line_width)

        self.m_logger.WriteLine("----- GRAPHICS CONTOUR LINES TEST ----- END -----")

    # endregion

    # region GfxAnimationContours
    def GfxAnimationContours(
        self, oBaseContours: "IFigureOfMeritGraphics2DContours", bReadOnly: bool, bIsVisibleReadOnly: bool
    ):
        self.m_logger.WriteLine4("----- GRAPHICS CONTOURS ANIMATION TEST (ReadOnly = {0})----- BEGIN -----", bReadOnly)
        Assert.assertIsNotNone(oBaseContours)
        oContours: "FigureOfMeritGraphics2DContoursAnimation" = clr.CastAs(
            oBaseContours, FigureOfMeritGraphics2DContoursAnimation
        )
        Assert.assertIsNotNone(oContours)
        if bReadOnly:
            # base class properties test
            self.GfxContours(oContours, bReadOnly, bIsVisibleReadOnly)
            # UseStaticContours (readonly)
            with pytest.raises(Exception):
                oContours.use_static_contours = True

        else:
            # UseStaticContours (false)
            self.m_logger.WriteLine4("\tThe current UseStaticContours is: {0}", oContours.use_static_contours)
            oContours.use_static_contours = False
            self.m_logger.WriteLine4("\tThe new UseStaticContours is: {0}", oContours.use_static_contours)
            Assert.assertFalse(oContours.use_static_contours)
            # base class properties test
            self.GfxContours(oContours, False, bIsVisibleReadOnly)
            # UseStaticContours (true)
            oContours.use_static_contours = True
            self.m_logger.WriteLine4("\tThe new UseStaticContours is: {0}", oContours.use_static_contours)
            Assert.assertTrue(oContours.use_static_contours)
            # base class properties test
            self.GfxContours(oContours, True, bIsVisibleReadOnly)

        self.m_logger.WriteLine("----- GRAPHICS CONTOURS ANIMATION TEST ----- END -----")

    # endregion

    # region GfxRampColor
    def GfxRampColor(self, oColor: "FigureOfMeritGraphics2DRampColor", bReadOnly: bool):
        self.m_logger.WriteLine("----- GRAPHICS RAMP COLOR TEST ----- BEGIN -----")
        Assert.assertIsNotNone(oColor)
        if bReadOnly:
            # StartColor
            with pytest.raises(Exception):
                oColor.start_color = Colors.from_argb(10061943)
            # EndColor
            with pytest.raises(Exception):
                oColor.end_color = Colors.from_argb(13426158)

        else:
            # StartColor
            self.m_logger.WriteLine6("\tThe current StartColor is: 0x{0:X}", oColor.start_color)
            oColor.start_color = Colors.from_argb(10061943)
            self.m_logger.WriteLine6("\tThe new StartColor is: 0x{0:X}", oColor.start_color)
            AssertEx.AreEqual(Colors.from_argb(10061943), oColor.start_color)
            # EndColor
            self.m_logger.WriteLine6("\tThe current EndColor is: 0x{0:X}", oColor.end_color)
            oColor.end_color = Colors.from_argb(13426158)
            self.m_logger.WriteLine6("\tThe new EndColor is: 0x{0:X}", oColor.end_color)
            AssertEx.AreEqual(Colors.from_argb(13426158), oColor.end_color)

        self.m_logger.WriteLine("----- GRAPHICS RAMP COLOR TEST ----- END -----")

    # endregion

    # region GfxLevelAttributes
    def GfxLevelAttributes(
        self,
        oCollection: "FigureOfMeritGraphics2DLevelAttributesCollection",
        eMethod: "FigureOfMeritGraphics2DColorMethod",
        bReadOnly: bool,
    ):
        self.m_logger.WriteLine("----- GRAPHICS LEVEL ATTRIBUTES TEST ----- BEGIN -----")
        Assert.assertIsNotNone(oCollection)
        if bReadOnly:
            # AddLevel
            with pytest.raises(Exception):
                oCollection.add_level(123)
            # AddLevelRange
            with pytest.raises(Exception):
                oCollection.add_level_range(1, 25, 5)
            if oCollection.count > 0:
                with pytest.raises(Exception):
                    oCollection.remove_at(0)

            # RemoveAll
            with pytest.raises(Exception):
                oCollection.remove_all()

        else:
            # Count
            self.m_logger.WriteLine3(
                "\tThe current LevelAttributes collection contains: {0} elements.", oCollection.count
            )
            # RemoveAll
            oCollection.remove_all()
            self.m_logger.WriteLine3("\tThe new LevelAttributes collection contains: {0} elements.", oCollection.count)
            Assert.assertEqual(0, oCollection.count)
            # AddLevelRange
            oCollection.add_level_range(20, 40, 5)
            Assert.assertEqual(5, oCollection.count)
            with pytest.raises(Exception):
                oCollection.add_level_range(50, 10, 5)
            with pytest.raises(Exception):
                oCollection.add_level_range(10, 20, -5)
            self.m_logger.WriteLine3("\tThe new LevelAttributes collection contains: {0} elements.", oCollection.count)
            oElem: "FigureOfMeritGraphics2DLevelAttributesElement"
            for oElem in oCollection:
                # _NewEnum
                self.m_logger.WriteLine7("\t\tElement: Level = {0}, Color = 0x{1:X}", oElem.level, oElem.color)

            # AddLevel
            gfxLevelAttributesElement: "FigureOfMeritGraphics2DLevelAttributesElement" = oCollection.add_level(37)
            Assert.assertIsNotNone(gfxLevelAttributesElement)
            Assert.assertEqual(6, oCollection.count)
            self.m_logger.WriteLine3("\tThe new LevelAttributes collection contains: {0} elements.", oCollection.count)
            oElem: "FigureOfMeritGraphics2DLevelAttributesElement"
            for oElem in oCollection:
                self.m_logger.WriteLine7("\t\tElement: Level = {0}, Color = 0x{1:X}", oElem.level, oElem.color)

            # Level
            self.m_logger.WriteLine6("\tThe current Level is: {0}", gfxLevelAttributesElement.level)
            gfxLevelAttributesElement.level = 47
            self.m_logger.WriteLine6("\tThe new Level is: {0}", gfxLevelAttributesElement.level)
            Assert.assertEqual(47, gfxLevelAttributesElement.level)
            # Color
            self.m_logger.WriteLine6("\tThe current Color is: 0x{0:X}", gfxLevelAttributesElement.color)
            if eMethod == FigureOfMeritGraphics2DColorMethod.EXPLICIT:
                gfxLevelAttributesElement.color = Colors.from_argb(13426158)
                self.m_logger.WriteLine6("\tThe new Color is: 0x{0:X}", gfxLevelAttributesElement.color)
                AssertEx.AreEqual(Colors.from_argb(13426158), gfxLevelAttributesElement.color)

            else:
                with pytest.raises(Exception):
                    gfxLevelAttributesElement.color = Colors.from_argb(13426158)

            self.m_logger.WriteLine3("\tThe new LevelAttributes collection contains: {0} elements.", oCollection.count)
            iIndex: int = 0
            while iIndex < oCollection.count:
                # Item
                self.m_logger.WriteLine8(
                    "\t\tElement {2}: Level = {0}, Color = 0x{1:X}",
                    oCollection[iIndex].level,
                    oCollection[iIndex].color,
                    iIndex,
                )

                iIndex += 1

            # RemoveAt
            oCollection.remove_at(0)
            Assert.assertEqual(5, oCollection.count)
            self.m_logger.WriteLine3("\tThe new LevelAttributes collection contains: {0} elements.", oCollection.count)
            iIndex: int = 0
            while iIndex < oCollection.count:
                # Item
                self.m_logger.WriteLine8(
                    "\t\tElement {2}: Level = {0}, Color = 0x{1:X}",
                    oCollection[iIndex].level,
                    oCollection[iIndex].color,
                    iIndex,
                )

                iIndex += 1

            # RemoveAll
            oCollection.remove_all()
            self.m_logger.WriteLine3("\tThe new LevelAttributes collection contains: {0} elements.", oCollection.count)
            Assert.assertEqual(0, oCollection.count)

        self.m_logger.WriteLine("----- GRAPHICS LEVEL ATTRIBUTES TEST ----- END -----")

    # endregion

    # region GfxLegend
    def GfxLegend(self, oLegend: "FigureOfMeritGraphics2DLegend", bReadOnly: bool, bIsVisibleReadOnly: bool):
        self.m_logger.WriteLine4("----- GRAPHICS LEGEND TEST (ReadOnly = {0})----- BEGIN -----", bReadOnly)
        Assert.assertIsNotNone(oLegend)
        if bReadOnly:
            # ColorOptions
            self.GfxLegendColorOptions(oLegend.color_options, bReadOnly, bIsVisibleReadOnly)
            # TextOptions
            self.GfxLegendTextOptions(oLegend.text_options, bReadOnly, bIsVisibleReadOnly)
            # RangeColorOptions
            self.GfxLegendRangeColorOptions(oLegend.range_color_options, bReadOnly, bIsVisibleReadOnly)
            # GfxWindow
            self.GfxLegend2DWindowLayout(oLegend.graphics_2d_window, bReadOnly, bIsVisibleReadOnly)
            # VOWindow
            self.GfxLegend3DWindowLayout(oLegend.graphics_3d_window, bReadOnly, bIsVisibleReadOnly)

        else:
            # ColorOptions
            self.GfxLegendColorOptions(oLegend.color_options, bReadOnly, bIsVisibleReadOnly)
            # TextOptions
            self.GfxLegendTextOptions(oLegend.text_options, bReadOnly, bIsVisibleReadOnly)
            # RangeColorOptions
            self.GfxLegendRangeColorOptions(oLegend.range_color_options, bReadOnly, bIsVisibleReadOnly)
            # GfxWindow
            self.GfxLegend2DWindowLayout(oLegend.graphics_2d_window, bReadOnly, bIsVisibleReadOnly)
            # VOWindow
            self.GfxLegend3DWindowLayout(oLegend.graphics_3d_window, bReadOnly, bIsVisibleReadOnly)

        self.m_logger.WriteLine("----- GRAPHICS LEGENT TEST ----- END -----")

    # endregion

    # region GfxLegendColorOptions
    def GfxLegendColorOptions(
        self, oOptions: "FigureOfMeritGraphics2DColorOptions", bReadOnly: bool, bIsVisibleReadOnly: bool
    ):
        Assert.assertIsNotNone(oOptions)
        if (not bReadOnly) or (not bIsVisibleReadOnly):
            # BackgroundColor
            self.m_logger.WriteLine6("\tThe current Background is: {0}", oOptions.background_color)
            oOptions.background_color = Colors.Blue
            self.m_logger.WriteLine6("\tThe new Background is: {0}", oOptions.background_color)
            Assert.assertEqual(Colors.Blue, oOptions.background_color)
            # TextColor
            self.m_logger.WriteLine6("\tThe current Text is: {0}", oOptions.text_color)
            oOptions.text_color = Colors.Green
            self.m_logger.WriteLine6("\tThe new Text is: {0}", oOptions.text_color)
            Assert.assertEqual(Colors.Green, oOptions.text_color)

    @staticmethod
    def GetColor(color: int):
        return color

    # endregion

    # region GfxLegendTextOptions
    def GfxLegendTextOptions(
        self, oOptions: "FigureOfMeritGraphics2DTextOptions", bReadOnly: bool, bIsVisibleReadOnly: bool
    ):
        Assert.assertIsNotNone(oOptions)
        if bReadOnly and bIsVisibleReadOnly:
            # Title
            with pytest.raises(Exception):
                oOptions.title = "Text Options ReadOnly Title"
            # NumDecimalDigits
            with pytest.raises(Exception):
                oOptions.number_of_decimal_digits = 12
            # FloatingPointFormat
            with pytest.raises(Exception):
                oOptions.floating_point_format = FigureOfMeritGraphics2DFloatingPointFormat.FLOATING_POINT

        else:
            # Title
            self.m_logger.WriteLine5("\tThe current Title is: {0}", oOptions.title)
            oOptions.title = ""
            self.m_logger.WriteLine5("\tThe new Title is: {0}", oOptions.title)
            Assert.assertEqual("", oOptions.title)
            oOptions.title = "A new Legend title"
            self.m_logger.WriteLine5("\tThe new Title is: {0}", oOptions.title)
            Assert.assertEqual("A new Legend title", oOptions.title)
            # NumDecimalDigits
            self.m_logger.WriteLine3("\tThe current NumDecimalDigits is: {0}", oOptions.number_of_decimal_digits)
            oOptions.number_of_decimal_digits = 12
            self.m_logger.WriteLine3("\tThe new NumDecimalDigits is: {0}", oOptions.number_of_decimal_digits)
            Assert.assertEqual(12, oOptions.number_of_decimal_digits)
            with pytest.raises(Exception):
                oOptions.number_of_decimal_digits = 123
            # FloatingPointFormat
            self.m_logger.WriteLine6("\tThe current FloatingPointFormat is: {0}", oOptions.floating_point_format)
            oOptions.floating_point_format = FigureOfMeritGraphics2DFloatingPointFormat.FLOATING_POINT
            self.m_logger.WriteLine6("\tThe new FloatingPointFormat is: {0}", oOptions.floating_point_format)
            Assert.assertEqual(
                FigureOfMeritGraphics2DFloatingPointFormat.FLOATING_POINT, oOptions.floating_point_format
            )
            oOptions.floating_point_format = FigureOfMeritGraphics2DFloatingPointFormat.SCIENTIFIC_LOWERCASE_E
            self.m_logger.WriteLine6("\tThe new FloatingPointFormat is: {0}", oOptions.floating_point_format)
            Assert.assertEqual(
                FigureOfMeritGraphics2DFloatingPointFormat.SCIENTIFIC_LOWERCASE_E, oOptions.floating_point_format
            )
            oOptions.floating_point_format = FigureOfMeritGraphics2DFloatingPointFormat.SCIENTIFIC_UPPERCASE_E
            self.m_logger.WriteLine6("\tThe new FloatingPointFormat is: {0}", oOptions.floating_point_format)
            Assert.assertEqual(
                FigureOfMeritGraphics2DFloatingPointFormat.SCIENTIFIC_UPPERCASE_E, oOptions.floating_point_format
            )

    # endregion

    # region GfxLegendRangeColorOptions
    def GfxLegendRangeColorOptions(
        self, oOptions: "FigureOfMeritGraphics2DRangeColorOptions", bReadOnly: bool, bIsVisibleReadOnly: bool
    ):
        Assert.assertIsNotNone(oOptions)
        if bReadOnly and bIsVisibleReadOnly:
            # ColorSquareHeight
            with pytest.raises(Exception):
                oOptions.color_square_height = 12
            # ColorSquareWidth
            with pytest.raises(Exception):
                oOptions.color_square_width = 34
            # Direction
            with pytest.raises(Exception):
                oOptions.direction = FigureOfMeritGraphics2DDirection.HORIZONTAL_MAXIMUM_TO_MINIMUM
            # MaxSquaresPerRow
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_row = 12
            # MaxSquaresPerColumn
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_column = 34

        else:
            # ColorSquareHeight
            self.m_logger.WriteLine3("\tThe current ColorSquareHeight is: {0}", oOptions.color_square_height)
            oOptions.color_square_height = 12
            self.m_logger.WriteLine3("\tThe new ColorSquareHeight is: {0}", oOptions.color_square_height)
            Assert.assertEqual(12, oOptions.color_square_height)
            with pytest.raises(Exception):
                oOptions.color_square_height = 123
            # ColorSquareWidth
            self.m_logger.WriteLine3("\tThe current ColorSquareWidth is: {0}", oOptions.color_square_width)
            oOptions.color_square_width = 34
            self.m_logger.WriteLine3("\tThe new ColorSquareWidth is: {0}", oOptions.color_square_width)
            Assert.assertEqual(34, oOptions.color_square_width)
            with pytest.raises(Exception):
                oOptions.color_square_width = 123
            # Direction (HORIZONTAL_MAXIMUM_TO_MINIMUM)
            self.m_logger.WriteLine6("\tThe current Direction is: {0}", oOptions.direction)
            oOptions.direction = FigureOfMeritGraphics2DDirection.HORIZONTAL_MAXIMUM_TO_MINIMUM
            self.m_logger.WriteLine6("\tThe new Direction is: {0}", oOptions.direction)
            Assert.assertEqual(FigureOfMeritGraphics2DDirection.HORIZONTAL_MAXIMUM_TO_MINIMUM, oOptions.direction)
            # MaxSquaresPerRow
            self.m_logger.WriteLine3("\tThe current MaxSquaresPerRow is: {0}", oOptions.maximum_squares_per_row)
            oOptions.maximum_squares_per_row = 34
            self.m_logger.WriteLine3("\tThe new MaxSquaresPerRow is: {0}", oOptions.maximum_squares_per_row)
            Assert.assertEqual(34, oOptions.maximum_squares_per_row)
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_row = 123456
            # MaxSquaresPerColumn
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_column = 34
            # Direction (HORIZONTAL_MINIMUM_TO_MAXIMUM)
            oOptions.direction = FigureOfMeritGraphics2DDirection.HORIZONTAL_MINIMUM_TO_MAXIMUM
            self.m_logger.WriteLine6("\tThe new Direction is: {0}", oOptions.direction)
            Assert.assertEqual(FigureOfMeritGraphics2DDirection.HORIZONTAL_MINIMUM_TO_MAXIMUM, oOptions.direction)
            # MaxSquaresPerRow
            self.m_logger.WriteLine3("\tThe current MaxSquaresPerRow is: {0}", oOptions.maximum_squares_per_row)
            oOptions.maximum_squares_per_row = 56
            self.m_logger.WriteLine3("\tThe new MaxSquaresPerRow is: {0}", oOptions.maximum_squares_per_row)
            Assert.assertEqual(56, oOptions.maximum_squares_per_row)
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_row = 12345
            # MaxSquaresPerColumn
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_column = 12
            # Direction (VERTICAL_MAXIMUM_TO_MINIMUM)
            oOptions.direction = FigureOfMeritGraphics2DDirection.VERTICAL_MAXIMUM_TO_MINIMUM
            self.m_logger.WriteLine6("\tThe new Direction is: {0}", oOptions.direction)
            Assert.assertEqual(FigureOfMeritGraphics2DDirection.VERTICAL_MAXIMUM_TO_MINIMUM, oOptions.direction)
            # MaxSquaresPerColumn
            self.m_logger.WriteLine3("\tThe current MaxSquaresPerColumn is: {0}", oOptions.maximum_squares_per_column)
            oOptions.maximum_squares_per_column = 56
            self.m_logger.WriteLine3("\tThe new MaxSquaresPerColumn is: {0}", oOptions.maximum_squares_per_column)
            Assert.assertEqual(56, oOptions.maximum_squares_per_column)
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_column = 12345
            # MaxSquaresPerRow
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_row = 12
            # Direction (VERTICAL_MINIMUM_TO_MAXIMUM)
            oOptions.direction = FigureOfMeritGraphics2DDirection.VERTICAL_MINIMUM_TO_MAXIMUM
            self.m_logger.WriteLine6("\tThe new Direction is: {0}", oOptions.direction)
            Assert.assertEqual(FigureOfMeritGraphics2DDirection.VERTICAL_MINIMUM_TO_MAXIMUM, oOptions.direction)
            # MaxSquaresPerColumn
            self.m_logger.WriteLine3("\tThe current MaxSquaresPerColumn is: {0}", oOptions.maximum_squares_per_column)
            oOptions.maximum_squares_per_column = 32
            self.m_logger.WriteLine3("\tThe new MaxSquaresPerColumn is: {0}", oOptions.maximum_squares_per_column)
            Assert.assertEqual(32, oOptions.maximum_squares_per_column)
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_column = 12345
            # MaxSquaresPerRow
            with pytest.raises(Exception):
                oOptions.maximum_squares_per_row = 34

    # endregion

    # region GfxLegend2DWindowLayout
    def GfxLegend2DWindowLayout(
        self, oWindow: "FigureOfMeritGraphics2DLegendWindow", bReadOnly: bool, bIsVisibleReadOnly: bool
    ):
        Assert.assertIsNotNone(oWindow)
        if bReadOnly and bIsVisibleReadOnly:
            # IsVisibleOnMap (readonly)
            with pytest.raises(Exception):
                oWindow.show_on_map = True
            # PositionOnMap (readonly)
            self.GfxLegendPositionOnMap(oWindow.position_on_map, bReadOnly)

        else:
            # IsVisibleOnMap (false)
            self.m_logger.WriteLine4("\tThe current IsVisibleOnMap is: {0}", oWindow.show_on_map)
            oWindow.show_on_map = False
            self.m_logger.WriteLine4("\tThe new IsVisibleOnMap is: {0}", oWindow.show_on_map)
            Assert.assertFalse(oWindow.show_on_map)
            # PositionOnMap (readonly)
            self.GfxLegendPositionOnMap(oWindow.position_on_map, True)
            # IsVisibleOnMap (true)
            oWindow.show_on_map = True
            self.m_logger.WriteLine4("\tThe new IsVisibleOnMap is: {0}", oWindow.show_on_map)
            Assert.assertTrue(oWindow.show_on_map)
            # PositionOnMap
            self.GfxLegendPositionOnMap(oWindow.position_on_map, False)

    # endregion

    # region GfxLegend3DWindowLayout
    def GfxLegend3DWindowLayout(
        self, oWindow: "FigureOfMeritGraphics3DLegendWindow", bReadOnly: bool, bIsVisibleReadOnly: bool
    ):
        Assert.assertIsNotNone(oWindow)
        if bReadOnly and bIsVisibleReadOnly:
            # IsVisibleOnMap (readonly)
            with pytest.raises(Exception):
                oWindow.show_on_map = True
            # Translucency (readonly)
            with pytest.raises(Exception):
                oWindow.translucency = 67.89
            # PositionOnMap (readonly)
            self.GfxLegendPositionOnMap(oWindow.position_on_map, bReadOnly)

        else:
            # IsVisibleOnMap (false)
            self.m_logger.WriteLine4("\tThe current IsVisibleOnMap is: {0}", oWindow.show_on_map)
            oWindow.show_on_map = False
            self.m_logger.WriteLine4("\tThe new IsVisibleOnMap is: {0}", oWindow.show_on_map)
            Assert.assertFalse(oWindow.show_on_map)
            # PositionOnMap (readonly)
            self.GfxLegendPositionOnMap(oWindow.position_on_map, True)
            # IsVisibleOnMap (true)
            oWindow.show_on_map = True
            self.m_logger.WriteLine4("\tThe new IsVisibleOnMap is: {0}", oWindow.show_on_map)
            Assert.assertTrue(oWindow.show_on_map)
            # PositionOnMap
            self.GfxLegendPositionOnMap(oWindow.position_on_map, False)
            # Translucency
            self.m_logger.WriteLine6("\tThe current Translucency is: {0}", oWindow.translucency)
            oWindow.translucency = 23.456
            self.m_logger.WriteLine6("\tThe new Translucency is: {0}", oWindow.translucency)
            Assert.assertEqual(23.456, oWindow.translucency)
            with pytest.raises(Exception):
                oWindow.translucency = 123.456

    # endregion

    # region GfxLegendPositionOnMap
    def GfxLegendPositionOnMap(self, oPosition: "FigureOfMeritGraphics2DPositionOnMap", bReadOnly: bool):
        Assert.assertIsNotNone(oPosition)
        if bReadOnly:
            # X (readonly)
            with pytest.raises(Exception):
                oPosition.x = 123
            # Y (readonly)
            with pytest.raises(Exception):
                oPosition.y = 123

        else:
            # X
            self.m_logger.WriteLine3("\tThe current X is: {0}", oPosition.x)
            oPosition.x = 123
            self.m_logger.WriteLine3("\tThe new X is: {0}", oPosition.x)
            Assert.assertEqual(123, oPosition.x)
            with pytest.raises(Exception):
                oPosition.x = -123
            # Y
            self.m_logger.WriteLine3("\tThe current Y is: {0}", oPosition.y)
            oPosition.y = 234
            self.m_logger.WriteLine3("\tThe new Y is: {0}", oPosition.y)
            Assert.assertEqual(234, oPosition.y)
            with pytest.raises(Exception):
                oPosition.y = -123

    # endregion

    # region GfxObjectCoverage
    def GfxObjectCoverage(self, oStkObjectCoverage: "ObjectCoverage"):
        self.m_logger.WriteLine("----- OBJECT COVERAGE GRAPHICS TEST ----- BEGIN -----")
        Assert.assertIsNotNone(oStkObjectCoverage)
        oObjCovFOM: "ObjectCoverageFigureOfMerit" = clr.CastAs(
            oStkObjectCoverage.figure_of_merit, ObjectCoverageFigureOfMerit
        )
        Assert.assertIsNotNone(oObjCovFOM)

        facAssetName: str = "Facility/Facility1"
        oObjCovFOM.set_access_constraint_definition(FigureOfMeritConstraintName.ALTITUDE)
        oCollection: "CoverageAssetListCollection" = oStkObjectCoverage.assets
        if Array.IndexOf(oCollection.available_assets, facAssetName) != -1:
            if oCollection.can_assign_asset(facAssetName):
                assetListElement: "CoverageAssetListElement" = oCollection.add(facAssetName)
                assetListElement.required = True
                oStkObjectCoverage.compute()

                # static
                self.m_logger.WriteLine3(
                    "\tThe current object coverage (static) contour LineWidth is: {0}",
                    oObjCovFOM.graphics.static.contours.line_width,
                )
                oObjCovFOM.graphics.static.contours.line_width = 4
                self.m_logger.WriteLine3(
                    "\tThe new object coverage (static) contour LineWidth is: {0}",
                    oObjCovFOM.graphics.static.contours.line_width,
                )
                Assert.assertEqual(4, oObjCovFOM.graphics.static.contours.line_width)

                self.m_logger.WriteLine6(
                    "\tThe current object coverage (static) contour LineStyle is: {0}",
                    oObjCovFOM.graphics.static.contours.line_style,
                )
                oObjCovFOM.graphics.static.contours.line_style = LineStyle.DOT_DASHED
                self.m_logger.WriteLine6(
                    "\tThe new object coverage (static)  contour LineStyle is: {0}",
                    oObjCovFOM.graphics.static.contours.line_style,
                )
                Assert.assertEqual(LineStyle.DOT_DASHED, oObjCovFOM.graphics.static.contours.line_style)

                self.m_logger.WriteLine6(
                    "\tThe current object coverage (static) contour LineTranslucency is: {0}",
                    oObjCovFOM.graphics.static.contours.line_translucency,
                )
                oObjCovFOM.graphics.static.contours.line_translucency = 77.7
                self.m_logger.WriteLine6(
                    "\tThe new object coverage (static)  contour LineTranslucency is: {0}",
                    oObjCovFOM.graphics.static.contours.line_translucency,
                )
                Assert.assertAlmostEqual(
                    77.7, oObjCovFOM.graphics.static.contours.line_translucency, delta=Math2.Epsilon12
                )

                # animation
                self.m_logger.WriteLine3(
                    "\tThe current object coverage (animation) contour LineWidth is: {0}",
                    oObjCovFOM.graphics.animation_settings.contours.line_width,
                )
                oObjCovFOM.graphics.animation_settings.contours.line_width = 4
                self.m_logger.WriteLine3(
                    "\tThe new object coverage (animation) contour LineWidth is: {0}",
                    oObjCovFOM.graphics.animation_settings.contours.line_width,
                )
                Assert.assertEqual(4, oObjCovFOM.graphics.animation_settings.contours.line_width)

                self.m_logger.WriteLine6(
                    "\tThe current object coverage (animation) contour LineStyle is: {0}",
                    oObjCovFOM.graphics.animation_settings.contours.line_style,
                )
                oObjCovFOM.graphics.animation_settings.contours.line_style = LineStyle.DOT_DASHED
                self.m_logger.WriteLine6(
                    "\tThe new object coverage (animation)  contour LineStyle is: {0}",
                    oObjCovFOM.graphics.animation_settings.contours.line_style,
                )
                Assert.assertEqual(LineStyle.DOT_DASHED, oObjCovFOM.graphics.animation_settings.contours.line_style)

                self.m_logger.WriteLine6(
                    "\tThe current object coverage (animation) contour LineTranslucency is: {0}",
                    oObjCovFOM.graphics.animation_settings.contours.line_translucency,
                )
                oObjCovFOM.graphics.animation_settings.contours.line_translucency = 66.6
                self.m_logger.WriteLine6(
                    "\tThe new object coverage (animation) contour LineTranslucency is: {0}",
                    oObjCovFOM.graphics.animation_settings.contours.line_translucency,
                )
                Assert.assertAlmostEqual(
                    66.6, oObjCovFOM.graphics.animation_settings.contours.line_translucency, delta=Math2.Epsilon12
                )

                oStkObjectCoverage.clear_coverage()

        else:
            Assert.fail("Asset not found. GfxObjectCoverage Failed")

        self.m_logger.WriteLine("----- OBJECT COVERAGE GRAPHICS TEST ----- END -----")

    # endregion
