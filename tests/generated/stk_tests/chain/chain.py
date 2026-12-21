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
from interfaces.stk_objects import *
from logger import *
from math2 import *
from vehicle.vehicle_basic import *
from ansys.stk.core.utilities.colors import *
from ansys.stk.core.stkobjects import *


class EarlyBoundTests(TestBase):
    def __init__(self, *args, **kwargs):
        super(EarlyBoundTests, self).__init__(*args, **kwargs)

    # region OneTimeSetUp
    @staticmethod
    def setUpClass():
        try:
            TestBase.Initialize()
            TestBase.LoadTestScenario(Path.Combine("ChainTests", "ChainTests.sc"))
            EarlyBoundTests.AG_CH = Chain(TestBase.Application.current_scenario.children["Chain1"])

        except Exception as e:
            raise e

    # endregion

    # region OneTimeTearDown
    @staticmethod
    def tearDownClass():
        EarlyBoundTests.AG_CH = None
        TestBase.Uninitialize()

    # endregion

    # region Static DataMembers
    AG_CH: "Chain" = None
    # endregion

    # region BasicDescription
    @category("Basic Tests")
    def test_BasicDescription(self):
        Assert.assertNotEqual(None, EarlyBoundTests.AG_CH)
        obj: "ISTKObject" = ISTKObject(EarlyBoundTests.AG_CH)

        # Short Description test
        obj.short_description = "This is a new short description."
        Assert.assertEqual("This is a new short description.", obj.short_description)
        obj.short_description = ""
        Assert.assertEqual("", obj.short_description)

        # Long Description test
        obj.long_description = "This is a new Long description."
        Assert.assertEqual("This is a new Long description.", obj.long_description)
        obj.long_description = ""
        Assert.assertEqual("", obj.long_description)

    # endregion

    # region STKObject
    @category("Basic Tests")
    def test_STKObject(self):
        oHelper = STKObjectHelper()
        oHelper.Run(clr.CastAs(EarlyBoundTests.AG_CH, ISTKObject))
        oHelper.TestObjectFilesArray((ISTKObject(EarlyBoundTests.AG_CH)).object_files)

    # endregion

    ##region Definition
    # [Test]
    # [Category("Basic Tests")]
    # public void Definition()
    # {
    #    logger.WriteLine("----- THE CHAIN DEFINITION TEST ----- BEGIN -----");

    #    //ObjectLinkCollectionHelper oHelper = new ObjectLinkCollectionHelper(true);
    #    //oHelper.Run(AG_CH.Objects, Application);

    #    // The "Objects" property was removed, and replaced by the StartObject, EndObject, and Connections properties.
    #    // These properties are fully tested in these tests:  AdvancedRoutingIndividualObjs and AdvancedRoutingSatCollection

    #    logger.WriteLine("----- THE CHAIN DEFINITION TEST ----- END -----");
    # }
    ##endregion

    # region Advanced
    @category("Basic Tests")
    def test_Advanced(self):
        TestBase.logger.WriteLine("----- THE CHAIN ADVANCED TEST ----- BEGIN -----")
        # AutoRecompute
        TestBase.logger.WriteLine4("\tThe current AutoRecompute is: {0}", EarlyBoundTests.AG_CH.recompute_automatically)
        EarlyBoundTests.AG_CH.recompute_automatically = False
        TestBase.logger.WriteLine4("\tThe new AutoRecompute is: {0}", EarlyBoundTests.AG_CH.recompute_automatically)
        Assert.assertFalse(EarlyBoundTests.AG_CH.recompute_automatically)
        EarlyBoundTests.AG_CH.recompute_automatically = True
        TestBase.logger.WriteLine4("\tThe new AutoRecompute is: {0}", EarlyBoundTests.AG_CH.recompute_automatically)
        Assert.assertTrue(EarlyBoundTests.AG_CH.recompute_automatically)

        # DataSaveMode
        TestBase.logger.WriteLine6("\tThe current DataSaveMode is: {0}", EarlyBoundTests.AG_CH.data_save_mode)
        EarlyBoundTests.AG_CH.data_save_mode = DataSaveMode.DONT_SAVE_ACCESSES
        TestBase.logger.WriteLine6("\tThe new DataSaveMode is: {0}", EarlyBoundTests.AG_CH.data_save_mode)
        Assert.assertEqual(DataSaveMode.DONT_SAVE_ACCESSES, EarlyBoundTests.AG_CH.data_save_mode)
        EarlyBoundTests.AG_CH.data_save_mode = DataSaveMode.DONT_SAVE_COMPUTE_ON_LOAD
        TestBase.logger.WriteLine6("\tThe new DataSaveMode is: {0}", EarlyBoundTests.AG_CH.data_save_mode)
        Assert.assertEqual(DataSaveMode.DONT_SAVE_COMPUTE_ON_LOAD, EarlyBoundTests.AG_CH.data_save_mode)
        EarlyBoundTests.AG_CH.data_save_mode = DataSaveMode.SAVE_ACCESSES
        TestBase.logger.WriteLine6("\tThe new DataSaveMode is: {0}", EarlyBoundTests.AG_CH.data_save_mode)
        Assert.assertEqual(DataSaveMode.SAVE_ACCESSES, EarlyBoundTests.AG_CH.data_save_mode)
        with pytest.raises(Exception):
            EarlyBoundTests.AG_CH.data_save_mode = DataSaveMode.UNKNOWN

        # TimePeriodType
        TestBase.logger.WriteLine6("\tThe current TimePeriodType is: {0}", EarlyBoundTests.AG_CH.time_period_type)

        # SetTimePeriodType
        eType: "ChainTimePeriodType"

        # SetTimePeriodType
        for eType in Enum.GetValues(clr.TypeOf(ChainTimePeriodType)):
            if eType == ChainTimePeriodType.UNKNOWN:
                with pytest.raises(Exception):
                    EarlyBoundTests.AG_CH.set_time_period_type(eType)
                continue

            # SetTimePeriodType
            EarlyBoundTests.AG_CH.set_time_period_type(eType)
            TestBase.logger.WriteLine6("\tThe new TimePeriodType is: {0}", EarlyBoundTests.AG_CH.time_period_type)
            Assert.assertEqual(eType, EarlyBoundTests.AG_CH.time_period_type)

            # TimePeriod
            oBase: "IChainTimePeriod" = EarlyBoundTests.AG_CH.time_period
            Assert.assertIsNotNone(oBase)
            # Type
            TestBase.logger.WriteLine6("\t\tThe Type is: {0}", oBase.type)
            Assert.assertEqual(eType, oBase.type)
            if eType == ChainTimePeriodType.SPECIFIED_TIME_PERIOD:
                oUser: "ChainUserSpecifiedTimePeriod" = ChainUserSpecifiedTimePeriod(oBase)
                Assert.assertIsNotNone(oUser)
                # Set Time Interval
                oUser.time_interval.set_explicit_interval("2 Jan 2005 04:00:00.000", "2 Jan 2005 04:00:00.000")
                TestBase.logger.WriteLine6("\t\tThe current Start is: {0}", oUser.time_interval.find_start_time())
                TestBase.logger.WriteLine6("\t\tThe current Stop is: {0}", oUser.time_interval.find_stop_time())
                oUser.time_interval.set_explicit_interval("2 Jan 2005 04:00:00.000", "2 Jan 2005 14:00:00.000")
                TestBase.logger.WriteLine6("\t\tThe current Start is: {0}", oUser.time_interval.find_start_time())
                TestBase.logger.WriteLine6("\t\tThe current Stop is: {0}", oUser.time_interval.find_stop_time())
                Assert.assertEqual("2 Jan 2005 04:00:00.000", oUser.time_interval.find_start_time())
                Assert.assertEqual("2 Jan 2005 14:00:00.000", oUser.time_interval.find_stop_time())
                with pytest.raises(Exception):
                    oUser.time_interval.set_explicit_interval("15 Jul 1999 14:00:00.000", "11 Jul 1999 14:00:00.000")

        # AccessIntervalsFile
        TestBase.logger.WriteLine5(
            "\tThe current AccessIntervalsFile is: {0}", EarlyBoundTests.AG_CH.access_intervals_filename
        )
        # SetAccessIntervalsFile
        EarlyBoundTests.AG_CH.set_access_intervals_file("times.int")
        TestBase.logger.WriteLine5(
            "\tThe new AccessIntervalsFile is: {0}", EarlyBoundTests.AG_CH.access_intervals_filename
        )
        Assert.assertEqual("times.int", EarlyBoundTests.AG_CH.access_intervals_filename)
        with pytest.raises(Exception):
            EarlyBoundTests.AG_CH.set_access_intervals_file("")
        # ResetAccessIntervalsFile
        EarlyBoundTests.AG_CH.reset_access_intervals_file()
        TestBase.logger.WriteLine5(
            "\tThe new AccessIntervalsFile is: {0}", EarlyBoundTests.AG_CH.access_intervals_filename
        )
        Assert.assertEqual("", EarlyBoundTests.AG_CH.access_intervals_filename)

        # TimeConvergence
        TestBase.logger.WriteLine6("\tThe current TimeConvergence is: {0}", EarlyBoundTests.AG_CH.time_convergence)
        EarlyBoundTests.AG_CH.time_convergence = 0.2
        TestBase.logger.WriteLine6("\tThe new TimeConvergence is: {0}", EarlyBoundTests.AG_CH.time_convergence)
        Assert.assertEqual(0.2, EarlyBoundTests.AG_CH.time_convergence)
        with pytest.raises(Exception):
            EarlyBoundTests.AG_CH.time_convergence = -2.3

        # EnableLightTimeDelay
        TestBase.logger.WriteLine4(
            "\tThe current EnableLightTimeDelay is: {0}", EarlyBoundTests.AG_CH.enable_light_time_delay
        )
        EarlyBoundTests.AG_CH.enable_light_time_delay = False
        TestBase.logger.WriteLine4(
            "\tThe new EnableLightTimeDelay is: {0}", EarlyBoundTests.AG_CH.enable_light_time_delay
        )
        Assert.assertFalse(EarlyBoundTests.AG_CH.enable_light_time_delay)
        EarlyBoundTests.AG_CH.enable_light_time_delay = True
        TestBase.logger.WriteLine4(
            "\tThe new EnableLightTimeDelay is: {0}", EarlyBoundTests.AG_CH.enable_light_time_delay
        )
        Assert.assertTrue(EarlyBoundTests.AG_CH.enable_light_time_delay)

        # MaxTimeStep
        TestBase.logger.WriteLine6("\tThe current MaxTimeStep is: {0}", EarlyBoundTests.AG_CH.maximum_time_step)
        EarlyBoundTests.AG_CH.maximum_time_step = 10.11
        TestBase.logger.WriteLine6("\tThe new MaxTimeStep is: {0}", EarlyBoundTests.AG_CH.maximum_time_step)
        Assert.assertEqual(10.11, EarlyBoundTests.AG_CH.maximum_time_step)

        # DetectEventsBasedOnSamplesOnly
        TestBase.logger.WriteLine4(
            "\tThe current DetectEventsBasedOnSamplesOnly is: {0}",
            EarlyBoundTests.AG_CH.detect_events_based_on_samples_only,
        )
        EarlyBoundTests.AG_CH.detect_events_based_on_samples_only = False
        TestBase.logger.WriteLine4(
            "\tThe new DetectEventsBasedOnSamplesOnly is: {0}",
            EarlyBoundTests.AG_CH.detect_events_based_on_samples_only,
        )
        Assert.assertFalse(EarlyBoundTests.AG_CH.detect_events_based_on_samples_only)
        EarlyBoundTests.AG_CH.detect_events_based_on_samples_only = True
        TestBase.logger.WriteLine4(
            "\tThe new DetectEventsBasedOnSamplesOnly is: {0}",
            EarlyBoundTests.AG_CH.detect_events_based_on_samples_only,
        )
        Assert.assertTrue(EarlyBoundTests.AG_CH.detect_events_based_on_samples_only)

        # EventDetection
        oEDHelper = AccessEventDetectionHelper()
        oEDHelper.Run(EarlyBoundTests.AG_CH.event_detection, False)

        # Sampling
        oSHelper = AccessSamplingHelper()
        oSHelper.Run(EarlyBoundTests.AG_CH.sampling, False)

        # ConstConstraintsMode
        currentConstConstraintsMode: "ChainConstellationConstraintsMode" = EarlyBoundTests.AG_CH.const_constraints_mode
        TestBase.logger.WriteLine6(
            "\tThe current ConstConstraintsMode is: {0}", EarlyBoundTests.AG_CH.const_constraints_mode
        )
        EarlyBoundTests.AG_CH.const_constraints_mode = ChainConstellationConstraintsMode.OBJECTS
        TestBase.logger.WriteLine6(
            "\tThe new ConstConstraintsMode is: {0}", EarlyBoundTests.AG_CH.const_constraints_mode
        )
        Assert.assertEqual(ChainConstellationConstraintsMode.OBJECTS, EarlyBoundTests.AG_CH.const_constraints_mode)
        EarlyBoundTests.AG_CH.const_constraints_mode = ChainConstellationConstraintsMode.STRANDS
        TestBase.logger.WriteLine6(
            "\tThe new ConstConstraintsMode is: {0}", EarlyBoundTests.AG_CH.const_constraints_mode
        )
        Assert.assertEqual(ChainConstellationConstraintsMode.STRANDS, EarlyBoundTests.AG_CH.const_constraints_mode)
        with pytest.raises(Exception):
            EarlyBoundTests.AG_CH.const_constraints_mode = ChainConstellationConstraintsMode.UNKNOWN
        EarlyBoundTests.AG_CH.const_constraints_mode = currentConstConstraintsMode

        # AllowPlatformRevisiting
        initAllowPlatformRevisiting: bool = EarlyBoundTests.AG_CH.allow_platform_revisiting
        TestBase.logger.WriteLine4(
            "\tThe current AllowPlatformRevisiting is: {0}", EarlyBoundTests.AG_CH.allow_platform_revisiting
        )
        EarlyBoundTests.AG_CH.allow_platform_revisiting = False
        Assert.assertFalse(EarlyBoundTests.AG_CH.allow_platform_revisiting)
        TestBase.logger.WriteLine4(
            "\tThe new AllowPlatformRevisiting is: {0}", EarlyBoundTests.AG_CH.allow_platform_revisiting
        )
        EarlyBoundTests.AG_CH.allow_platform_revisiting = True
        Assert.assertTrue(EarlyBoundTests.AG_CH.allow_platform_revisiting)
        EarlyBoundTests.AG_CH.allow_platform_revisiting = initAllowPlatformRevisiting

        # AllowPlatformRevisiting and MaxNumSequentialPlatformLinks
        initLimitNumberSequentialPlatformLinks: bool = EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links
        TestBase.logger.WriteLine4(
            "\tThe current LimitNumberSequentialPlatformLinks is: {0}",
            EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links,
        )
        EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links = False
        Assert.assertFalse(EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links)
        TestBase.logger.WriteLine4(
            "\tThe new LimitNumberSequentialPlatformLinks is: {0}",
            EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links,
        )
        EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links = True
        Assert.assertTrue(EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links)

        # MaxNumSequentialPlatformLinks
        EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links = True
        initMaxNumSequentialPlatformLinks: int = EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links
        TestBase.logger.WriteLine3(
            "\tThe current MaxNumSequentialPlatformLinks is: {0}",
            EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links,
        )
        EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links = 10
        Assert.assertEqual(10, EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links)
        TestBase.logger.WriteLine3(
            "\tThe new MaxNumSequentialPlatformLinks is: {0}",
            EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links,
        )
        EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links = 11
        Assert.assertEqual(11, EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links)
        TestBase.logger.WriteLine3(
            "\tThe new MaxNumSequentialPlatformLinks is: {0}",
            EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links,
        )
        with pytest.raises(Exception):
            EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links = -2
        EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links = False
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links = 2

        # Restore AllowPlatformRevisiting and MaxNumSequentialPlatformLinks state
        EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links = True
        EarlyBoundTests.AG_CH.maximum_number_of_sequential_platform_links = initMaxNumSequentialPlatformLinks
        EarlyBoundTests.AG_CH.limit_number_of_sequential_platform_links = initLimitNumberSequentialPlatformLinks

        TestBase.logger.WriteLine("----- THE CHAIN ADVANCED TEST ----- END -----")

    # endregion

    # region AdvancedRoutingIndividualObjs
    @category("Basic Tests")
    def test_AdvancedRoutingIndividualObjs(self):
        TestBase.logger.WriteLine("----- THE CHAIN ADVANCED ROUTING USING INDIVIDUAL OBJECTS TEST ----- BEGIN -----")

        newChain: "Chain" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.CHAIN, "TestChain"), Chain
        )

        newChain.max_strand_depth = 2
        Assert.assertEqual(2, newChain.max_strand_depth)
        newChain.max_strand_depth = 50
        Assert.assertEqual(50, newChain.max_strand_depth)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            newChain.max_strand_depth = 1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            newChain.max_strand_depth = 51

        self.Test_IAgChConnectionCollection(newChain.connections)

        # Test optimal strands using OptimalStrandOpts interface (deprecated for StrandAnalysisOpts)
        newChain.strand_analysis_opts.compute = True
        newChain.strand_analysis_opts.compute_type = ChainStrandAnalysisComputeType.OPT_STRANDS
        newChain.strand_analysis_opts.compute = False
        self.Test_IAgChOptimalStrandOptsBWC(newChain.optimal_strand_opts)

        # Test optimal strands using strand analysis interface
        self.Test_IAgChStrandAnalyticsOpts(newChain.strand_analysis_opts, True)

        # Test network throughput using new strand analysis interface
        self.Test_IAgChStrandAnalyticsOpts(newChain.strand_analysis_opts, False)

        # Setup chain
        place1: "ISTKObject" = TestBase.Application.current_scenario.children["Place1"]
        place1Xmtr1: "ISTKObject" = place1.children["Transmitter1"]

        place2: "ISTKObject" = TestBase.Application.current_scenario.children["Place2"]
        place2Rcvr2: "ISTKObject" = place2.children["Receiver1"]

        satellite2: "ISTKObject" = TestBase.Application.current_scenario.children["Satellite2"]
        satellite2Xmtr2: "ISTKObject" = satellite2.children["Transmitter2"]
        satellite2Receiver2: "ISTKObject" = satellite2.children["Receiver2"]

        satellite3: "ISTKObject" = TestBase.Application.current_scenario.children["Satellite3"]
        satellite3Xmtr3: "ISTKObject" = satellite3.children["Transmitter3"]
        satellite3Receiver3: "ISTKObject" = satellite3.children["Receiver3"]

        satellite4: "ISTKObject" = TestBase.Application.current_scenario.children["Satellite4"]
        satellite4Xmtr4: "ISTKObject" = satellite4.children["Transmitter4"]
        satellite4Receiver4: "ISTKObject" = satellite4.children["Receiver4"]

        newChain.start_object = place1Xmtr1
        Assert.assertEqual("Transmitter1", newChain.start_object.instance_name)
        newChain.end_object = place2Rcvr2
        Assert.assertEqual("Receiver1", newChain.end_object.instance_name)

        # Uplink connections
        newChain.connections.add(place1Xmtr1, satellite2Receiver2, 0, 1)
        newChain.connections.add(place1Xmtr1, satellite3Receiver3, 0, 1)
        newChain.connections.add(place1Xmtr1, satellite4Receiver4, 0, 1)

        # Internal connections from each satellite's receiver to its transmitter
        newChain.connections.add(satellite2Receiver2, satellite2Xmtr2, 0, 1)
        newChain.connections.add(satellite3Receiver3, satellite3Xmtr3, 0, 1)
        newChain.connections.add(satellite4Receiver4, satellite4Xmtr4, 0, 1)

        # Downlink connections
        newChain.connections.add(satellite2Xmtr2, place2Rcvr2, 0, 1)
        newChain.connections.add(satellite3Xmtr3, place2Rcvr2, 0, 1)
        newChain.connections.add(satellite4Xmtr4, place2Rcvr2, 0, 1)
        with pytest.raises(Exception):
            newChain.connections.add(satellite4Xmtr4, place2Rcvr2, 0, 1)
        newChain.compute_access()

        # Make sure number of strands should be 3
        newChainObj: "ISTKObject" = clr.CastAs(newChain, ISTKObject)
        dpInfo: "DataProviderFixed" = clr.CastAs(newChainObj.data_providers["Strand Names"], DataProviderFixed)
        resInfo: "DataProviderResult" = dpInfo.execute()
        Assert.assertEqual(2, resInfo.data_sets.count)
        Assert.assertEqual(1, Array.Length(resInfo.data_sets[0].get_values()))
        Assert.assertEqual(3, Array.Length(resInfo.data_sets[1].get_values()))

        newChain.clear_access()
        resInfo = dpInfo.execute()
        Assert.assertEqual(2, resInfo.data_sets.count)
        Assert.assertAlmostEqual(1, Array.Length(resInfo.data_sets[0].get_values()), delta=1)
        Assert.assertEqual(1, Array.Length(resInfo.data_sets[1].get_values()))

        # Optimal Strands

        # Optimal Strands Compute
        TestBase.logger.WriteLine4(
            "\tThe current value of OptimalStrandOpts.Compute is: {0}", newChain.strand_analysis_opts.compute
        )
        newChain.strand_analysis_opts.compute = not newChain.strand_analysis_opts.compute
        TestBase.logger.WriteLine4(
            "\tThe new value of StrandAnalysisOpts.Compute is: {0}", newChain.strand_analysis_opts.compute
        )
        newChain.strand_analysis_opts.compute = True
        newChain.strand_analysis_opts.compute_type = ChainStrandAnalysisComputeType.OPT_STRANDS
        Assert.assertTrue(newChain.strand_analysis_opts.compute)

        # Optimal Strands IncludeAccessEdgeTimesInSamples
        TestBase.logger.WriteLine4(
            "\tThe current value of StrandAnalysisOpts.IncludeAccessEdgeTimesInSamples is: {0}",
            newChain.strand_analysis_opts.include_access_edge_times_in_samples,
        )
        newChain.strand_analysis_opts.include_access_edge_times_in_samples = (
            not newChain.strand_analysis_opts.include_access_edge_times_in_samples
        )
        TestBase.logger.WriteLine4(
            "\tThe new value of StrandAnalysisOpts.IncludeAccessEdgeTimesInSamples is: {0}",
            newChain.strand_analysis_opts.include_access_edge_times_in_samples,
        )
        newChain.strand_analysis_opts.include_access_edge_times_in_samples = True
        Assert.assertTrue(newChain.strand_analysis_opts.include_access_edge_times_in_samples)

        # Optimal Strands SamplingTimeStep
        TestBase.logger.WriteLine6(
            "\tThe current value of StrandAnalysisOpts.SamplingTimeStep is: {0}",
            newChain.strand_analysis_opts.sampling_time_step,
        )
        newChain.strand_analysis_opts.sampling_time_step = 60.0
        Assert.assertAlmostEqual(newChain.strand_analysis_opts.sampling_time_step, 60.0, delta=0.001)
        TestBase.logger.WriteLine6(
            "\tThe new value of StrandAnalysisOpts.SamplingTimeStep is: {0}",
            newChain.strand_analysis_opts.sampling_time_step,
        )

        # Optimal Strands NumStrandsToStore
        TestBase.logger.WriteLine3(
            "\tThe current value of StrandAnalysisOpts.NumStrandsToStore is: {0}",
            newChain.strand_analysis_opts.num_strands_to_store,
        )
        newChain.strand_analysis_opts.num_strands_to_store = 2
        Assert.assertEqual(newChain.strand_analysis_opts.num_strands_to_store, 2)
        TestBase.logger.WriteLine3(
            "\tThe new value of StrandAnalysisOpts.NumStrandsToStore is: {0}",
            newChain.strand_analysis_opts.num_strands_to_store,
        )

        # Optimal Strands StrandComparisonType
        newChain.strand_analysis_opts.strand_comparison_type = (
            ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MAX
        )
        Assert.assertEqual(
            ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MAX,
            newChain.strand_analysis_opts.strand_comparison_type,
        )
        newChain.strand_analysis_opts.strand_comparison_type = (
            ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MIN
        )
        Assert.assertEqual(
            ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MIN,
            newChain.strand_analysis_opts.strand_comparison_type,
        )

        # Optimal Strands Type
        newChain.strand_analysis_opts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DISTANCE
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DISTANCE, newChain.strand_analysis_opts.type)
        newChain.strand_analysis_opts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DURATION
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DURATION, newChain.strand_analysis_opts.type)
        newChain.strand_analysis_opts.type = ChainOptimalStrandMetricType.STRAND_METRIC_PROCESSING_DELAY
        Assert.assertEqual(
            ChainOptimalStrandMetricType.STRAND_METRIC_PROCESSING_DELAY, newChain.strand_analysis_opts.type
        )
        newChain.strand_analysis_opts.type = ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR
        Assert.assertEqual(
            ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR, newChain.strand_analysis_opts.type
        )
        newChain.strand_analysis_opts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DATA_RATE
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DATA_RATE, newChain.strand_analysis_opts.type)

        # Optimal Strands Calculation Scalar Name Type
        newChain.strand_analysis_opts.type = ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR
        Assert.assertEqual(
            ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR, newChain.strand_analysis_opts.type
        )
        newChain.strand_analysis_opts.calc_scalar_type = (
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
        )
        Assert.assertEqual(
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME,
            newChain.strand_analysis_opts.calc_scalar_type,
        )
        newChain.strand_analysis_opts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        Assert.assertEqual("From-To-AER(Body).Cartesian.Magnitude", newChain.strand_analysis_opts.calc_scalar_name)

        # Optimal Strands LinkComparisonType, testing against distance Calculation Scalar Name
        # (only settable for StrandAnalysisOpts.Type = ChainOptimalStrandMetricType.eChOptStrandMetricCalcuationScalar
        newChain.strand_analysis_opts.link_comparison_type = (
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MAX
        )
        Assert.assertEqual(
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MAX,
            newChain.strand_analysis_opts.link_comparison_type,
        )
        newChain.strand_analysis_opts.link_comparison_type = (
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN
        )
        Assert.assertEqual(
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN,
            newChain.strand_analysis_opts.link_comparison_type,
        )

        # Optimal Strands Calculation Scalar Name Type
        newChain.strand_analysis_opts.type = ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR
        Assert.assertEqual(
            ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR, newChain.strand_analysis_opts.type
        )
        newChain.strand_analysis_opts.calc_scalar_type = (
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_FILE
        )
        Assert.assertEqual(
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_FILE,
            newChain.strand_analysis_opts.calc_scalar_type,
        )
        newChain.strand_analysis_opts.calc_scalar_file_name = "My_CS.awb"
        Assert.assertEqual("My_CS.awb", newChain.strand_analysis_opts.calc_scalar_file_name)

        TestBase.Application.current_scenario.children.unload(STKObjectType.CHAIN, "TestChain")

        TestBase.logger.WriteLine("----- THE CHAIN ADVANCED ROUTING USING INDIVIDUAL OBJECTS TEST ----- END -----")

    # endregion

    # region AdvancedRoutingSatCollection
    @category("Basic Tests")
    def test_AdvancedRoutingSatCollection(self):
        TestBase.logger.WriteLine("----- THE CHAIN ADVANCED ROUTING USING SATELLITE COLLECTION TEST ----- BEGIN -----")

        newChain: "Chain" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.CHAIN, "TestChain"), Chain
        )

        # turn off auto-recompute to set up connections
        newChain.recompute_automatically = False

        # Get objects to set up connections
        place1: "ISTKObject" = TestBase.Application.current_scenario.children["Place1"]
        place1Xmtr1: "ISTKObject" = place1.children["Transmitter1"]

        place2: "ISTKObject" = TestBase.Application.current_scenario.children["Place2"]
        place2Rcvr2: "ISTKObject" = place2.children["Receiver1"]

        satelliteCollection1: "ISTKObject" = TestBase.Application.current_scenario.children["SatelliteCollection1"]
        allRcvrsSubset: "ISTKObject" = satelliteCollection1.children["AllReceivers"]
        allXmtrsSubset: "ISTKObject" = satelliteCollection1.children["AllTransmitters"]

        newChain.connections.clear()

        # set up connections
        newChain.start_object = place1Xmtr1
        newChain.end_object = place2Rcvr2

        # Uplink connections
        newChain.connections.add(place1Xmtr1, allRcvrsSubset, 0, 1)

        # Internal connections from each satellite's receiver to its transmitter
        newChain.connections.add(allRcvrsSubset, allXmtrsSubset, 0, 1)
        newChain.connections.add(allXmtrsSubset, allRcvrsSubset, 0, 1)

        # Downlink connections
        newChain.connections.add(allXmtrsSubset, place2Rcvr2, 0, 1)

        Assert.assertEqual(newChain.connections.count, 4)

        newChain.compute_access()

        # Computed strands allowing for receivers on sat collection to talk to transmitters
        # on a different platform, not reality.
        newChainObj: "ISTKObject" = clr.CastAs(newChain, ISTKObject)
        dpInfo: "DataProviderFixed" = clr.CastAs(newChainObj.data_providers["Strand Names"], DataProviderFixed)
        resInfo: "DataProviderResult" = dpInfo.execute()
        Assert.assertEqual(resInfo.data_sets.count, 2)
        Assert.assertEqual(Array.Length(resInfo.data_sets[0].get_values()), 1)
        Assert.assertEqual(Array.Length(resInfo.data_sets[1].get_values()), 60)

        newChain.connections.remove(allRcvrsSubset, allXmtrsSubset)
        Assert.assertEqual(newChain.connections.count, 3)

        newChain.connections.clear()
        Assert.assertEqual(newChain.connections.count, 0)

        # set up connections with multiple hops
        newChain.connections.add(place1Xmtr1, allRcvrsSubset, 0, 1)
        newChain.connections.add(allRcvrsSubset, allXmtrsSubset, 0, 2)
        newChain.connections.add(allXmtrsSubset, allRcvrsSubset, 0, 2)
        newChain.connections.add(allXmtrsSubset, place2Rcvr2, 0, 1)
        newChain.compute_access()

        resInfo = dpInfo.execute()
        Assert.assertEqual(resInfo.data_sets.count, 2)
        Assert.assertEqual(Array.Length(resInfo.data_sets[0].get_values()), 1)
        Assert.assertEqual(Array.Length(resInfo.data_sets[1].get_values()), 2077)

        # Set platform restrictions for the two multihop links
        # Remove and re-add them
        newChain.connections.remove(allRcvrsSubset, allXmtrsSubset)
        newChain.connections.remove(allXmtrsSubset, allRcvrsSubset)

        Assert.assertEqual(newChain.connections.count, 2)

        newChain.connections.add_with_parent_restriction(
            allRcvrsSubset, allXmtrsSubset, 0, 2, ChainParentPlatformRestriction.SAME
        )
        newChain.connections.add_with_parent_restriction(
            allXmtrsSubset, allRcvrsSubset, 0, 2, ChainParentPlatformRestriction.DIFFERENT
        )
        newChain.compute_access()

        resInfo = dpInfo.execute()
        Assert.assertEqual(resInfo.data_sets.count, 2)
        Assert.assertEqual(Array.Length(resInfo.data_sets[0].get_values()), 1)
        Assert.assertEqual(Array.Length(resInfo.data_sets[1].get_values()), 60)

        # // Set platform restriction through item interface
        Assert.assertEqual(
            ChainParentPlatformRestriction.SAME,
            newChain.connections.item_by_from_to_objects(allRcvrsSubset, allXmtrsSubset).parent_platform_restriction,
        )
        Assert.assertEqual(
            ChainParentPlatformRestriction.DIFFERENT,
            newChain.connections.item_by_from_to_objects(allXmtrsSubset, allRcvrsSubset).parent_platform_restriction,
        )
        Assert.assertEqual(
            ChainParentPlatformRestriction.NONE,
            newChain.connections.item_by_from_to_objects(place1Xmtr1, allRcvrsSubset).parent_platform_restriction,
        )
        Assert.assertEqual(
            ChainParentPlatformRestriction.NONE,
            newChain.connections.item_by_from_to_objects(allXmtrsSubset, place2Rcvr2).parent_platform_restriction,
        )

        newChain.connections.item_by_from_to_objects(allRcvrsSubset, allXmtrsSubset).parent_platform_restriction = (
            ChainParentPlatformRestriction.NONE
        )
        newChain.connections.item_by_from_to_objects(allXmtrsSubset, allRcvrsSubset).parent_platform_restriction = (
            ChainParentPlatformRestriction.NONE
        )
        newChain.compute_access()

        resInfo = dpInfo.execute()
        Assert.assertEqual(resInfo.data_sets.count, 2)
        Assert.assertEqual(Array.Length(resInfo.data_sets[0].get_values()), 1)
        Assert.assertEqual(Array.Length(resInfo.data_sets[1].get_values()), 2077)

        newChain.connections.item_by_from_to_objects(allRcvrsSubset, allXmtrsSubset).parent_platform_restriction = (
            ChainParentPlatformRestriction.SAME
        )
        newChain.connections.item_by_from_to_objects(allXmtrsSubset, allRcvrsSubset).parent_platform_restriction = (
            ChainParentPlatformRestriction.DIFFERENT
        )
        newChain.compute_access()

        resInfo = dpInfo.execute()
        Assert.assertEqual(resInfo.data_sets.count, 2)
        Assert.assertEqual(Array.Length(resInfo.data_sets[0].get_values()), 1)
        Assert.assertEqual(Array.Length(resInfo.data_sets[1].get_values()), 60)

        # // enumerator
        index: int = 0
        connection: "ChainConnection"
        for connection in newChain.connections:
            Assert.assertEqual(connection.from_object.path, newChain.connections[index].from_object.path)
            Assert.assertEqual(connection.to_object.path, newChain.connections[index].to_object.path)
            Assert.assertEqual(connection.min_num_uses, newChain.connections[index].min_num_uses)
            Assert.assertEqual(connection.max_num_uses, newChain.connections[index].max_num_uses)
            index += 1

        # // Remove At
        newChain.connections.remove_at(2)
        index = 0
        connection: "ChainConnection"
        for connection in newChain.connections:
            Assert.assertEqual(connection.from_object.path, newChain.connections[index].from_object.path)
            Assert.assertEqual(connection.to_object.path, newChain.connections[index].to_object.path)
            Assert.assertEqual(connection.min_num_uses, newChain.connections[index].min_num_uses)
            Assert.assertEqual(connection.max_num_uses, newChain.connections[index].max_num_uses)
            index += 1

        newChain.connections.remove_at(0)
        index = 0
        connection: "ChainConnection"
        for connection in newChain.connections:
            Assert.assertEqual(connection.from_object.path, newChain.connections[index].from_object.path)
            Assert.assertEqual(connection.to_object.path, newChain.connections[index].to_object.path)
            Assert.assertEqual(connection.min_num_uses, newChain.connections[index].min_num_uses)
            Assert.assertEqual(connection.max_num_uses, newChain.connections[index].max_num_uses)
            index += 1

        # // Normal remove
        newChain.connections.remove(allXmtrsSubset, allRcvrsSubset)

        # Done, unload temp chain object
        TestBase.Application.current_scenario.children.unload(STKObjectType.CHAIN, "TestChain")

        TestBase.logger.WriteLine("----- THE CHAIN ADVANCED ROUTING USING SATELLITE COLLECTION TEST ----- END -----")

    # endregion

    # region Test_IAgChConnectionCollection
    def Test_IAgChConnectionCollection(self, connColl: "ChainConnectionCollection"):
        Assert.assertEqual(0, connColl.count)

        place1: "ISTKObject" = TestBase.Application.current_scenario.children["Place1"]
        place1Xmtr1: "ISTKObject" = place1.children["Transmitter1"]

        place2: "ISTKObject" = TestBase.Application.current_scenario.children["Place2"]
        place2Rcvr2: "ISTKObject" = place2.children["Receiver1"]

        satellite2: "ISTKObject" = TestBase.Application.current_scenario.children["Satellite2"]
        satellite2Xmtr2: "ISTKObject" = satellite2.children["Transmitter2"]
        satellite2Receiver2: "ISTKObject" = satellite2.children["Receiver2"]

        satellite3: "ISTKObject" = TestBase.Application.current_scenario.children["Satellite3"]
        satellite3Xmtr3: "ISTKObject" = satellite3.children["Transmitter3"]
        satellite3Receiver3: "ISTKObject" = satellite3.children["Receiver3"]

        satellite4: "ISTKObject" = TestBase.Application.current_scenario.children["Satellite4"]
        satellite4Xmtr4: "ISTKObject" = satellite4.children["Transmitter4"]
        satellite4Receiver4: "ISTKObject" = satellite4.children["Receiver4"]

        chConn: "ChainConnection" = connColl.add(place1Xmtr1, satellite2Receiver2, 0, 1)
        self.Test_IAgChConnection(chConn)
        connColl.remove(place1Xmtr1, satellite2Receiver2)
        Assert.assertEqual(0, connColl.count)

        connColl.add(place1Xmtr1, satellite2Receiver2, 0, 1)
        connColl.add(place1Xmtr1, satellite3Receiver3, 0, 1)
        connColl.add(place1Xmtr1, satellite4Receiver4, 0, 1)
        with pytest.raises(Exception, match=RegexSubstringMatch("already exists")):
            connColl.add(place1Xmtr1, satellite2Receiver2, 0, 1)
        Assert.assertEqual(3, connColl.count)

        Assert.assertEqual("Receiver2", connColl[0].to_object.instance_name)
        Assert.assertEqual("Receiver3", connColl[1].to_object.instance_name)
        Assert.assertEqual("Receiver4", connColl[2].to_object.instance_name)

        count: int = 0
        chConnection: "ChainConnection"
        for chConnection in connColl:
            count += 1
            Assert.assertTrue(("Receiver" in chConnection.to_object.instance_name))

        Assert.assertEqual(3, count)

        chConnX: "ChainConnection" = connColl.item_by_from_to_objects(place1Xmtr1, satellite3Receiver3)
        Assert.assertEqual("Receiver3", chConnX.to_object.instance_name)

        with pytest.raises(Exception, match=RegexSubstringMatch("not found")):
            connColl.item_by_from_to_objects(place1Xmtr1, place1Xmtr1)

        connColl.remove_at(1)
        Assert.assertEqual(2, connColl.count)
        Assert.assertEqual("Receiver2", connColl[0].to_object.instance_name)
        Assert.assertEqual("Receiver4", connColl[1].to_object.instance_name)
        with pytest.raises(Exception, match=RegexSubstringMatch("out of range")):
            connColl.remove_at(3)

        connColl.remove(place1Xmtr1, satellite2Receiver2)
        Assert.assertEqual(1, connColl.count)
        Assert.assertEqual("Receiver4", connColl[0].to_object.instance_name)
        with pytest.raises(Exception, match=RegexSubstringMatch("not found")):
            connColl.remove(place1Xmtr1, satellite3Receiver3)

        with pytest.raises(Exception, match=RegexSubstringMatch("Subset or Constellation")):
            connColl.add_with_parent_restriction(
                place1Xmtr1, satellite2Receiver2, 0, 2, ChainParentPlatformRestriction.SAME
            )

        connColl.clear()
        Assert.assertEqual(0, connColl.count)

    # endregion

    # region Test_IAgChConnection
    def Test_IAgChConnection(self, chConn: "ChainConnection"):
        # Initial State
        Assert.assertEqual("Transmitter1", chConn.from_object.instance_name)
        Assert.assertEqual("Receiver2", chConn.to_object.instance_name)
        Assert.assertEqual(0, chConn.min_num_uses)
        Assert.assertEqual(1, chConn.max_num_uses)
        Assert.assertEqual(ChainParentPlatformRestriction.NONE, chConn.parent_platform_restriction)

        # Make changes
        chConn.from_object = TestBase.Application.current_scenario.children["Satellite2"].children["Transmitter2"]
        Assert.assertEqual("Transmitter2", chConn.from_object.instance_name)
        chConn.to_object = TestBase.Application.current_scenario.children["Satellite3"].children["Receiver3"]
        Assert.assertEqual("Receiver3", chConn.to_object.instance_name)
        chConn.min_num_uses = 2
        Assert.assertEqual(2, chConn.min_num_uses)
        chConn.max_num_uses = 3
        Assert.assertEqual(3, chConn.max_num_uses)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            chConn.parent_platform_restriction = ChainParentPlatformRestriction.SAME

        # Restore to initial
        chConn.from_object = TestBase.Application.current_scenario.children["Place1"].children["Transmitter1"]
        chConn.to_object = TestBase.Application.current_scenario.children["Satellite2"].children["Receiver2"]
        chConn.min_num_uses = 0
        chConn.max_num_uses = 1

    # endregion

    # region Test_IAgChOptimalStrandOptsBWC
    def Test_IAgChOptimalStrandOptsBWC(self, optStrandOpts: "ChainOptimalStrandOpts"):
        optStrandOpts.compute = False
        Assert.assertFalse(optStrandOpts.compute)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_PROCESSING_DELAY
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_SUM
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.strand_comparison_type = ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MIN
        with pytest.raises(Exception, match=RegexSubstringMatch("read only")):
            optStrandOpts.sampling_time_step = 0.001
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.include_access_edge_times_in_samples = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.num_strands_to_store = 1

        optStrandOpts.compute = True
        Assert.assertTrue(optStrandOpts.compute)
        with pytest.raises(Exception, match=RegexSubstringMatch("One or more arguments are invalid.")):
            optStrandOpts.type = ChainOptimalStrandMetricType.UNKNOWN

        optStrandOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DISTANCE
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DISTANCE, optStrandOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN

        optStrandOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DURATION
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DURATION, optStrandOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN

        optStrandOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_PROCESSING_DELAY
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_PROCESSING_DELAY, optStrandOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN

        optStrandOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DATA_RATE
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DATA_RATE, optStrandOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN

        optStrandOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR, optStrandOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("One or more arguments are invalid.")):
            optStrandOpts.calc_scalar_type = ChainOptimalStrandCalculationScalarMetricType.UNKNOWN
        optStrandOpts.calc_scalar_type = (
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
        )
        Assert.assertEqual(
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME,
            optStrandOpts.calc_scalar_type,
        )

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_file_name = "My_CS.awb"

        optStrandOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        Assert.assertEqual("From-To-AER(Body).Cartesian.Magnitude", optStrandOpts.calc_scalar_name)

        optStrandOpts.calc_scalar_type = (
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_FILE
        )
        Assert.assertEqual(
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_FILE,
            optStrandOpts.calc_scalar_type,
        )

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            optStrandOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"

        with pytest.raises(Exception, match=RegexSubstringMatch("does not exist")):
            optStrandOpts.calc_scalar_file_name = "Bogus"
        optStrandOpts.calc_scalar_file_name = "My_CS.awb"
        Assert.assertEqual("My_CS.awb", optStrandOpts.calc_scalar_file_name)

        with pytest.raises(Exception, match=RegexSubstringMatch("One or more arguments are invalid.")):
            optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.UNKNOWN

        optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN
        Assert.assertEqual(
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN, optStrandOpts.link_comparison_type
        )
        optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MAX
        Assert.assertEqual(
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MAX, optStrandOpts.link_comparison_type
        )
        optStrandOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_SUM
        Assert.assertEqual(
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_SUM, optStrandOpts.link_comparison_type
        )

        optStrandOpts.strand_comparison_type = ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MIN
        Assert.assertEqual(
            ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MIN, optStrandOpts.strand_comparison_type
        )
        optStrandOpts.strand_comparison_type = ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MAX
        Assert.assertEqual(
            ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MAX, optStrandOpts.strand_comparison_type
        )

        optStrandOpts.sampling_time_step = 0.001
        Assert.assertEqual(0.001, optStrandOpts.sampling_time_step)
        optStrandOpts.sampling_time_step = 10000000000
        Assert.assertEqual(10000000000, optStrandOpts.sampling_time_step)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            optStrandOpts.sampling_time_step = 0
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            optStrandOpts.sampling_time_step = 100000000000

        optStrandOpts.include_access_edge_times_in_samples = False
        Assert.assertFalse(optStrandOpts.include_access_edge_times_in_samples)
        optStrandOpts.include_access_edge_times_in_samples = True
        Assert.assertTrue(optStrandOpts.include_access_edge_times_in_samples)

        optStrandOpts.num_strands_to_store = 1
        Assert.assertEqual(1, optStrandOpts.num_strands_to_store)
        optStrandOpts.num_strands_to_store = 100
        Assert.assertEqual(100, optStrandOpts.num_strands_to_store)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            optStrandOpts.num_strands_to_store = 0
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            optStrandOpts.num_strands_to_store = 10001

    # endregion

    # region Test_IAgChStrandAnalyticsOpts
    def Test_IAgChStrandAnalyticsOpts(self, strandAnalyticsOpts: "ChainStrandAnalysisOpts", testOptStrands: bool):
        # Test optimal strands option of strand analysis
        strandAnalyticsOpts.compute = True
        if testOptStrands:
            strandAnalyticsOpts.compute_type = ChainStrandAnalysisComputeType.OPT_STRANDS

        else:
            strandAnalyticsOpts.compute_type = ChainStrandAnalysisComputeType.NETWORK_THROUGHPUT

        strandAnalyticsOpts.compute = False
        Assert.assertFalse(strandAnalyticsOpts.compute)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_PROCESSING_DELAY
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.network_throughput_type = ChainNetworkThroughputType.BEST_STRANDS
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_SUM
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.strand_comparison_type = ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MIN
        with pytest.raises(Exception, match=RegexSubstringMatch("read only")):
            strandAnalyticsOpts.sampling_time_step = 0.001
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.include_access_edge_times_in_samples = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.num_strands_to_store = 1

        strandAnalyticsOpts.compute = True
        Assert.assertTrue(strandAnalyticsOpts.compute)
        with pytest.raises(Exception, match=RegexSubstringMatch("One or more arguments are invalid.")):
            strandAnalyticsOpts.type = ChainOptimalStrandMetricType.UNKNOWN

        strandAnalyticsOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DISTANCE
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DISTANCE, strandAnalyticsOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN

        strandAnalyticsOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DURATION
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DURATION, strandAnalyticsOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN

        strandAnalyticsOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_PROCESSING_DELAY
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_PROCESSING_DELAY, strandAnalyticsOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN

        strandAnalyticsOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_DATA_RATE
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_DATA_RATE, strandAnalyticsOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_type = (
                ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
            )
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_file_name = "My_CS.awb"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN

        strandAnalyticsOpts.type = ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR
        Assert.assertEqual(ChainOptimalStrandMetricType.STRAND_METRIC_CALCULATION_SCALAR, strandAnalyticsOpts.type)
        with pytest.raises(Exception, match=RegexSubstringMatch("One or more arguments are invalid.")):
            strandAnalyticsOpts.calc_scalar_type = ChainOptimalStrandCalculationScalarMetricType.UNKNOWN

        strandAnalyticsOpts.calc_scalar_type = (
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME
        )
        Assert.assertEqual(
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_NAME,
            strandAnalyticsOpts.calc_scalar_type,
        )

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_file_name = "My_CS.awb"

        strandAnalyticsOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"
        Assert.assertEqual("From-To-AER(Body).Cartesian.Magnitude", strandAnalyticsOpts.calc_scalar_name)

        strandAnalyticsOpts.calc_scalar_type = (
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_FILE
        )
        Assert.assertEqual(
            ChainOptimalStrandCalculationScalarMetricType.STRAND_CALCULATION_SCALAR_METRIC_FILE,
            strandAnalyticsOpts.calc_scalar_type,
        )

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            strandAnalyticsOpts.calc_scalar_name = "From-To-AER(Body).Cartesian.Magnitude"

        with pytest.raises(Exception, match=RegexSubstringMatch("does not exist")):
            strandAnalyticsOpts.calc_scalar_file_name = "Bogus"
        strandAnalyticsOpts.calc_scalar_file_name = "My_CS.awb"
        Assert.assertEqual("My_CS.awb", strandAnalyticsOpts.calc_scalar_file_name)

        with pytest.raises(Exception, match=RegexSubstringMatch("One or more arguments are invalid.")):
            strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.UNKNOWN

        strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN
        Assert.assertEqual(
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MIN, strandAnalyticsOpts.link_comparison_type
        )
        strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MAX
        Assert.assertEqual(
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_MAX, strandAnalyticsOpts.link_comparison_type
        )
        strandAnalyticsOpts.link_comparison_type = ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_SUM
        Assert.assertEqual(
            ChainOptimalStrandLinkCompareType.STRAND_LINK_COMPARE_TYPE_SUM, strandAnalyticsOpts.link_comparison_type
        )

        strandAnalyticsOpts.strand_comparison_type = ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MIN
        Assert.assertEqual(
            ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MIN, strandAnalyticsOpts.strand_comparison_type
        )
        strandAnalyticsOpts.strand_comparison_type = ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MAX
        Assert.assertEqual(
            ChainOptimalStrandCompareStrandsType.STRAND_COMPARE_TYPE_MAX, strandAnalyticsOpts.strand_comparison_type
        )

        strandAnalyticsOpts.sampling_time_step = 0.001
        Assert.assertEqual(0.001, strandAnalyticsOpts.sampling_time_step)
        strandAnalyticsOpts.sampling_time_step = 10000000000
        Assert.assertEqual(10000000000, strandAnalyticsOpts.sampling_time_step)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            strandAnalyticsOpts.sampling_time_step = 0
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            strandAnalyticsOpts.sampling_time_step = 100000000000

        strandAnalyticsOpts.include_access_edge_times_in_samples = False
        Assert.assertFalse(strandAnalyticsOpts.include_access_edge_times_in_samples)
        strandAnalyticsOpts.include_access_edge_times_in_samples = True
        Assert.assertTrue(strandAnalyticsOpts.include_access_edge_times_in_samples)
        if testOptStrands:
            strandAnalyticsOpts.num_strands_to_store = 1
            Assert.assertEqual(1, strandAnalyticsOpts.num_strands_to_store)
            strandAnalyticsOpts.num_strands_to_store = 100
            Assert.assertEqual(100, strandAnalyticsOpts.num_strands_to_store)
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                strandAnalyticsOpts.num_strands_to_store = 0
            with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
                strandAnalyticsOpts.num_strands_to_store = 10001

            with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
                strandAnalyticsOpts.network_throughput_type = ChainNetworkThroughputType.BEST_STRANDS

        else:
            with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
                strandAnalyticsOpts.num_strands_to_store = 1

            strandAnalyticsOpts.network_throughput_type = ChainNetworkThroughputType.BEST_STRANDS
            Assert.assertEqual(ChainNetworkThroughputType.BEST_STRANDS, strandAnalyticsOpts.network_throughput_type)
            strandAnalyticsOpts.network_throughput_type = ChainNetworkThroughputType.MAX_TOTAL_THROUGHPUT
            Assert.assertEqual(
                ChainNetworkThroughputType.MAX_TOTAL_THROUGHPUT, strandAnalyticsOpts.network_throughput_type
            )

            with pytest.raises(Exception, match=RegexSubstringMatch("One or more arguments are invalid.")):
                strandAnalyticsOpts.network_throughput_type = ChainNetworkThroughputType.UNKNOWN

    # endregion

    # region Graphics
    @category("Graphics Tests")
    def test_Graphics(self):
        TestBase.logger.WriteLine("----- THE CHAIN GRAPHICS TEST ----- BEGIN -----")
        # Global
        EarlyBoundTests.AG_CH.graphics.show_graphics = False
        Assert.assertFalse(EarlyBoundTests.AG_CH.graphics.show_graphics)
        EarlyBoundTests.AG_CH.graphics.show_graphics = True
        Assert.assertTrue(EarlyBoundTests.AG_CH.graphics.show_graphics)
        EarlyBoundTests.AG_CH.graphics.show_graphics_2d = False
        Assert.assertFalse(EarlyBoundTests.AG_CH.graphics.show_graphics_2d)
        EarlyBoundTests.AG_CH.graphics.show_graphics_2d = True
        Assert.assertTrue(EarlyBoundTests.AG_CH.graphics.show_graphics_2d)
        # Static
        oStatic: "ChainGraphics2DStatic" = EarlyBoundTests.AG_CH.graphics.static
        Assert.assertIsNotNone(oStatic)
        # IsVisible (false)
        TestBase.logger.WriteLine4("\tThe current IsVisible is: {0}", oStatic.show_graphics)
        oStatic.show_graphics = False
        TestBase.logger.WriteLine4("\tThe new IsVisible is: {0}", oStatic.show_graphics)
        Assert.assertFalse(oStatic.show_graphics)
        with pytest.raises(Exception):
            oStatic.color = Colors.from_argb(1122867)
        with pytest.raises(Exception):
            oStatic.line_width = LineWidth.WIDTH4
        # IsVisible (true)
        oStatic.show_graphics = True
        TestBase.logger.WriteLine4("\tThe new IsVisible is: {0}", oStatic.show_graphics)
        Assert.assertTrue(oStatic.show_graphics)
        # Color
        TestBase.logger.WriteLine6("\tThe current Color is: 0x{0:X}", oStatic.color)
        oStatic.color = Colors.from_argb(11189196)
        TestBase.logger.WriteLine6("\tThe new Color is: 0x{0:X}", oStatic.color)
        AssertEx.AreEqual(Colors.from_argb(11189196), oStatic.color)

        # LineWidth
        TestBase.logger.WriteLine6("\tThe current LineWidth is: {0}", oStatic.line_width)
        oStatic.line_width = LineWidth.WIDTH3
        TestBase.logger.WriteLine6("\tThe new LineWidth is: {0}", oStatic.line_width)
        Assert.assertEqual(LineWidth.WIDTH3, oStatic.line_width)
        with pytest.raises(Exception):
            oStatic.line_width = -1
        with pytest.raises(Exception):
            oStatic.line_width = 11

        # Animation
        oAnimation: "ChainGraphics2DAnimation" = EarlyBoundTests.AG_CH.graphics.animation_settings
        Assert.assertIsNotNone(oAnimation)

        EarlyBoundTests.AG_CH.strand_analysis_opts.compute = True
        EarlyBoundTests.AG_CH.strand_analysis_opts.compute_type = ChainStrandAnalysisComputeType.OPT_STRANDS

        # IsHighlightVisible
        TestBase.logger.WriteLine4("\tThe current IsHighlightVisible is: {0}", oAnimation.show_highlight)
        oAnimation.show_highlight = False
        TestBase.logger.WriteLine4("\tThe new IsHighlightVisible is: {0}", oAnimation.show_highlight)
        Assert.assertFalse(oAnimation.show_highlight)
        oAnimation.show_highlight = True
        TestBase.logger.WriteLine4("\tThe new IsHighlightVisible is: {0}", oAnimation.show_highlight)
        Assert.assertTrue(oAnimation.show_highlight)

        # Color
        TestBase.logger.WriteLine6("\tThe current Color is: 0x{0:X}", oAnimation.color)
        oAnimation.color = Colors.from_argb(14544639)
        TestBase.logger.WriteLine6("\tThe new Color is: 0x{0:X}", oAnimation.color)
        AssertEx.AreEqual(Colors.from_argb(14544639), oAnimation.color)

        TestBase.logger.WriteLine6(
            "\tThe current OptimalPathColorRampStartColor is: 0x{0:X}", oAnimation.optimal_path_color_ramp_start_color
        )
        oAnimation.optimal_path_color_ramp_start_color = Colors.from_argb(16768494)
        TestBase.logger.WriteLine6(
            "\tThe new OptimalPathColorRampStartColor is: 0x{0:X}", oAnimation.optimal_path_color_ramp_start_color
        )
        AssertEx.AreEqual(Colors.from_argb(16768494), oAnimation.optimal_path_color_ramp_start_color)

        TestBase.logger.WriteLine6(
            "\tThe current OptimalPathColorRampStartEndColor is: 0x{0:X}", oAnimation.optimal_path_color_ramp_end_color
        )
        oAnimation.optimal_path_color_ramp_end_color = Colors.from_argb(14544639)
        TestBase.logger.WriteLine6(
            "\tThe new OptimalPathColorRampStartColor is: 0x{0:X}", oAnimation.optimal_path_color_ramp_end_color
        )
        AssertEx.AreEqual(Colors.from_argb(14544639), oAnimation.optimal_path_color_ramp_end_color)

        # NumberOfOptStrandsToDisplay
        TestBase.logger.WriteLine3(
            "\tThe current NumberOfOptStrandsToDisplay is: {0}", oAnimation.number_of_optimal_strands_to_display
        )
        oAnimation.number_of_optimal_strands_to_display = 5
        TestBase.logger.WriteLine3(
            "\tThe new NumberOfOptStrandsToDisplay is: {0}", oAnimation.number_of_optimal_strands_to_display
        )
        Assert.assertEqual(oAnimation.number_of_optimal_strands_to_display, 5)
        oAnimation.number_of_optimal_strands_to_display = 1
        TestBase.logger.WriteLine3(
            "\tThe new NumberOfOptStrandsToDisplay is: {0}", oAnimation.number_of_optimal_strands_to_display
        )
        Assert.assertEqual(oAnimation.number_of_optimal_strands_to_display, 1)

        # IsLineVisible (false)
        TestBase.logger.WriteLine4("\tThe current IsLineVisible is: {0}", oAnimation.show_line)
        oAnimation.show_line = False
        TestBase.logger.WriteLine4("\tThe new IsLineVisible is: {0}", oAnimation.show_line)
        Assert.assertFalse(oAnimation.show_line)
        with pytest.raises(Exception):
            oAnimation.line_width = LineWidth.WIDTH2
        TestBase.logger.WriteLine4("\tThe current OptimalPathIsLineVisible is: {0}", oAnimation.show_optimal_path_line)
        oAnimation.show_optimal_path_line = False
        TestBase.logger.WriteLine4("\tThe new OptimalPathIsLineVisible is: {0}", oAnimation.show_optimal_path_line)
        Assert.assertFalse(oAnimation.show_optimal_path_line)
        with pytest.raises(Exception):
            oAnimation.show_link_numbers_in_strands = False

        # IsLineVisible (true)
        oAnimation.show_line = True
        TestBase.logger.WriteLine4("\tThe new IsLineVisible is: {0}", oAnimation.show_line)
        Assert.assertTrue(oAnimation.show_line)
        oAnimation.show_optimal_path_line = True
        TestBase.logger.WriteLine4("\tThe new OptimalPathIsLineVisible is: {0}", oAnimation.show_optimal_path_line)
        Assert.assertTrue(oAnimation.show_optimal_path_line)

        # LineWidth
        TestBase.logger.WriteLine6("\tThe current LineWidth is: {0}", oAnimation.line_width)
        oAnimation.line_width = LineWidth.WIDTH2
        TestBase.logger.WriteLine6("\tThe new LineWidth is: {0}", oAnimation.line_width)
        Assert.assertEqual(LineWidth.WIDTH2, oAnimation.line_width)
        with pytest.raises(Exception):
            oAnimation.line_width = -1
        with pytest.raises(Exception):
            oAnimation.line_width = 11

        TestBase.logger.WriteLine6("\tThe current OptimalPathLineWidth is: {0}", oAnimation.optimal_path_line_width)
        oAnimation.optimal_path_line_width = LineWidth.WIDTH2
        TestBase.logger.WriteLine6("\tThe new OptimalPathLineWidth is: {0}", oAnimation.optimal_path_line_width)
        Assert.assertEqual(LineWidth.WIDTH2, oAnimation.optimal_path_line_width)
        with pytest.raises(Exception):
            oAnimation.optimal_path_line_width = -1
        with pytest.raises(Exception):
            oAnimation.optimal_path_line_width = 11

        # LineTranslucency
        TestBase.logger.WriteLine6("\tThe current LineTranslucency is: {0}", oAnimation.line_translucency)
        oAnimation.line_translucency = 55.0
        TestBase.logger.WriteLine6("\tThe new LineTranslucency is: {0}", oAnimation.line_translucency)
        Assert.assertAlmostEqual(55.0, oAnimation.line_translucency, delta=Math2.Epsilon3)
        with pytest.raises(Exception):
            oAnimation.line_translucency = -1.0
        with pytest.raises(Exception):
            oAnimation.line_translucency = 101.0

        TestBase.logger.WriteLine6(
            "\tThe current OptimalPathLineTranslucency is: {0}", oAnimation.optimal_path_line_translucency
        )
        oAnimation.optimal_path_line_translucency = 44.0
        TestBase.logger.WriteLine6(
            "\tThe new OptimalPathLineTranslucency is: {0}", oAnimation.optimal_path_line_translucency
        )
        Assert.assertAlmostEqual(44.0, oAnimation.optimal_path_line_translucency, delta=Math2.Epsilon3)
        with pytest.raises(Exception):
            oAnimation.optimal_path_line_translucency = -1.0
        with pytest.raises(Exception):
            oAnimation.optimal_path_line_translucency = 101.0

        # IsDirectionVisible
        TestBase.logger.WriteLine4("\tThe current IsDirectionVisible is: {0}", oAnimation.show_link_numbers_in_strands)
        oAnimation.show_link_numbers_in_strands = False
        TestBase.logger.WriteLine4("\tThe new IsDirectionVisible is: {0}", oAnimation.show_link_numbers_in_strands)
        Assert.assertFalse(oAnimation.show_link_numbers_in_strands)
        oAnimation.show_link_numbers_in_strands = True
        TestBase.logger.WriteLine4("\tThe new IsDirectionVisible is: {0}", oAnimation.show_link_numbers_in_strands)
        Assert.assertTrue(oAnimation.show_link_numbers_in_strands)

        # Hide animation lines options if more than some number of valid strands exists
        oAnimation.use_hide_animation_graphics_2d_if_more_than_n_strands = False
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number = 1
        oAnimation.use_hide_animation_graphics_2d_if_more_than_n_strands = True
        origHideAnimationGfxIfMoreThanNStrandsNum: int = (
            oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number
        )
        TestBase.logger.WriteLine3(
            "\tThe current HideAnimationGfxIfMoreThanNStrands is: {0}",
            oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number,
        )
        oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number = 7777
        TestBase.logger.WriteLine3(
            "\tThe new HideAnimationGfxIfMoreThanNStrands is: {0}",
            oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number,
        )
        Assert.assertEqual(oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number, 7777)
        oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number = origHideAnimationGfxIfMoreThanNStrandsNum
        TestBase.logger.WriteLine3(
            "\tThe new HideAnimationGfxIfMoreThanNStrands is: {0}",
            oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number,
        )
        Assert.assertEqual(
            oAnimation.hide_animation_graphics_2d_if_more_than_n_strands_number,
            origHideAnimationGfxIfMoreThanNStrandsNum,
        )

        # Network graphics
        EarlyBoundTests.AG_CH.strand_analysis_opts.compute_type = ChainStrandAnalysisComputeType.NETWORK_THROUGHPUT

        # Test read-only cases based on overall network graphics being off
        oAnimation.show_network_throughput_graphics_2d = False
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.show_network_throughput_node_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.show_network_throughput_node_labels_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_node_point_size = 10.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_node_data_mode = ChainGraphics2DNetworkDataMode.PCT
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_end_nodes_color = Colors.from_argb(16768494)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.show_network_throughput_link_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.show_network_throughput_link_labels_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_combine_strands = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_labels_include_num_strands = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_line_width = LineWidth.WIDTH4
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_line_translucency = 50.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.PCT
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(16768494)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(16768494)

        # Test read-only cases based on various combinations of node and link graphics being off but network graphics being on
        oAnimation.show_network_throughput_graphics_2d = True
        oAnimation.show_network_throughput_node_graphics_2d = False
        oAnimation.show_network_throughput_link_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.show_network_throughput_node_labels_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_node_point_size = 10.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_node_data_mode = ChainGraphics2DNetworkDataMode.PCT
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_end_nodes_color = Colors.from_argb(16768494)
        oAnimation.show_network_throughput_node_graphics_2d = True
        oAnimation.show_network_throughput_link_graphics_2d = False
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.show_network_throughput_link_labels_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_combine_strands = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_labels_include_num_strands = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_line_width = LineWidth.WIDTH4
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_line_translucency = 50.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.PCT
        oAnimation.show_network_throughput_node_graphics_2d = False
        oAnimation.show_network_throughput_link_graphics_2d = False
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.show_network_throughput_link_labels_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_combine_strands = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_labels_include_num_strands = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_line_width = LineWidth.WIDTH4
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_line_translucency = 50.0
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.PCT

        # NetworkThroughputZeroPctContourColor and NetworkThroughputOneHundredPctContourColor are read only if both
        # ShowNetworkThroughputNodeGfx and ShowNetworkThroughputLinkGfx are false
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(16768494)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(16768494)

        # Both ShowNetworkThroughputLinkLabelsGfx and NetworkThroughputLinkCombineStrands must be true for NetworkThroughputLinkLabelsIncludeNumStrands to be set
        oAnimation.show_network_throughput_link_graphics_2d = True
        oAnimation.show_network_throughput_link_labels_graphics_2d = False
        oAnimation.network_throughput_link_combine_strands = False
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_labels_include_num_strands = True
        oAnimation.show_network_throughput_link_labels_graphics_2d = True
        oAnimation.network_throughput_link_combine_strands = False
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_labels_include_num_strands = True
        oAnimation.show_network_throughput_link_labels_graphics_2d = False
        oAnimation.show_network_throughput_link_labels_graphics_2d = True
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_link_labels_include_num_strands = True

        # Test setting of values when not read-only
        oAnimation.show_network_throughput_graphics_2d = False
        Assert.assertFalse(oAnimation.show_network_throughput_graphics_2d)
        oAnimation.show_network_throughput_graphics_2d = True
        Assert.assertTrue(oAnimation.show_network_throughput_graphics_2d)

        oAnimation.show_network_throughput_node_graphics_2d = False
        Assert.assertFalse(oAnimation.show_network_throughput_node_graphics_2d)
        oAnimation.show_network_throughput_node_graphics_2d = True
        Assert.assertTrue(oAnimation.show_network_throughput_node_graphics_2d)

        oAnimation.show_network_throughput_node_labels_graphics_2d = False
        Assert.assertFalse(oAnimation.show_network_throughput_node_labels_graphics_2d)
        oAnimation.show_network_throughput_node_labels_graphics_2d = True
        Assert.assertTrue(oAnimation.show_network_throughput_node_labels_graphics_2d)

        oAnimation.network_throughput_node_point_size = 7.0
        Assert.assertEqual(oAnimation.network_throughput_node_point_size, 7.0)
        oAnimation.network_throughput_node_point_size = 10.0
        Assert.assertEqual(oAnimation.network_throughput_node_point_size, 10.0)

        # Setting the NetworkThroughputNodeDataMode to DATA_RATE requires
        # some levels in the data rate list, but we don't have OM for this yet
        TestBase.Application.execute_command(
            "Graphics */Chain/Chain1 NetworkGfxDataRateContoursCustomLevels Add ContourValue 1 Color Red"
        )
        TestBase.Application.execute_command(
            "Graphics */Chain/Chain1 NetworkGfxDataRateContoursCustomLevels Add ContourValue 10000 Color Blue"
        )
        TestBase.Application.execute_command(
            "Graphics */Chain/Chain1 NetworkGfxDataRateContoursCustomLevels Add ContourValue 1000000 Color Green"
        )
        oAnimation.network_throughput_node_data_mode = ChainGraphics2DNetworkDataMode.PCT
        Assert.assertEqual(ChainGraphics2DNetworkDataMode.PCT, oAnimation.network_throughput_node_data_mode)
        oAnimation.network_throughput_node_data_mode = ChainGraphics2DNetworkDataMode.DATA_RATE
        Assert.assertEqual(ChainGraphics2DNetworkDataMode.DATA_RATE, oAnimation.network_throughput_node_data_mode)

        oAnimation.network_throughput_end_nodes_color = Colors.from_argb(11189196)
        AssertEx.AreEqual(Colors.from_argb(11189196), oAnimation.network_throughput_end_nodes_color)
        oAnimation.network_throughput_end_nodes_color = Colors.from_argb(11189197)
        AssertEx.AreEqual(Colors.from_argb(11189197), oAnimation.network_throughput_end_nodes_color)

        oAnimation.show_network_throughput_link_graphics_2d = False
        Assert.assertFalse(oAnimation.show_network_throughput_link_graphics_2d)
        oAnimation.show_network_throughput_link_graphics_2d = True
        Assert.assertTrue(oAnimation.show_network_throughput_link_graphics_2d)

        oAnimation.show_network_throughput_link_labels_graphics_2d = False
        Assert.assertFalse(oAnimation.show_network_throughput_link_labels_graphics_2d)
        oAnimation.show_network_throughput_link_labels_graphics_2d = True
        Assert.assertTrue(oAnimation.show_network_throughput_link_labels_graphics_2d)

        oAnimation.network_throughput_link_combine_strands = False
        Assert.assertFalse(oAnimation.network_throughput_link_combine_strands)
        oAnimation.network_throughput_link_combine_strands = True
        Assert.assertTrue(oAnimation.network_throughput_link_combine_strands)

        oAnimation.network_throughput_link_labels_include_num_strands = False
        Assert.assertFalse(oAnimation.network_throughput_link_labels_include_num_strands)
        oAnimation.network_throughput_link_labels_include_num_strands = True
        Assert.assertTrue(oAnimation.network_throughput_link_labels_include_num_strands)

        # This relies on the levels added above
        oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.PCT
        Assert.assertEqual(ChainGraphics2DNetworkDataMode.PCT, oAnimation.network_throughput_link_data_mode)
        oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.DATA_RATE
        Assert.assertEqual(ChainGraphics2DNetworkDataMode.DATA_RATE, oAnimation.network_throughput_link_data_mode)

        oAnimation.network_throughput_link_line_width = LineWidth.WIDTH3
        Assert.assertEqual(LineWidth.WIDTH3, oAnimation.network_throughput_link_line_width)
        oAnimation.network_throughput_link_line_width = LineWidth.WIDTH5
        Assert.assertEqual(LineWidth.WIDTH5, oAnimation.network_throughput_link_line_width)

        oAnimation.network_throughput_link_line_translucency = 33.0
        Assert.assertAlmostEqual(33.0, oAnimation.network_throughput_link_line_translucency, delta=Math2.Epsilon3)
        with pytest.raises(Exception):
            oAnimation.network_throughput_link_line_translucency = -1.0
        with pytest.raises(Exception):
            oAnimation.network_throughput_link_line_translucency = 101.0

        # Test contour levels
        oAnimation.network_throughput_node_data_mode = ChainGraphics2DNetworkDataMode.DATA_RATE
        oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.DATA_RATE
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(16768494)
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(16768494)

        oAnimation.network_throughput_node_data_mode = ChainGraphics2DNetworkDataMode.PCT
        oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.DATA_RATE
        oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(11189197)
        AssertEx.AreEqual(Colors.from_argb(11189197), oAnimation.network_throughput_zero_pct_contour_color)
        oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(11189196)
        AssertEx.AreEqual(Colors.from_argb(11189196), oAnimation.network_throughput_zero_pct_contour_color)
        oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(11189194)
        AssertEx.AreEqual(Colors.from_argb(11189194), oAnimation.network_throughput_one_hundred_pct_contour_color)
        oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(11189195)
        AssertEx.AreEqual(Colors.from_argb(11189195), oAnimation.network_throughput_one_hundred_pct_contour_color)

        oAnimation.network_throughput_node_data_mode = ChainGraphics2DNetworkDataMode.DATA_RATE
        oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.PCT
        oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(11189197)
        AssertEx.AreEqual(Colors.from_argb(11189197), oAnimation.network_throughput_zero_pct_contour_color)
        oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(11189196)
        AssertEx.AreEqual(Colors.from_argb(11189196), oAnimation.network_throughput_zero_pct_contour_color)
        oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(11189194)
        AssertEx.AreEqual(Colors.from_argb(11189194), oAnimation.network_throughput_one_hundred_pct_contour_color)
        oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(11189195)
        AssertEx.AreEqual(Colors.from_argb(11189195), oAnimation.network_throughput_one_hundred_pct_contour_color)

        oAnimation.network_throughput_node_data_mode = ChainGraphics2DNetworkDataMode.PCT
        oAnimation.network_throughput_link_data_mode = ChainGraphics2DNetworkDataMode.PCT
        oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(11189197)
        AssertEx.AreEqual(Colors.from_argb(11189197), oAnimation.network_throughput_zero_pct_contour_color)
        oAnimation.network_throughput_zero_pct_contour_color = Colors.from_argb(11189196)
        AssertEx.AreEqual(Colors.from_argb(11189196), oAnimation.network_throughput_zero_pct_contour_color)
        oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(11189194)
        AssertEx.AreEqual(Colors.from_argb(11189194), oAnimation.network_throughput_one_hundred_pct_contour_color)
        oAnimation.network_throughput_one_hundred_pct_contour_color = Colors.from_argb(11189195)
        AssertEx.AreEqual(Colors.from_argb(11189195), oAnimation.network_throughput_one_hundred_pct_contour_color)

        TestBase.logger.WriteLine("----- THE CHAIN GRAPHICS TEST ----- END -----")

    # endregion

    # region VO
    @category("VO Tests")
    def test_VO(self):
        TestBase.logger.WriteLine("----- THE CHAIN VO TEST ----- BEGIN -----")
        Assert.assertIsNotNone(EarlyBoundTests.AG_CH.graphics_3d)
        oHelper = VODataDisplayHelper(TestBase.Application)
        oHelper.Run(EarlyBoundTests.AG_CH.graphics_3d.data_display, False, True)
        TestBase.logger.WriteLine("----- THE CHAIN VO TEST ----- END -----")

    # endregion

    # region AccessConstraints
    @category("AccessConstraints Tests")
    def test_AccessConstraints(self):
        TestBase.logger.WriteLine("----- THE CHAIN CONSTRAINTS TEST ----- BEGIN -----")
        self.Units.set_current_unit("AngleUnit", "deg")
        # Constraints
        oConstraints: "ChainConstraints" = EarlyBoundTests.AG_CH.constraints
        Assert.assertIsNotNone(oConstraints)
        # UseMinAngle (false)
        TestBase.logger.WriteLine4("\tThe current UseMinAngle is: {0}", oConstraints.use_minimum_angle)
        oConstraints.use_minimum_angle = False
        TestBase.logger.WriteLine4("\tThe new UseMinAngle is: {0}", oConstraints.use_minimum_angle)
        Assert.assertFalse(oConstraints.use_minimum_angle)
        with pytest.raises(Exception):
            oConstraints.minimum_angle = 123
        # UseMinAngle (true)
        oConstraints.use_minimum_angle = True
        TestBase.logger.WriteLine4("\tThe new UseMinAngle is: {0}", oConstraints.use_minimum_angle)
        Assert.assertTrue(oConstraints.use_minimum_angle)
        # MinAngle
        TestBase.logger.WriteLine6("\tThe current MinAngle is: {0}", oConstraints.minimum_angle)
        oConstraints.minimum_angle = 12
        TestBase.logger.WriteLine6("\tThe new MinAngle is: {0}", oConstraints.minimum_angle)
        Assert.assertEqual(12, oConstraints.minimum_angle)
        with pytest.raises(Exception):
            oConstraints.minimum_angle = -123
        # UseMaxAngle (false)
        TestBase.logger.WriteLine4("\tThe current UseMaxAngle is: {0}", oConstraints.use_maximum_angle)
        oConstraints.use_maximum_angle = False
        TestBase.logger.WriteLine4("\tThe new UseMaxAngle is: {0}", oConstraints.use_maximum_angle)
        Assert.assertFalse(oConstraints.use_maximum_angle)
        with pytest.raises(Exception):
            oConstraints.maximum_angle = 123
        # UseMaxAngle (true)
        oConstraints.use_maximum_angle = True
        TestBase.logger.WriteLine4("\tThe new UseMaxAngle is: {0}", oConstraints.use_maximum_angle)
        Assert.assertTrue(oConstraints.use_maximum_angle)
        # MaxAngle
        TestBase.logger.WriteLine6("\tThe current MaxAngle is: {0}", oConstraints.maximum_angle)
        oConstraints.maximum_angle = 123
        TestBase.logger.WriteLine6("\tThe new MaxAngle is: {0}", oConstraints.maximum_angle)
        Assert.assertEqual(123, oConstraints.maximum_angle)
        with pytest.raises(Exception):
            oConstraints.maximum_angle = -123
        # MinAngle > MaxAngle
        with pytest.raises(Exception):
            oConstraints.maximum_angle = 1
        # MaxAngle < MinAngle
        with pytest.raises(Exception):
            oConstraints.minimum_angle = 132
        # UseMinLinkTime (false)
        TestBase.logger.WriteLine4("\tThe current UseMinLinkTime is: {0}", oConstraints.use_minimum_link_time)
        oConstraints.use_minimum_link_time = False
        TestBase.logger.WriteLine4("\tThe new UseMinLinkTime is: {0}", oConstraints.use_minimum_link_time)
        Assert.assertFalse(oConstraints.use_minimum_link_time)
        with pytest.raises(Exception):
            oConstraints.minimum_link_time = 123
        # UseMinLinkTime (true)
        oConstraints.use_minimum_link_time = True
        TestBase.logger.WriteLine4("\tThe new UseMinLinkTime is: {0}", oConstraints.use_minimum_link_time)
        Assert.assertTrue(oConstraints.use_minimum_link_time)
        # MinLinkTime
        TestBase.logger.WriteLine6("\tThe current MinLinkTime is: {0}", oConstraints.minimum_link_time)
        oConstraints.minimum_link_time = 123
        TestBase.logger.WriteLine6("\tThe new MinLinkTime is: {0}", oConstraints.minimum_link_time)
        Assert.assertEqual(123, oConstraints.minimum_link_time)
        with pytest.raises(Exception):
            oConstraints.minimum_link_time = -123
        # UseLoadIntervalFile (false)
        TestBase.logger.WriteLine4(
            "\tThe current UseLoadIntervalFile is: {0}", oConstraints.filter_access_intervals_by_file
        )
        oConstraints.filter_access_intervals_by_file = False
        TestBase.logger.WriteLine4(
            "\tThe new UseLoadIntervalFile is: {0}", oConstraints.filter_access_intervals_by_file
        )
        Assert.assertFalse(oConstraints.filter_access_intervals_by_file)
        with pytest.raises(Exception):
            oConstraints.load_interval_file = "times.int"
        # UseLoadIntervalFile (true)
        oConstraints.filter_access_intervals_by_file = True
        TestBase.logger.WriteLine4(
            "\tThe new UseLoadIntervalFile is: {0}", oConstraints.filter_access_intervals_by_file
        )
        Assert.assertTrue(oConstraints.filter_access_intervals_by_file)
        # LoadIntervalFile
        TestBase.logger.WriteLine5("\tThe current LoadIntervalFile is: {0}", oConstraints.load_interval_file)
        oConstraints.load_interval_file = "times.int"
        TestBase.logger.WriteLine5("\tThe new LoadIntervalFile is: {0}", oConstraints.load_interval_file)
        Assert.assertEqual("times.int", oConstraints.load_interval_file)
        with pytest.raises(Exception):
            oConstraints.load_interval_file = "InvalidTimes.int"
        with pytest.raises(Exception):
            oConstraints.load_interval_file = ""
        TestBase.logger.WriteLine("----- THE CHAIN CONSTRAINTS TEST ----- END -----")

    # endregion
