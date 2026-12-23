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
from app_provider import *
from assert_extension import *
from assertion_harness import *
from gator_helper import *
from logger import *
from math2 import *
from stk_util_helper import *
from ansys.stk.core.utilities.colors import *

from ansys.stk.core.stkobjects import *
from ansys.stk.core.stkobjects.astrogator import *
from ansys.stk.core.stkutil import *


class EarlyBoundTests(TestBase):
    def __init__(self, *args, **kwargs):
        super(EarlyBoundTests, self).__init__(*args, **kwargs)

    # region OneTimeSetUp
    @staticmethod
    def setUpClass():
        try:
            TestBase.Initialize()
            TestBase.LoadTestScenario(Path.Combine("AstrogatorTests", "AstrogatorTests.sc"))
            EarlyBoundTests.AG_SAT = Satellite(TestBase.Application.current_scenario.children["Satellite1"])
            EarlyBoundTests.AG_SAT.set_propagator_type(PropagatorType.ASTROGATOR)
            EarlyBoundTests.AG_VA = MCSDriver(EarlyBoundTests.AG_SAT.propagator)

        except Exception as e:
            Console.WriteLine(str(e))
            Console.WriteLine(e.StackTrace)
            Assert.fail(("Exception in Astrogator::EarlyBoundTests::Init: " + str(e)))

    # endregion

    # region OneTimeTearDown
    @staticmethod
    def tearDownClass():
        EarlyBoundTests.AG_SAT = None
        TestBase.Uninitialize()

    # endregion

    # region Static DataMembers
    AG_SAT: "Satellite" = None
    AG_VA: "MCSDriver" = None
    # endregion

    def TestTargeterGraphsControlDisabled(self, tg: "TargeterGraphCollection", isDC: bool):
        Assert.assertEqual(tg[0].name, tg["Graph1"].name)
        graph2: "TargeterGraph" = tg.add_graph()
        Assert.assertEqual(2, tg.count)
        tempGraph: "TargeterGraph"
        for tempGraph in tg:
            Console.WriteLine(tempGraph.name)

        Assert.assertEqual("Graph2", graph2.name)

        graph2.name = "Graph2NameChanged"
        Assert.assertEqual("Graph2NameChanged", graph2.name)

        tg.remove_graph("Graph2NameChanged")
        Assert.assertEqual(1, tg.count)

        graph: "TargeterGraph" = tg[0]

        GatorHelper.TestRuntimeTypeInfo(graph)
        Assert.assertEqual("Graph1", graph.name)
        Assert.assertFalse(graph.generate_on_run)
        graph.generate_on_run = True
        Assert.assertTrue(graph.generate_on_run)
        Assert.assertEqual("Iteration", graph.independent_variable)

        try:
            graph.show_label_iterations = True
            Assert.fail("Read only.")

        except AssertionError as e:
            raise e

        except Exception as e:
            Console.WriteLine(str(e))

        try:
            graph.show_desired_value = True
            Assert.fail("Read only.")

        except AssertionError as e:
            raise e

        except Exception as e:
            Console.WriteLine(str(e))

        try:
            graph.show_tolerance_band = True
            Assert.fail("Read only.")

        except AssertionError as e:
            raise e

        except Exception as e:
            Console.WriteLine(str(e))

        graph.independent_variable = "prop1 : Epoch"
        Assert.assertEqual("prop1 : Epoch", graph.independent_variable)
        Assert.assertFalse(graph.show_desired_value)
        if isDC:
            graph.show_desired_value = True
            Assert.assertTrue(graph.show_desired_value)

        Assert.assertTrue(graph.show_label_iterations)
        graph.show_label_iterations = False
        Assert.assertFalse(graph.show_label_iterations)
        Assert.assertFalse(graph.show_tolerance_band)
        if isDC:
            graph.show_tolerance_band = True
            Assert.assertTrue(graph.show_tolerance_band)

        Assert.assertEqual("Targeter Graph", graph.user_comment)
        graph.user_comment = "Targeter Graph1 User Comment."
        Assert.assertEqual("Targeter Graph1 User Comment.", graph.user_comment)

        tgacc: "TargeterGraphActiveControlCollection" = tg[0].active_controls
        Assert.assertEqual(0, tgacc.count)
        GatorHelper.TestRuntimeTypeInfo(tgacc)

    def TestTargeterGraphsControlEnabled(self, tg: "TargeterGraphCollection", isDC: bool):
        tgacc: "TargeterGraphActiveControlCollection" = tg[0].active_controls
        Assert.assertEqual(1, tgacc.count)
        activeControl: "TargeterGraphActiveControl"
        for activeControl in tgacc:
            Console.WriteLine(activeControl.name)

        active: "TargeterGraphActiveControl" = tgacc[0]
        Assert.assertEqual("prop1 : MaxPropTime", active.name)
        Assert.assertEqual("prop1", active.parent_name)

        # all properties are readonly when show graph value = false;
        try:
            active.line_color = Colors.Green
            Assert.fail("Read only.")

        except AssertionError as e:
            raise e

        except Exception as e:
            Console.WriteLine(str(e))

        try:
            active.point_style = "Plus"
            Assert.fail("Read only.")

        except AssertionError as e:
            raise e

        except Exception as e:
            Console.WriteLine(str(e))

        try:
            active.y_axis = "Y1"
            Assert.fail("Read only.")

        except AssertionError as e:
            raise e

        except Exception as e:
            Console.WriteLine(str(e))

        if TestBase.NoGraphicsMode:
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                active.show_graph_value = True
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                active.line_color = Colors.Blue
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                active.point_style = "Square"
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                active.y_axis = "Y2"

        else:
            Assert.assertFalse(active.show_graph_value)
            active.show_graph_value = True
            Assert.assertTrue(active.show_graph_value)
            active.line_color = Colors.Blue
            AssertEx.AreEqual(Colors.Blue, active.line_color)
            active.point_style = "Square"
            Assert.assertEqual("Square", active.point_style)
            active.y_axis = "Y2"
            Assert.assertEqual("Y2", active.y_axis)

        tgrc: "TargeterGraphResultCollection" = tg[0].results
        GatorHelper.TestRuntimeTypeInfo(tgrc)

        Assert.assertEqual(1, tgrc.count)
        gresult: "TargeterGraphResult"
        for gresult in tgrc:
            Console.WriteLine(gresult.name)

        result: "TargeterGraphResult" = tgrc[0]
        Assert.assertEqual("prop1 : Epoch", result.name)
        Assert.assertEqual("prop1", result.parent_name)
        Assert.assertEqual(GraphOption.NO_GRAPH, result.graph_option)

        # all options are read only.
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            result.show_desired_value = True
        if not TestBase.NoGraphicsMode:
            with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
                result.line_color = Colors.Green

        else:
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                result.line_color = Colors.Green

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            result.point_style = "Plus"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            result.y_axis = "Y2"
        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            result.show_tolerance_band = True

        result.graph_option = GraphOption.GRAPH_VALUE
        Assert.assertEqual(GraphOption.GRAPH_VALUE, result.graph_option)
        if isDC:
            result.graph_option = GraphOption.GRAPH_DIFFERENCE
            Assert.assertEqual(GraphOption.GRAPH_DIFFERENCE, result.graph_option)

        Assert.assertFalse(result.show_desired_value)
        # show desired is readonly
        try:
            result.show_desired_value = True
            Assert.fail("Read only.")

        except AssertionError as e:
            raise e

        except Exception as e:
            Console.WriteLine(str(e))

        if not TestBase.NoGraphicsMode:
            result.line_color = Colors.Yellow
            AssertEx.AreEqual(Colors.Yellow, result.line_color)

        else:
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                result.line_color = Colors.Yellow

        result.point_style = "Diamond"
        Assert.assertEqual("Diamond", result.point_style)
        result.y_axis = "Y2"
        Assert.assertEqual("Y2", result.y_axis)
        Assert.assertFalse(result.show_tolerance_band)
        if isDC:
            result.show_tolerance_band = True
            Assert.assertTrue(result.show_tolerance_band)

        result.graph_option = GraphOption.GRAPH_VALUE
        Assert.assertEqual(GraphOption.GRAPH_VALUE, result.graph_option)
        Assert.assertFalse(result.show_desired_value)
        if isDC:
            result.show_desired_value = True
            Assert.assertTrue(result.show_desired_value)

    @category("ExcludeOnLinux")
    def test_TargeterGraphs(self):
        satellite: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "REQ57491"), Satellite
        )
        satellite.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(satellite.propagator, MCSDriver)
        ts: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence1", "-"), MCSTargetSequence
        )
        prop1: "MCSPropagate" = clr.CastAs(ts.segments.insert(SegmentType.PROPAGATE, "prop1", "-"), MCSPropagate)
        prop1.enable_control_parameter(ControlAdvanced.PROPAGATE_MAX_PROPATION_TIME)
        (IMCSSegment(prop1)).results.add("Epoch")
        dc: "ProfileDifferentialCorrector" = clr.CastAs(ts.profiles[0], ProfileDifferentialCorrector)
        self.TestTargeterGraphsControlDisabled(dc.targeter_graphs, True)
        dc.control_parameters[0].enable = True
        self.TestTargeterGraphsControlEnabled(dc.targeter_graphs, True)

        # if (!OSHelper.Is64Bit() && !OSHelper.IsLinux())
        # {
        #    // DEOptimizer not available on x64/linux yet

        #    IAgVAProfileDEOptimizer deOptimizer = ts.Profiles.Add("Design Explorer Optimizer") as IAgVAProfileDEOptimizer;
        #    TestTargeterGraphsControlDisabled(deOptimizer.TargeterGraphs, false);
        #    deOptimizer.ControlParameters[0].Enable = true;
        #    TestTargeterGraphsControlEnabled(deOptimizer.TargeterGraphs, false);
        # }

        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "REQ57491")

    def test_CloneObject(self):
        satellite: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "ENG56187"), Satellite
        )
        satellite.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(satellite.propagator, MCSDriver)
        sequence: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence1", "-"), MCSTargetSequence
        )
        directory: "ComponentDirectory" = (Scenario(TestBase.Application.current_scenario)).component_directory
        infoCollection: "ComponentInfoCollection" = directory.get_components(Component.ASTROGATOR).get_folder(
            "MCS Segments"
        )
        info: "IComponentInfo" = clr.CastAs((ICloneable(sequence)).clone_object(), IComponentInfo)
        browser: "IComponentInfo" = infoCollection[info.name]
        Assert.assertIsNotNone(browser)
        targetSequence: "MCSTargetSequence" = clr.CastAs(browser, MCSTargetSequence)
        Assert.assertIsNotNone(targetSequence)
        prop: "MCSPropagate" = clr.CastAs(driver.main_sequence["Propagate"], MCSPropagate)
        duration: "StoppingCondition" = clr.CastAs(prop.stopping_conditions["Duration"].properties, StoppingCondition)
        trigger: "AsTriggerCondition" = duration.constraints.add("UserDefined")
        trigger.value = 145
        trigger.tolerance = 0.5
        info2: "IComponentInfo" = clr.CastAs((clr.CastAs(trigger, ICloneable)).clone_object(), IComponentInfo)
        infoCollection = directory.get_components(Component.ASTROGATOR).get_folder("Constraints")
        browser = infoCollection[info2.name]
        Assert.assertIsNotNone(browser)
        browserTrigger: "AsTriggerCondition" = clr.CastAs(browser, AsTriggerCondition)
        Assert.assertIsNotNone(browserTrigger)
        Assert.assertEqual(browserTrigger.value, trigger.value)
        Assert.assertEqual(browserTrigger.tolerance, trigger.tolerance)
        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "ENG56187")

    def test_ReferencePoint(self):
        satellite: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "ReferencePoint"), Satellite
        )
        satellite.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(satellite.propagator, MCSDriver)
        prop: "MCSPropagate" = clr.CastAs(driver.main_sequence["Propagate"], MCSPropagate)
        stoppingCondition: "StoppingCondition" = clr.CastAs(
            prop.stopping_conditions.add("R Magnitude").properties, StoppingCondition
        )
        Console.WriteLine(stoppingCondition.reference_point)
        stoppingCondition.reference_point = "CentralBody/Earth L1"
        Assert.assertEqual("CentralBody/Earth L1", stoppingCondition.reference_point)

        duration: "StoppingCondition" = clr.CastAs(prop.stopping_conditions[0].properties, StoppingCondition)
        try:
            duration.reference_point = "CentralBody/Earth L1"
            Assert.fail("Attribute not available.")

        except AssertionError as e:
            raise e

        except Exception as e:
            Console.WriteLine(str(e))

        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "ReferencePoint")

    def test_ScriptingToolObjectNames(self):
        satellite: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "ENG55298"), Satellite
        )
        satellite.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(satellite.propagator, MCSDriver)
        sequence: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence1", "-"), MCSTargetSequence
        )
        sequence.segments.insert(SegmentType.INITIAL_STATE, "InitState", "-")
        sequence.segments.insert(SegmentType.MANEUVER, "Maneuver1", "-")
        tool: "ProfileScriptingTool" = clr.CastAs(sequence.profiles.add("Scripting Tool"), ProfileScriptingTool)
        segment: "ScriptingSegment" = tool.segment_properties.add("Attribute")
        objectName: str
        for objectName in segment.available_object_names:
            Console.WriteLine(objectName)

        Assert.assertEqual(3, Array.Length(segment.available_object_names))
        Assert.assertEqual("Segments.InitState", segment.available_object_names[0])
        Assert.assertEqual("Segments.Maneuver1", segment.available_object_names[1])
        Assert.assertEqual("Profiles.Differential Corrector", segment.available_object_names[2])
        segment.object_name = "Profiles.Differential Corrector"
        Assert.assertEqual("Profiles.Differential Corrector", segment.object_name)
        segment.object_name = "Segments.Maneuver1"
        Assert.assertEqual("Segments.Maneuver1", segment.object_name)
        segment.object_name = "Segments.InitState"
        Assert.assertEqual("Segments.InitState", segment.object_name)
        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "ENG55298")

    # region MCSOptions
    def test_MCSOptions(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - MCSOptions START")
        options: "MCSOptions" = EarlyBoundTests.AG_VA.options
        # MCSOptions does not support RuntimeTypeInfo
        # GatorHelper.TestRuntimeTypeInfo(options);

        options.clear_additional_b_plane_points = False
        Assert.assertFalse(options.clear_additional_b_plane_points)
        options.clear_additional_b_plane_points = True
        Assert.assertTrue(options.clear_additional_b_plane_points)

        options.clear_draw_while_calculating_graphics_before_each_run = False
        Assert.assertFalse(options.clear_draw_while_calculating_graphics_before_each_run)
        options.clear_draw_while_calculating_graphics_before_each_run = True
        Assert.assertTrue(options.clear_draw_while_calculating_graphics_before_each_run)

        options.draw_trajectory_in_2d = True
        Assert.assertTrue(options.draw_trajectory_in_2d)
        options.draw_trajectory_in_2d = False
        Assert.assertFalse(options.draw_trajectory_in_2d)

        options.draw_trajectory_in_3d = False
        Assert.assertFalse(options.draw_trajectory_in_3d)
        options.draw_trajectory_in_3d = True
        Assert.assertTrue(options.draw_trajectory_in_3d)

        options.enable_logging = True
        Assert.assertTrue(options.enable_logging)
        options.enable_logging = False
        Assert.assertFalse(options.enable_logging)

        options.enable_segment_controls = True
        Assert.assertTrue(options.enable_segment_controls)
        options.enable_segment_controls = False
        Assert.assertFalse(options.enable_segment_controls)

        options.enable_segment_results = True
        Assert.assertTrue(options.enable_segment_results)
        options.enable_segment_results = False
        Assert.assertFalse(options.enable_segment_results)
        if TestBase.NoGraphicsMode:
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                options.enable_trajectory_segment_colors = True

        else:
            options.enable_trajectory_segment_colors = False
            Assert.assertFalse(options.enable_trajectory_segment_colors)
            options.enable_trajectory_segment_colors = True
            Assert.assertTrue(options.enable_trajectory_segment_colors)

        options.graphics_update_rate = 1
        Assert.assertEqual(1, options.graphics_update_rate)
        options.graphics_update_rate = 0.15
        Assert.assertEqual(0.15, options.graphics_update_rate)

        options.min_ephem_step = 0.1
        Assert.assertEqual(0.1, options.min_ephem_step)
        options.min_ephem_step = 1.0
        Assert.assertEqual(1.0, options.min_ephem_step)

        options.promote_controls = False
        Assert.assertFalse(options.promote_controls)
        options.promote_controls = True
        Assert.assertTrue(options.promote_controls)

        options.propagate_on_apply = True
        Assert.assertTrue(options.propagate_on_apply)
        options.propagate_on_apply = False
        Assert.assertFalse(options.propagate_on_apply)

        options.save_numbers_in_raw_format = True
        Assert.assertTrue(options.save_numbers_in_raw_format)
        options.save_numbers_in_raw_format = False
        Assert.assertFalse(options.save_numbers_in_raw_format)

        options.stopping_condition_time_tolerance = 1
        Assert.assertEqual(1, options.stopping_condition_time_tolerance)
        options.stopping_condition_time_tolerance = 1e-05
        Assert.assertEqual(1e-05, options.stopping_condition_time_tolerance)

        options.update_animation_time_for_all_objects = True
        Assert.assertTrue(options.update_animation_time_for_all_objects)
        options.update_animation_time_for_all_objects = False
        Assert.assertFalse(options.update_animation_time_for_all_objects)

        options.use_nominal_settings = True
        Assert.assertTrue(options.use_nominal_settings)
        options.use_nominal_settings = False
        Assert.assertFalse(options.use_nominal_settings)

        options.generate_ephemeris = True
        Assert.assertTrue(options.generate_ephemeris)
        options.generate_ephemeris = False
        Assert.assertFalse(options.generate_ephemeris)

        options.smart_run_mode = SmartRunMode.ONLY_CHANGED
        Assert.assertEqual(SmartRunMode.ONLY_CHANGED, options.smart_run_mode)
        options.smart_run_mode = SmartRunMode.ENTIRE_MCS
        Assert.assertEqual(SmartRunMode.ENTIRE_MCS, options.smart_run_mode)

        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - MCSOptions END")

    # endregion

    # region TestUserVariableDefinitionCollection
    def TestUserVariableDefinitionCollection(self, userVarDefnColl: "UserVariableDefinitionCollection"):
        countOrig: int = userVarDefnColl.count
        userVarDefnColl.add("Param1")
        Assert.assertEqual((countOrig + 1), userVarDefnColl.count)

        with pytest.raises(Exception):
            userVarDefnColl.remove("BogusParam")

        userVarDefn: "UserVariableDefinition" = userVarDefnColl[0]
        userVarDefn.variable_name = "VarName"
        Assert.assertEqual("VarName", userVarDefn.variable_name)

        Assert.assertEqual("DistanceUnit", userVarDefn.unit_dimension)
        userVarDefn.unit_dimension = "AngleUnit"
        Assert.assertEqual("AngleUnit", userVarDefn.unit_dimension)
        with pytest.raises(Exception):
            userVarDefn.unit_dimension = "BogusUnit"

        userVarDefnColl.remove("VarName")
        Assert.assertEqual(countOrig, userVarDefnColl.count)

        countOrig = userVarDefnColl.count
        userVarDefnColl.add("Param2")
        Assert.assertEqual((countOrig + 1), userVarDefnColl.count)

        userVarDefnColl.remove("Param2")
        Assert.assertEqual(countOrig, userVarDefnColl.count)

        i: int = 0
        while i < userVarDefnColl.count:
            userVarDefn2: "UserVariableDefinition" = userVarDefnColl[i]
            userVarDefn2A: "UserVariableDefinition" = userVarDefnColl.get_item_by_index(i)
            Assert.assertEqual(
                userVarDefn2.variable_name,
                userVarDefn2A.variable_name,
                "propget and GetItemByIndex should return same UserVariableDefinition",
            )

            i += 1

        userVarDefn3: "UserVariableDefinition"
        for userVarDefn3 in userVarDefnColl:
            varName: str = userVarDefn3.variable_name
            userVarDefn3A: "UserVariableDefinition" = userVarDefnColl.get_item_by_name(varName)
            Assert.assertEqual(
                userVarDefn3.variable_name,
                userVarDefn3A.variable_name,
                "propget and GetItemByName should return same UserVariableDefinition",
            )

        with pytest.raises(Exception):
            userVarDefn4: "UserVariableDefinition" = userVarDefnColl[userVarDefnColl.count]

        userVarDefnColl.add("ForRemoveByIndex")
        userVarDefnColl.remove((userVarDefnColl.count - 1))
        with pytest.raises(Exception):
            userVarDefnColl.remove(userVarDefnColl.count)

        userVarDefnColl.remove_all()
        Assert.assertEqual(0, userVarDefnColl.count)

    # endregion

    # region TestUserVariableCollection
    def TestUserVariableCollection(self, userVarColl: "UserVariableCollection"):
        countOrig: int = userVarColl.count

        userVar: "UserVariable"

        for userVar in userVarColl:
            s: str = userVar.unit_dimension
            userVarA: "UserVariable" = userVarColl.get_item_by_name(userVar.variable_name)
            Assert.assertEqual(
                userVar.variable_name, userVarA.variable_name, "GetItemByName should return correct UserVariable"
            )

        i: int = 0
        while i < userVarColl.count:
            s: str = userVarColl[i].unit_dimension
            userVarA: "UserVariable" = userVarColl.get_item_by_index(i)
            Assert.assertEqual(
                userVarColl[i].variable_name,
                userVarA.variable_name,
                "GetItemByIndex should return correct UserVariable",
            )

            i += 1

        with pytest.raises(Exception):
            userVar2: "UserVariable" = userVarColl[userVarColl.count]

    # endregion

    # region TestUserVariableUpdateCollection
    def TestUserVariableUpdateCollection(self, userVarUpdateColl: "UserVariableUpdateCollection"):
        countOrig: int = userVarUpdateColl.count

        userVarUpdate: "UserVariableUpdate"

        for userVarUpdate in userVarUpdateColl:
            s: str = userVarUpdate.unit_dimension
            userVarUpdateA: "UserVariableUpdate" = userVarUpdateColl.get_item_by_name(userVarUpdate.variable_name)
            Assert.assertEqual(
                userVarUpdate.variable_name,
                userVarUpdateA.variable_name,
                "GetItemByName should return correct UserVariableUpdate",
            )

        i: int = 0
        while i < userVarUpdateColl.count:
            s: str = userVarUpdateColl[i].unit_dimension
            userVarUpdateA: "UserVariableUpdate" = userVarUpdateColl.get_item_by_index(i)
            Assert.assertEqual(
                userVarUpdateColl[i].variable_name,
                userVarUpdateA.variable_name,
                "GetItemByIndex should return correct UserVariableUpdate",
            )

            i += 1

        with pytest.raises(Exception):
            userVarUpdate2: "UserVariableUpdate" = userVarUpdateColl[userVarUpdateColl.count]

    # endregion

    # region UserVariables
    def test_UserVariables(self):
        userVarDefn: "UserVariableDefinition" = EarlyBoundTests.AG_VA.options.user_variables.add("test1")
        userVarDefn.unit_dimension = "DistanceUnit"
        Assert.assertEqual("DistanceUnit", userVarDefn.unit_dimension)

        initialState: "MCSInitialState" = clr.CastAs(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.INITIAL_STATE, "test", "-"), MCSInitialState
        )
        Assert.assertEqual("test1", initialState.user_variables[0].variable_name)
        Assert.assertEqual(0.001, initialState.user_variables[0].variable_value)
        initialState.user_variables[0].variable_value = 2
        Assert.assertEqual(2, initialState.user_variables[0].variable_value)
        Assert.assertFalse(initialState.user_variables[0].control_parameters_available)
        self.TestUserVariableCollection(initialState.user_variables)

        launch: "MCSLaunch" = clr.CastAs(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.LAUNCH, "launch1", "-"), MCSLaunch
        )
        Assert.assertEqual("test1", launch.user_variables[0].variable_name)
        Assert.assertEqual(0.001, launch.user_variables[0].variable_value)
        launch.user_variables[0].variable_value = 3
        Assert.assertEqual(3, launch.user_variables[0].variable_value)
        Assert.assertFalse(launch.user_variables[0].control_parameters_available)
        self.TestUserVariableCollection(launch.user_variables)

        follow: "MCSFollow" = clr.CastAs(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.FOLLOW, "follow1", "-"), MCSFollow
        )
        Assert.assertEqual("test1", follow.user_variables[0].variable_name)
        Assert.assertEqual(0.001, follow.user_variables[0].variable_value)
        follow.user_variables[0].variable_value = 4
        Assert.assertEqual(4, follow.user_variables[0].variable_value)
        Assert.assertFalse(follow.user_variables[0].control_parameters_available)
        self.TestUserVariableCollection(follow.user_variables)

        update: "MCSUpdate" = clr.CastAs(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.UPDATE, "update1", "-"), MCSUpdate
        )
        Assert.assertEqual("test1", update.user_variables[0].variable_name)
        Assert.assertEqual("DistanceUnit", update.user_variables[0].unit_dimension)
        update.user_variables[0].variable_action = UpdateAction.ADD_VALUE
        Assert.assertEqual(UpdateAction.ADD_VALUE, update.user_variables[0].variable_action)
        self.TestUserVariableUpdateCollection(update.user_variables)

        update.user_variables[0].variable_action = UpdateAction.NO_CHANGE
        Assert.assertEqual(UpdateAction.NO_CHANGE, update.user_variables[0].variable_action)

        update.user_variables[0].variable_action = UpdateAction.SET_TO_NEW_VALUE
        Assert.assertEqual(UpdateAction.SET_TO_NEW_VALUE, update.user_variables[0].variable_action)

        update.user_variables[0].variable_action = UpdateAction.SUBTRACT_VALUE
        Assert.assertEqual(UpdateAction.SUBTRACT_VALUE, update.user_variables[0].variable_action)

        Assert.assertEqual("DistanceUnit", update.user_variables[0].unit_dimension)
        Assert.assertEqual(0, update.user_variables[0].variable_value)
        update.user_variables[0].variable_value = 10
        Assert.assertEqual(10, update.user_variables[0].variable_value)
        Assert.assertFalse(update.user_variables[0].control_parameters_available)

        ts: "MCSTargetSequence" = clr.CastAs(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "ts1", "-"), MCSTargetSequence
        )
        initState2: "MCSInitialState" = clr.CastAs(
            ts.segments.insert_copy(IMCSSegment(initialState), "-"), MCSInitialState
        )
        launch2: "MCSLaunch" = clr.CastAs(ts.segments.insert_copy(IMCSSegment(launch), "-"), MCSLaunch)
        follow2: "MCSFollow" = clr.CastAs(ts.segments.insert_copy(IMCSSegment(follow), "-"), MCSFollow)
        update2: "MCSUpdate" = clr.CastAs(ts.segments.insert_copy(IMCSSegment(update), "-"), MCSUpdate)

        Assert.assertTrue(initState2.user_variables[0].control_parameters_available)
        initState2.user_variables[0].enable_control_parameter()
        Assert.assertTrue(initState2.user_variables[0].is_control_parameter_enabled())
        Assert.assertEqual(1, (ProfileDifferentialCorrector(ts.profiles[0])).control_parameters.count)
        initState2.user_variables[0].disable_control_parameter()
        Assert.assertFalse(initState2.user_variables[0].is_control_parameter_enabled())
        Assert.assertEqual(0, (ProfileDifferentialCorrector(ts.profiles[0])).control_parameters.count)

        Assert.assertTrue(launch2.user_variables[0].control_parameters_available)
        launch2.user_variables[0].enable_control_parameter()
        Assert.assertTrue(launch2.user_variables[0].is_control_parameter_enabled())
        Assert.assertEqual(1, (ProfileDifferentialCorrector(ts.profiles[0])).control_parameters.count)
        launch2.user_variables[0].disable_control_parameter()
        Assert.assertFalse(launch2.user_variables[0].is_control_parameter_enabled())
        Assert.assertEqual(0, (ProfileDifferentialCorrector(ts.profiles[0])).control_parameters.count)

        Assert.assertTrue(follow2.user_variables[0].control_parameters_available)
        follow2.user_variables[0].enable_control_parameter()
        Assert.assertTrue(follow2.user_variables[0].is_control_parameter_enabled())
        Assert.assertEqual(1, (ProfileDifferentialCorrector(ts.profiles[0])).control_parameters.count)
        follow2.user_variables[0].disable_control_parameter()
        Assert.assertFalse(follow2.user_variables[0].is_control_parameter_enabled())
        Assert.assertEqual(0, (ProfileDifferentialCorrector(ts.profiles[0])).control_parameters.count)

        Assert.assertTrue(update2.user_variables[0].control_parameters_available)
        update2.user_variables[0].enable_control_parameter()
        Assert.assertTrue(update2.user_variables[0].is_control_parameter_enabled())
        Assert.assertEqual(1, (ProfileDifferentialCorrector(ts.profiles[0])).control_parameters.count)
        update2.user_variables[0].disable_control_parameter()
        Assert.assertFalse(update2.user_variables[0].is_control_parameter_enabled())
        Assert.assertEqual(0, (ProfileDifferentialCorrector(ts.profiles[0])).control_parameters.count)
        EarlyBoundTests.AG_VA.main_sequence.remove_all()

        self.TestUserVariableDefinitionCollection(EarlyBoundTests.AG_VA.options.user_variables)

    # endregion

    # region SegCollections
    def test_SegCollections(self):
        #
        #  MCSSegmentCollection
        #

        mcsSegColl: "MCSSegmentCollection" = EarlyBoundTests.AG_VA.main_sequence

        GatorHelper.TestRuntimeTypeInfo(mcsSegColl)

        initialSegCount: int = mcsSegColl.count

        mcsSegment: "IMCSSegment"

        for mcsSegment in mcsSegColl:
            compInfo: "IComponentInfo" = clr.CastAs(mcsSegment, IComponentInfo)
            compInfoB: "IComponentInfo" = clr.CastAs(mcsSegColl.get_item_by_name(compInfo.name), IComponentInfo)
            TestBase.logger.WriteLine5("Segment name: {0}", compInfoB.name)
            Assert.assertIsNotNone(compInfo, "compInfo should not be null")
            Assert.assertIsNotNone(compInfoB, "compInfoB should not be null")
            Assert.assertEqual(
                compInfo.name,
                compInfoB.name,
                "Indexing collection using propget and GetItemByName should yield same ComponentInfo.",
            )
            TestBase.logger.WriteLine5("Segment name: {0}", compInfo.name)

        i: int = 0
        while i < mcsSegColl.count:
            compInfo: "IComponentInfo" = IComponentInfo(mcsSegColl[i])
            compInfoB: "IComponentInfo" = IComponentInfo(mcsSegColl.get_item_by_index(i))
            Assert.assertIsNotNone(compInfo, "compInfo should not be null")
            Assert.assertIsNotNone(compInfoB, "compInfoB should not be null")
            Assert.assertEqual(
                compInfo.name,
                compInfoB.name,
                "Indexing collection using propget and GetItemByIndex should yield same ComponentInfo.",
            )
            TestBase.logger.WriteLine5("Segment name: {0}", compInfo.name)

            i += 1

        with pytest.raises(Exception, match=RegexSubstringMatch("not found")):
            compInfo: "IComponentInfo" = IComponentInfo(mcsSegColl.get_item_by_index(mcsSegColl.count))
        with pytest.raises(Exception, match=RegexSubstringMatch("value was not found")):
            compInfo: "IComponentInfo" = IComponentInfo(mcsSegColl.get_item_by_name("Bogus"))

        mcsSegColl.insert(SegmentType.BACKWARD_SEQUENCE, "Seg1", "-")
        mcsSegColl.insert(SegmentType.BACKWARD_SEQUENCE, "Seg2", "Seg1")
        mcsSegColl.insert(SegmentType.BACKWARD_SEQUENCE, "Seg3", "Seg2")
        Assert.assertEqual((initialSegCount + 3), mcsSegColl.count, "count1 is wrong")

        mcsSegColl.insert_by_name("Launch", "Seg2")
        Assert.assertEqual((initialSegCount + 4), mcsSegColl.count, "count1a is wrong")
        mcsSegColl.remove("Launch")
        Assert.assertEqual((initialSegCount + 3), mcsSegColl.count, "count1b is wrong")

        with pytest.raises(Exception):
            mcsSegColl.insert_by_name("Launch", "BogusSeg")

        with pytest.raises(Exception):
            mcsSegColl.insert_by_name("LaunchBogus", "Seg2")

        mcsSegColl.remove("Seg2")
        Assert.assertEqual((initialSegCount + 2), mcsSegColl.count, "count2 is wrong")

        with pytest.raises(Exception):
            mcsSegColl.remove("BogusSeg")

        with pytest.raises(Exception):
            mcsSegColl.remove("-")

        mcsSegColl.remove_all()
        Assert.assertEqual(1, mcsSegColl.count, "count should be 1")  # End of Sequence segment should remain.

        #
        #  AutomaticSequenceCollection
        #

        autoSeqColl: "AutomaticSequenceCollection" = EarlyBoundTests.AG_VA.auto_sequence
        Assert.assertEqual(1, autoSeqColl.count, "AutoSeq count should be 1")

        autoSeqColl.add("AutoSeq1")
        autoSeqColl.add("AutoSeq2")
        Assert.assertEqual(3, autoSeqColl.count, "AutoSeq count should be 3")

        i: int = 0
        while i < autoSeqColl.count:
            as1: "AutomaticSequence" = autoSeqColl[i]
            as1b: "AutomaticSequence" = autoSeqColl.get_item_by_index(i)
            Assert.assertEqual(
                as1.name, as1b.name, "Indexing collection with propget and GetItemByIndex should return same AutoSeq"
            )

            i += 1

        as2: "AutomaticSequence" = autoSeqColl["Stop"]

        as3: "AutomaticSequence"

        for as3 in autoSeqColl:
            name: str = as3.name
            as3b: "AutomaticSequence" = autoSeqColl.get_item_by_name(name)
            Assert.assertEqual(
                as3.name, as3b.name, "Indexing collection with propget and GetItemByName should return same AutoSeq"
            )

        with pytest.raises(Exception):
            as4: "AutomaticSequence" = autoSeqColl[3]
        with pytest.raises(Exception, match=RegexSubstringMatch("Index Out of Range")):
            as4a: "AutomaticSequence" = autoSeqColl.get_item_by_index(3)

        with pytest.raises(Exception):
            as5: "AutomaticSequence" = autoSeqColl["Bogus"]
        with pytest.raises(Exception, match=RegexSubstringMatch("Item specified by ItemOrName could not be found")):
            as5a: "AutomaticSequence" = autoSeqColl.get_item_by_name("Bogus")

        bFirstTime: bool = True
        autoSeq: "AutomaticSequence"
        for autoSeq in autoSeqColl:
            if not bFirstTime:
                # The first sequence is read only
                autoSeq.name = "MyAutoSeqName"
                Assert.assertEqual("MyAutoSeqName", autoSeq.name, "unexpected autoSeq.Name")
                autoSeq.user_comment = "MyAutoSeqUserComment"
                Assert.assertEqual("MyAutoSeqUserComment", autoSeq.user_comment, "unexpected autoSeq.UserComment")

            bFirstTime = False

            autoSeqColl2: "MCSSegmentCollection" = autoSeq.sequence

        autoSeqColl.remove(1)
        Assert.assertEqual(2, autoSeqColl.count)

        with pytest.raises(Exception):
            autoSeqColl.remove(2)

        with pytest.raises(Exception):
            autoSeqColl.remove("Bogus")

        copyAutoSeq: "AutomaticSequence" = autoSeqColl[0].make_copy("MyCopyName")
        Assert.assertEqual("MyCopyName", copyAutoSeq.name, "unexpected MyCopyName")

        autoSeqColl.remove("MyAutoSeqName")
        Assert.assertEqual(2, autoSeqColl.count, "AutoSeq count should be 2")

        GatorHelper.TestRuntimeTypeInfo(mcsSegColl)

        TestBase.LoadTestScenario(Path.Combine("AstrogatorTests", "AstrogatorTests.sc"))
        EarlyBoundTests.AG_SAT = Satellite(TestBase.Application.current_scenario.children["Satellite1"])
        EarlyBoundTests.AG_SAT.set_propagator_type(PropagatorType.ASTROGATOR)
        EarlyBoundTests.AG_VA = MCSDriver(EarlyBoundTests.AG_SAT.propagator)

    # endregion

    # region NestedTargetSequence
    def test_NestedTargetSequence(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - NestedTargetSequence START")
        ts1: "MCSTargetSequence" = clr.CastAs(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Tg1", "-"), MCSTargetSequence
        )
        ts2: "MCSTargetSequence" = clr.CastAs(
            ts1.segments.insert(SegmentType.TARGET_SEQUENCE, "Tg2", "-"), MCSTargetSequence
        )
        launch: "MCSLaunch" = clr.CastAs(ts2.segments.insert(SegmentType.LAUNCH, "Launch", "-"), MCSLaunch)
        launch.enable_control_parameter(ControlLaunch.EPOCH)
        EarlyBoundTests.AG_VA.options.promote_controls = True
        dc: "ProfileDifferentialCorrector" = clr.CastAs(
            ts1.profiles["Differential Corrector"], ProfileDifferentialCorrector
        )
        cp: "DifferentialCorrectorControl" = dc.control_parameters.get_control_by_paths("Tg2.Launch", "Launch.Epoch")
        Assert.assertEqual("Launch.Epoch", cp.name)
        EarlyBoundTests.AG_VA.options.promote_controls = False

        with pytest.raises(Exception):
            cp = dc.control_parameters.get_control_by_paths("Tg2.Launch", "Launch.Epoch")

        try:
            seg: "IMCSSegment" = ts2.segments["SegBogus"]
            Assert.fail("SegBogus should not exist and should throw an exception.")

        except Exception as e:
            # Expected exception
            msg: str = str(e)
            Assert.assertEqual("Segment specified by Index value was not found.", msg)
            TestBase.logger.WriteLine(msg)

        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - NestedTargetSequence END")

    # endregion

    # region InitialState
    def test_InitialState(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - InitialState START")
        initState: "MCSInitialState" = MCSInitialState(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.INITIAL_STATE, "InitState", "Propagate")
        )
        GatorHelper.TestInitialState(initState, False, TestBase.Application)
        GatorHelper.TestRuntimeTypeInfo(initState)
        self.TestSegment(clr.CastAs(initState, IMCSSegment))
        oInitState: "IMCSSegment" = EarlyBoundTests.AG_VA.main_sequence[0]

        GatorHelper.TestOrbitState(oInitState.initial_state)

        osEFFrame1: "State" = oInitState.initial_state.get_in_frame_name("CentralBody/Earth Fixed")
        Assert.assertIsNotNone(osEFFrame1)
        GatorHelper.TestOrbitState(osEFFrame1)

        GatorHelper.TestOrbitState(oInitState.run())
        osEFFrame2: "State" = oInitState.run().get_in_frame_name("CentralBody/Earth Fixed")
        Assert.assertIsNotNone(osEFFrame2)
        GatorHelper.TestOrbitState(osEFFrame2)

        GatorHelper.TestRuntimeTypeInfo(initState)

        EarlyBoundTests.AG_VA.main_sequence.remove("InitState")

        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - InitialState END")

    # endregion

    # region Propagate
    def test_Propagate(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Propagate START")
        propagate: "MCSPropagate" = MCSPropagate(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.PROPAGATE, "Prop1", "Propagate")
        )
        GatorHelper.TestPropagate(propagate, False)
        self.TestSegment(clr.CastAs(propagate, IMCSSegment))
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Propagate END")

    # endregion

    # region TestStopping
    def test_TestStopping(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - TestStopping START")
        propagate: "MCSPropagate" = MCSPropagate(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.PROPAGATE, "Prop1", "Propagate")
        )
        segment: "IMCSSegment" = clr.CastAs(propagate, IMCSSegment)
        self.TestSegment(segment)
        Assert.assertEqual(SegmentType.PROPAGATE, segment.type)
        propagate.propagator_name = "Earth Point Mass"
        Assert.assertEqual("Earth Point Mass", propagate.propagator_name)

        sc1: "AccessStoppingCondition" = AccessStoppingCondition(propagate.stopping_conditions.add("Access").properties)

        temp1: "AccessStoppingCondition" = AccessStoppingCondition(propagate.stopping_conditions["Access"].properties)
        Assert.assertEqual((IComponentInfo(sc1)).name, (IComponentInfo(temp1)).name)

        sc1.criterion = AccessCriterion.GAIN
        Assert.assertEqual(AccessCriterion.GAIN, sc1.criterion)
        sc1.criterion = AccessCriterion.LOSE
        Assert.assertEqual(AccessCriterion.LOSE, sc1.criterion)
        sc1.criterion = AccessCriterion.EITHER
        Assert.assertEqual(AccessCriterion.EITHER, sc1.criterion)

        sc1.set_base_selection(BaseSelection.SPECIFY)
        Assert.assertEqual(BaseSelection.SPECIFY, sc1.base_selection_type, "wrong BaseSelectionType")
        sc1.base_selection.bind_to_object("Satellite/Satellite1")
        Assert.assertEqual("Satellite/Satellite1", sc1.base_selection.name)

        sc1.target_object.bind_to_object("Facility/Facility1")
        Assert.assertEqual("Facility/Facility1", sc1.target_object.name)
        sc1.target_object.bind_to_object("Star/Star1")
        Assert.assertEqual("Star/Star1", sc1.target_object.name)

        with pytest.raises(Exception):
            sc1.base_selection.bind_to_object("Planet/Planet1")

        sc1.target_object.bind_to_object("Facility/Facility1")
        sc1.base_selection.bind_to_object("Planet/Planet1")
        with pytest.raises(Exception):
            sc1.target_object.bind_to_object("Star/Star1")

        sc1.base_selection.bind_to_object("Aircraft/Boing737")

        sc1.use_light_time_delay = False
        Assert.assertFalse(sc1.use_light_time_delay)
        sc1.use_light_time_delay = True
        Assert.assertTrue(sc1.use_light_time_delay)

        sc1.clock_host = IvClockHost.TARGET
        Assert.assertEqual(IvClockHost.TARGET, sc1.clock_host)
        sc1.clock_host = IvClockHost.BASE
        Assert.assertEqual(IvClockHost.BASE, sc1.clock_host)

        sc1.base_selection.bind_to_object("Satellite/Satellite1")
        with pytest.raises(Exception):
            sc1.clock_host = IvClockHost.BASE

        sc1.base_selection.bind_to_object("Planet/Planet1")
        with pytest.raises(Exception):
            sc1.clock_host = IvClockHost.BASE

        sc1.base_selection.bind_to_object("Aircraft/Boing737")
        sc1.target_object.bind_to_object("Satellite/Satellite1")
        with pytest.raises(Exception):
            sc1.clock_host = IvClockHost.BASE

        sc1.target_object.bind_to_object("Planet/Planet1")
        with pytest.raises(Exception):
            sc1.clock_host = IvClockHost.BASE

        sc1.target_object.bind_to_object("Facility/Facility1")

        sc1.signal_sense = IvTimeSense.RECEIVE
        Assert.assertEqual(IvTimeSense.RECEIVE, sc1.signal_sense)
        sc1.signal_sense = IvTimeSense.TRANSMIT
        Assert.assertEqual(IvTimeSense.TRANSMIT, sc1.signal_sense)

        sc1.time_convergence = 1.11e-05
        Assert.assertEqual(1.11e-05, sc1.time_convergence)

        sc1.aberration_type = AberrationType.NONE
        Assert.assertEqual(AberrationType.NONE, sc1.aberration_type)
        sc1.aberration_type = AberrationType.ANNUAL
        Assert.assertEqual(AberrationType.ANNUAL, sc1.aberration_type)
        sc1.aberration_type = AberrationType.TOTAL
        Assert.assertEqual(AberrationType.TOTAL, sc1.aberration_type)

        sc1.time_delay_convergence_tolerance = 1
        Assert.assertEqual(1, sc1.time_delay_convergence_tolerance)

        Assert.assertEqual(0, sc1.before_conditions.count, "incorrect BeforeConditions Count")

        constraintCollection: "ConstraintCollection" = sc1.constraints

        sc1.inherited = False
        Assert.assertFalse(sc1.inherited)
        sc1.inherited = True
        Assert.assertTrue(sc1.inherited)

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            sc1.max_trip_times = 10001

        sc1.repeat_count = 2
        Assert.assertEqual(2, sc1.repeat_count)
        sc1.repeat_count = 1
        Assert.assertEqual(1, sc1.repeat_count)

        sc1.sequence = "Stop"
        Assert.assertEqual("Stop", sc1.sequence)

        sc1.base_selection.bind_to_object("Satellite/Satellite1")

        sc: "LightingStoppingCondition" = LightingStoppingCondition(
            propagate.stopping_conditions.add("Lighting").properties
        )
        temp: "LightingStoppingCondition" = LightingStoppingCondition(
            propagate.stopping_conditions["Lighting"].properties
        )

        scc: "StoppingConditionCollection" = sc.before_conditions
        constraintCollection2: "ConstraintCollection" = sc.constraints

        sc.eclipsing_bodies_list_source = EclipsingBodiesSource.USER_DEFINED
        Assert.assertEqual(EclipsingBodiesSource.USER_DEFINED, sc.eclipsing_bodies_list_source)
        sc.add_eclipsing_body("Sun")
        with pytest.raises(Exception):
            sc.add_eclipsing_body("Bogus")

        assigned = sc.eclipsing_bodies
        i: int = 0
        while i < Array.Length(assigned):
            TestBase.logger.WriteLine2(assigned[i])

            i += 1

        sc.remove_eclipsing_body("Sun")
        with pytest.raises(Exception):
            sc.remove_eclipsing_body("Bogus")

        available = sc.available_eclipsing_bodies
        i: int = 0
        while i < Array.Length(available):
            TestBase.logger.WriteLine2(available[i])

            i += 1

        sc.inherited = True
        Assert.assertTrue(sc.inherited)

        with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
            sc.max_trip_times = 10001.0

        sc.repeat_count = 1.0
        Assert.assertEqual(1.0, sc.repeat_count)

        sc.sequence = "Stop"
        Assert.assertEqual("Stop", sc.sequence)

        sct: "StoppingConditionType" = sc.stopping_condition_type

        Assert.assertEqual((IComponentInfo(sc)).name, (IComponentInfo(temp)).name)
        sc.condition = LightingCondition.CRITERION_ENTER_DIRECT_SUN
        Assert.assertEqual(LightingCondition.CRITERION_ENTER_DIRECT_SUN, sc.condition)
        sc.condition = LightingCondition.CRITERION_EXIT_DIRECT_SUN
        Assert.assertEqual(LightingCondition.CRITERION_EXIT_DIRECT_SUN, sc.condition)
        sc.condition = LightingCondition.CRITERION_ENTER_UMBRA
        Assert.assertEqual(LightingCondition.CRITERION_ENTER_UMBRA, sc.condition)
        sc.condition = LightingCondition.CRITERION_EXIT_UMBRA
        Assert.assertEqual(LightingCondition.CRITERION_EXIT_UMBRA, sc.condition)

        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - TestStopping END")

    # endregion

    # region Sequence
    def test_Sequence(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Sequence START")
        ts: "IMCSSequence" = IMCSSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.SEQUENCE, "Sequence1", "Propagate")
        )
        GatorHelper.TestSequence(ts, SegmentType.SEQUENCE, False)
        self.TestSegment(clr.CastAs(ts, IMCSSegment))
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Sequence END")

    # endregion

    # region BackwardSequence
    def test_BackwardSequence(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - BackwardSequence START")
        ts: "MCSBackwardSequence" = MCSBackwardSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.BACKWARD_SEQUENCE, "BackwardsSequence", "Propagate")
        )
        GatorHelper.TestSequence(ts, SegmentType.BACKWARD_SEQUENCE, False)
        GatorHelper.TestRuntimeTypeInfo(ts)
        self.TestSegment(clr.CastAs(ts, IMCSSegment))
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - BackwardSequence END")

    # endregion

    # region Launch
    def test_Launch(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Launch START")
        launch: "MCSLaunch" = MCSLaunch(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.LAUNCH, "Launcher", "Propagate")
        )
        GatorHelper.TestLaunch(launch, False)
        self.TestSegment(clr.CastAs(launch, IMCSSegment))
        EarlyBoundTests.AG_VA.main_sequence.remove("Launcher")
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Launch END")

    # endregion

    # region Follow
    def test_Follow(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Follow START")
        follow: "MCSFollow" = MCSFollow(EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.FOLLOW, "Follow", "-"))
        follow.leader.bind_to_object("Missile/Missile1")
        Assert.assertEqual("Missile/Missile1", follow.leader.name)
        Assert.assertIsNotNone(follow.leader.linked_object)
        self.TestSegment(clr.CastAs(follow, IMCSSegment))

        follow.x_offset = 1
        Assert.assertEqual(1, follow.x_offset)
        follow.y_offset = 2
        Assert.assertEqual(2, follow.y_offset)
        follow.z_offset = 3
        Assert.assertEqual(3, follow.z_offset)

        GatorHelper.TestSpaceCraftParameters(follow.spacecraft_parameters, False)
        GatorHelper.TestFuelTank(follow.fuel_tank, False, False)

        GatorHelper.TestStoppingConditionCollection(follow.separation_conditions)
        GatorHelper.TestStoppingConditionCollection(follow.joining_conditions)

        follow.joining_type = FollowJoin.AT_BEGINNING
        Assert.assertEqual(FollowJoin.AT_BEGINNING, follow.joining_type)
        follow.joining_type = FollowJoin.AT_END
        Assert.assertEqual(follow.joining_type, FollowJoin.AT_END)
        follow.joining_type = FollowJoin.AT_FINAL_EPOCH_OF_PREVIOUS_SEG
        Assert.assertEqual(FollowJoin.AT_FINAL_EPOCH_OF_PREVIOUS_SEG, follow.joining_type)
        follow.joining_type = FollowJoin.SPECIFY
        Assert.assertEqual(FollowJoin.SPECIFY, follow.joining_type)

        follow.separation_type = FollowSeparation.AT_END_OF_LEADERS_EPHEMERIS
        Assert.assertEqual(FollowSeparation.AT_END_OF_LEADERS_EPHEMERIS, follow.separation_type)
        follow.separation_type = FollowSeparation.SPECIFY
        Assert.assertEqual(FollowSeparation.SPECIFY, follow.separation_type)

        follow.spacecraft_and_fuel_tank_type = FollowSpacecraftAndFuelTank.INHERIT
        Assert.assertEqual(FollowSpacecraftAndFuelTank.INHERIT, follow.spacecraft_and_fuel_tank_type)
        follow.spacecraft_and_fuel_tank_type = FollowSpacecraftAndFuelTank.SPECIFY
        Assert.assertEqual(FollowSpacecraftAndFuelTank.SPECIFY, follow.spacecraft_and_fuel_tank_type)

        try:
            follow.spacecraft_and_fuel_tank_type = FollowSpacecraftAndFuelTank.LEADER
            Assert.fail("Setting spacecraft config type to leader is invalid for non Astrogator satellites.")

        except Exception as ex:
            Assert.assertEqual(
                "Enumeration, must be in {Inherit Configuration From Previous Segment, Specify Configuration}", str(ex)
            )

        # in order to set to inherit from leader, need an astrogator satellite to be the leader
        leader: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "AstgLeader57325"), Satellite
        )
        leader.set_propagator_type(PropagatorType.ASTROGATOR)
        follow.leader.bind_to_object((ISTKObject(leader)).path)
        Assert.assertEqual(follow.leader.name, "Satellite/AstgLeader57325")

        follow.spacecraft_and_fuel_tank_type = FollowSpacecraftAndFuelTank.LEADER
        Assert.assertEqual(FollowSpacecraftAndFuelTank.LEADER, follow.spacecraft_and_fuel_tank_type)
        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "AstgLeader57325")

        EarlyBoundTests.AG_VA.main_sequence.remove("Follow")

        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Follow END")

    # endregion

    # region Maneuver
    def test_Maneuver(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Maneuver START")
        maneuver: "MCSManeuver" = MCSManeuver(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.MANEUVER, "Man1", "-")
        )
        self.TestSegment(clr.CastAs(maneuver, IMCSSegment))
        GatorHelper.TestManeuver(maneuver, False)
        GatorHelper.TestRuntimeTypeInfo(maneuver)
        EarlyBoundTests.AG_VA.main_sequence.remove("Man1")
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Maneuver END")

    # endregion

    # region Maneuver_OptimalFinite
    def test_Maneuver_OptimalFinite(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Maneuver_OptimalFinite START")
        if (((self.Target != TestTarget.eStkX)) and ((self.Target != TestTarget.eStkNoGfx))) and (
            (self.Target != TestTarget.eStkRuntimeNoGfx)
        ):
            maneuver: "MCSManeuver" = MCSManeuver(
                EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.MANEUVER, "Man2", "-")
            )
            self.TestSegment(clr.CastAs(maneuver, IMCSSegment))
            GatorHelper.m_root = TestBase.Application
            GatorHelper.TestManeuver_OptimalFinite(maneuver, False, TestBase.Application)
            GatorHelper.TestRuntimeTypeInfo(maneuver)
            EarlyBoundTests.AG_VA.main_sequence.remove("Man2")

        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Maneuver_OptimalFinite END")

    # endregion

    # region Hold
    def test_Hold(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Hold START")
        hold: "MCSHold" = MCSHold(EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.HOLD, "Holder1", "-"))
        self.TestSegment(clr.CastAs(hold, IMCSSegment))
        GatorHelper.TestRuntimeTypeInfo(hold)

        hold.min_propagation_time = 0
        Assert.assertEqual(0, hold.min_propagation_time)
        hold.max_propagation_time = 2
        Assert.assertEqual(2, hold.max_propagation_time)
        hold.enable_warning_message = False
        Assert.assertFalse(hold.enable_warning_message)
        hold.override_max_propagation_time = True
        Assert.assertTrue(hold.override_max_propagation_time)
        hold.override_max_propagation_time = False
        Assert.assertFalse(hold.override_max_propagation_time)
        hold.enable_max_propagation_time = False
        Assert.assertFalse(hold.enable_max_propagation_time)

        hold.should_stop_for_initially_surpassed_epoch_stopping_conditions = True
        Assert.assertTrue(hold.should_stop_for_initially_surpassed_epoch_stopping_conditions)
        hold.should_stop_for_initially_surpassed_epoch_stopping_conditions = False
        Assert.assertFalse(hold.should_stop_for_initially_surpassed_epoch_stopping_conditions)

        hold.enable_hold_attitude = True
        Assert.assertTrue(hold.enable_hold_attitude)
        hold.enable_hold_attitude = False
        Assert.assertFalse(hold.enable_hold_attitude)
        hold.hold_frame_name = "CentralBody/Earth Mean of Date"
        Assert.assertEqual("CentralBody/Earth Mean_of_Date", hold.hold_frame_name)
        hold.step_size = 2
        Assert.assertEqual(2, hold.step_size)
        GatorHelper.TestStoppingConditionCollection(hold.stopping_conditions)

        Assert.assertFalse(hold.control_parameters_available)
        Assert.assertFalse(hold.is_control_parameter_enabled(ControlAdvanced.PROPAGATE_MAX_PROPATION_TIME))
        with pytest.raises(Exception):
            hold.enable_control_parameter(ControlAdvanced.PROPAGATE_MAX_PROPATION_TIME)
        with pytest.raises(Exception):
            hold.disable_control_parameter(ControlAdvanced.PROPAGATE_MAX_PROPATION_TIME)

        EarlyBoundTests.AG_VA.main_sequence.remove("Holder1")

        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Hold END")

    # endregion

    # region Update
    def test_Update(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Update START")
        update: "MCSUpdate" = MCSUpdate(EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.UPDATE, "Updater1", "-"))
        GatorHelper.TestUpdate(update, False)
        self.TestSegment(clr.CastAs(update, IMCSSegment))
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Update END")

    # endregion

    # region ReturnSegment
    def test_ReturnSegment(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Return START")
        target: "MCSTargetSequence" = MCSTargetSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "target", "-")
        )
        self.TestSegment(clr.CastAs(target, IMCSSegment))

        ret: "MCSReturn" = MCSReturn(target.segments.insert(SegmentType.RETURN, "returner1", "-"))
        self.TestSegment(clr.CastAs(ret, IMCSSegment))
        GatorHelper.TestRuntimeTypeInfo(ret)

        ret.return_control_to_parent_sequence = ReturnControl.DISABLE
        Assert.assertEqual(ReturnControl.DISABLE, ret.return_control_to_parent_sequence)

        ret.return_control_to_parent_sequence = ReturnControl.ENABLE
        Assert.assertEqual(ReturnControl.ENABLE, ret.return_control_to_parent_sequence)

        ret.return_control_to_parent_sequence = ReturnControl.ENABLE_EXCEPT_PROFILES_BYPASS
        Assert.assertEqual(ReturnControl.ENABLE_EXCEPT_PROFILES_BYPASS, ret.return_control_to_parent_sequence)
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Return END")

    # endregion

    # region Stop
    def test_Stop(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Stop START")

        mcsSegColl: "MCSSegmentCollection" = EarlyBoundTests.AG_VA.main_sequence
        mcsSegment: "IMCSSegment"
        for mcsSegment in mcsSegColl:
            compInfo: "IComponentInfo" = clr.CastAs(mcsSegment, IComponentInfo)
            Assert.assertIsNotNone(compInfo, "compInfo should not be null")
            TestBase.logger.WriteLine5("Segment name: {0}", compInfo.name)
            TestBase.logger.WriteLine6("Segment type: {0}", mcsSegment.type)
            if compInfo.name == "-":
                end: "MCSEnd" = clr.CastAs(compInfo, MCSEnd)
                GatorHelper.TestRuntimeTypeInfo(end)
                Assert.assertIsNotNone(end)

                GatorHelper.TestRuntimeTypeInfo(end)
                STKUtilHelper.TestComponent(clr.CastAs(end, IComponentInfo), False)

                self.TestSegment(clr.CastAs(end, IMCSSegment))

                # IComponentInfo
                compCopy: "IComponentInfo" = compInfo
                oldName: str = compCopy.name
                oldUserComment: str = compCopy.user_comment
                compCopy.name = "TestName"
                Assert.assertEqual("TestName", compCopy.name)
                compCopy.user_comment = "UserComment"
                Assert.assertEqual("UserComment", compCopy.user_comment)
                desc: str = compCopy.description
                readOnly: bool = compCopy.is_read_only()
                compCopy.name = oldName
                compCopy.user_comment = oldUserComment

        stop: "MCSStop" = MCSStop(EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.STOP, "stop1", "-"))
        self.TestSegment(clr.CastAs(stop, IMCSSegment))
        GatorHelper.TestRuntimeTypeInfo(stop)

        mcsSegment: "IMCSSegment"

        for mcsSegment in mcsSegColl:
            compInfo: "IComponentInfo" = clr.CastAs(mcsSegment, IComponentInfo)
            Assert.assertIsNotNone(compInfo, "compInfo should not be null")
            TestBase.logger.WriteLine5("Segment name: {0}", compInfo.name)

        stop.enabled = True
        Assert.assertTrue(stop.enabled)
        stop.enabled = False
        Assert.assertFalse(stop.enabled)
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Stop END")

    # endregion

    # region TargetSequence
    def test_TargetSequence(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - TargetSequence START")
        ts: "MCSTargetSequence" = MCSTargetSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "ts1", "-")
        )
        GatorHelper.bIsStkX = (self.Target == TestTarget.eStkX) or (self.Target == TestTarget.eStkNoGfx)
        GatorHelper.m_root = TestBase.Application
        GatorHelper.TestTargetSequence(ts, False, TestBase.Application)
        GatorHelper.TestRuntimeTypeInfo(ts)
        self.TestSegment(clr.CastAs(ts, IMCSSegment))
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - TargetSequence END")

    # endregion

    # region TargetSequence_SequenceDeltaV
    def test_TargetSequence_SequenceDeltaV(self):
        ts: "MCSTargetSequence" = MCSTargetSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "ts2", "-")
        )
        seg: "IMCSSegment" = clr.CastAs(ts, IMCSSegment)

        sequenceDeltaV: "StateCalcSequenceDeltaV" = clr.CastAs(
            seg.results.add(r"Segments/Sequence DeltaV"), StateCalcSequenceDeltaV
        )
        with pytest.raises(Exception, match=RegexSubstringMatch("Invalid object specified")):
            sequenceDeltaV.sequence_name = "Bogus"
        sequenceDeltaV.sequence_name = "ts2"
        Assert.assertEqual("ts2", sequenceDeltaV.sequence_name)

        sequenceDeltaVSquared: "StateCalcSequenceDeltaVSquared" = clr.CastAs(
            seg.results.add(r"Segments/Sequence DeltaV Squared"), StateCalcSequenceDeltaVSquared
        )
        with pytest.raises(Exception, match=RegexSubstringMatch("Invalid object specified")):
            sequenceDeltaVSquared.sequence_name = "Bogus"
        sequenceDeltaVSquared.sequence_name = "ts2"
        Assert.assertEqual("ts2", sequenceDeltaVSquared.sequence_name)

        EarlyBoundTests.AG_VA.main_sequence.remove("ts2")

    # endregion

    # region TargetSequence_SetAllRunModes
    def test_TargetSequence_SetAllRunModes(self):
        ts: "MCSTargetSequence" = MCSTargetSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "ts2", "-")
        )

        profDC: "IProfile" = ts.profiles["Differential Corrector"]  # Iterate, Not Active, Run Once
        profGSS: "IProfile" = ts.profiles.add("Golden Section Search")  # Iterate, Not Active, Run Once
        profCMT: "IProfile" = ts.profiles.add("Change Maneuver Type")  # Active, Not Active
        profCP: "IProfile" = ts.profiles.add("Change Propagator")  # Active, Not Active

        # Initial state
        Assert.assertEqual(ProfileMode.ITERATE_ACTIVE, ts.set_all_profile_modes_to)
        Assert.assertEqual(ProfileMode.ITERATE, profDC.mode)
        Assert.assertEqual(ProfileMode.ITERATE, profGSS.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCMT.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCP.mode)

        ts.set_all_profile_modes_to = ProfileMode.RUN_ONCE
        Assert.assertEqual(ProfileMode.RUN_ONCE, ts.set_all_profile_modes_to)
        ts.set_all_profile_modes()
        Assert.assertEqual(ProfileMode.RUN_ONCE, profDC.mode)
        Assert.assertEqual(ProfileMode.RUN_ONCE, profGSS.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCMT.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCP.mode)

        ts.set_all_profile_modes_to = ProfileMode.NOT_ACTIVE
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, ts.set_all_profile_modes_to)
        ts.set_all_profile_modes()
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, profDC.mode)
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, profGSS.mode)
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, profCMT.mode)
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, profCP.mode)

        ts.set_all_profile_modes_to = ProfileMode.ITERATE_ACTIVE
        Assert.assertEqual(ProfileMode.ITERATE_ACTIVE, ts.set_all_profile_modes_to)
        ts.set_all_profile_modes()
        Assert.assertEqual(ProfileMode.ITERATE, profDC.mode)
        Assert.assertEqual(ProfileMode.ITERATE, profGSS.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCMT.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCP.mode)

        EarlyBoundTests.AG_VA.main_sequence.remove("ts2")

    # endregion

    # region MCSOptions_SetAllRunModes
    def test_MCSOptions_SetAllRunModes(self):
        ts: "MCSTargetSequence" = MCSTargetSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "ts2", "-")
        )

        profDC: "IProfile" = ts.profiles["Differential Corrector"]  # Iterate, Not Active, Run Once
        profGSS: "IProfile" = ts.profiles.add("Golden Section Search")  # Iterate, Not Active, Run Once
        profCMT: "IProfile" = ts.profiles.add("Change Maneuver Type")  # Active, Not Active
        profCP: "IProfile" = ts.profiles.add("Change Propagator")  # Active, Not Active

        # Initial state
        Assert.assertEqual(ProfileMode.ITERATE_ACTIVE, ts.set_all_profile_modes_to)
        Assert.assertEqual(ProfileMode.ITERATE, profDC.mode)
        Assert.assertEqual(ProfileMode.ITERATE, profGSS.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCMT.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCP.mode)

        EarlyBoundTests.AG_VA.set_all_profile_modes_to = ProfileMode.RUN_ONCE
        Assert.assertEqual(ProfileMode.RUN_ONCE, EarlyBoundTests.AG_VA.set_all_profile_modes_to)
        EarlyBoundTests.AG_VA.set_all_profile_modes()
        Assert.assertEqual(ProfileMode.RUN_ONCE, profDC.mode)
        Assert.assertEqual(ProfileMode.RUN_ONCE, profGSS.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCMT.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCP.mode)

        EarlyBoundTests.AG_VA.set_all_profile_modes_to = ProfileMode.NOT_ACTIVE
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, EarlyBoundTests.AG_VA.set_all_profile_modes_to)
        EarlyBoundTests.AG_VA.set_all_profile_modes()
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, profDC.mode)
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, profGSS.mode)
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, profCMT.mode)
        Assert.assertEqual(ProfileMode.NOT_ACTIVE, profCP.mode)

        EarlyBoundTests.AG_VA.set_all_profile_modes_to = ProfileMode.ITERATE_ACTIVE
        Assert.assertEqual(ProfileMode.ITERATE_ACTIVE, EarlyBoundTests.AG_VA.set_all_profile_modes_to)
        EarlyBoundTests.AG_VA.set_all_profile_modes()
        Assert.assertEqual(ProfileMode.ITERATE, profDC.mode)
        Assert.assertEqual(ProfileMode.ITERATE, profGSS.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCMT.mode)
        Assert.assertEqual(ProfileMode.ACTIVE, profCP.mode)

        EarlyBoundTests.AG_VA.main_sequence.remove("ts2")

    # endregion

    # region MCSOptions_SetAllTargetSequenceActions
    def test_MCSOptions_SetAllTargetSequenceActions(self):
        ts2: "MCSTargetSequence" = MCSTargetSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "ts2", "-")
        )
        ts3: "MCSTargetSequence" = MCSTargetSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "ts3", "-")
        )

        EarlyBoundTests.AG_VA.set_all_target_sequence_actions_to = TargetSequenceAction.RUN_NOMINAL_SEQUENCE
        Assert.assertEqual(
            TargetSequenceAction.RUN_NOMINAL_SEQUENCE, EarlyBoundTests.AG_VA.set_all_target_sequence_actions_to
        )
        EarlyBoundTests.AG_VA.set_all_sequence_actions()
        Assert.assertEqual(TargetSequenceAction.RUN_NOMINAL_SEQUENCE, ts2.action)
        Assert.assertEqual(TargetSequenceAction.RUN_NOMINAL_SEQUENCE, ts3.action)

        EarlyBoundTests.AG_VA.set_all_target_sequence_actions_to = TargetSequenceAction.RUN_ACTIVE_PROFILES
        Assert.assertEqual(
            TargetSequenceAction.RUN_ACTIVE_PROFILES, EarlyBoundTests.AG_VA.set_all_target_sequence_actions_to
        )
        EarlyBoundTests.AG_VA.set_all_sequence_actions()
        Assert.assertEqual(TargetSequenceAction.RUN_ACTIVE_PROFILES, ts2.action)
        Assert.assertEqual(TargetSequenceAction.RUN_ACTIVE_PROFILES, ts3.action)

        EarlyBoundTests.AG_VA.set_all_target_sequence_actions_to = TargetSequenceAction.RUN_ACTIVE_PROFILES_ONCE
        Assert.assertEqual(
            TargetSequenceAction.RUN_ACTIVE_PROFILES_ONCE, EarlyBoundTests.AG_VA.set_all_target_sequence_actions_to
        )
        EarlyBoundTests.AG_VA.set_all_sequence_actions()
        Assert.assertEqual(TargetSequenceAction.RUN_ACTIVE_PROFILES_ONCE, ts2.action)
        Assert.assertEqual(TargetSequenceAction.RUN_ACTIVE_PROFILES_ONCE, ts3.action)

        EarlyBoundTests.AG_VA.main_sequence.remove("ts2")
        EarlyBoundTests.AG_VA.main_sequence.remove("ts3")

    # endregion

    # region MoonMission
    def test_MoonMission(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - MoonMission START")
        TestBase.Application.close_scenario()
        TestBase.Application.new_scenario("Test")
        TestBase.Application.units_preferences.set_current_unit("DistanceUnit", "km")
        #
        scene: "Scenario" = Scenario(TestBase.Application.current_scenario)
        scene.start_time = "1 Jan 1993 00:00:00.00"
        scene.stop_time = "1 Jan 1994 00:00:00.00"
        if not TestBase.NoGraphicsMode:
            scene.animation_settings.start_time = "1 Jan 1993 00:00:00.00"
            scene.animation_settings.enable_anim_cycle_time = True
            scene.animation_settings.animation_end_loop_type = ScenarioEndLoopType.END_TIME
            scene.animation_settings.animation_cycle_time = "1 Jan 1994 00:00:00.00"
            (IAnimation(TestBase.Application)).rewind()

        else:
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                scene.animation_settings.start_time = "1 Jan 1993 00:00:00.00"

        #
        sun: "Planet" = Planet(TestBase.Application.current_scenario.children.new(STKObjectType.PLANET, "Sun"))
        sun.position_source = PlanetPositionSourceType.CENTRAL_BODY
        pos: "PlanetPositionCentralBody" = PlanetPositionCentralBody(sun.position_source_data)
        pos.rename_automatically = True
        pos.central_body = "Sun"
        #
        moon: "Planet" = Planet(TestBase.Application.current_scenario.children.new(STKObjectType.PLANET, "Moon"))
        moon.position_source = PlanetPositionSourceType.CENTRAL_BODY
        pos = PlanetPositionCentralBody(moon.position_source_data)
        pos.central_body = "Moon"
        #
        earth: "Planet" = Planet(TestBase.Application.current_scenario.children.new(STKObjectType.PLANET, "Earth"))
        earth.position_source = PlanetPositionSourceType.CENTRAL_BODY
        pos = PlanetPositionCentralBody(earth.position_source_data)
        pos.central_body = "Earth"

        #
        sat: "Satellite" = Satellite(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "LunarProbe")
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = MCSDriver(sat.propagator)
        driver.options.draw_trajectory_in_2d = True
        driver.options.draw_trajectory_in_3d = True
        driver.options.update_animation_time_for_all_objects = True
        if not TestBase.NoGraphicsMode:
            sat.graphics.set_attributes_type(VehicleGraphics2DAttributeType.BASIC)
            sat.graphics.pass_data.ground_track.set_lead_data_type(LeadTrailData.NONE)
            sat.graphics.pass_data.orbit.set_lead_data_type(LeadTrailData.ALL)
            sat.graphics_3d.satellite_pass.track_data.inherit_from_2d = True
            sat.graphics_3d.model.orbit_marker.marker_type = MarkerType.SHAPE
            markerData: "Graphics3DMarkerShape" = Graphics3DMarkerShape(sat.graphics_3d.model.orbit_marker.marker_data)
            markerData.style = MarkerShape3d.SHAPE_POINT
            sat.graphics_3d.model.orbit_marker.pixel_size = 7
            sat.graphics_3d.model.detail_threshold.marker_label = 1000000000000.0
            sat.graphics_3d.model.detail_threshold.marker = 1000000000000.0
            sat.graphics_3d.model.detail_threshold.point = 1000000000000.0

        else:
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                sat.graphics.set_attributes_type(VehicleGraphics2DAttributeType.BASIC)
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                sat.graphics_3d.satellite_pass.track_data.inherit_from_2d = True

        #
        driver.main_sequence.remove_all()
        ts: "MCSTargetSequence" = MCSTargetSequence(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target Sequence", "-")
        )
        launch: "MCSLaunch" = MCSLaunch(ts.segments.insert(SegmentType.LAUNCH, "Launch", "-"))
        launch.epoch = "1 Jan 1993 00:00:00.00"
        #
        coast: "MCSPropagate" = MCSPropagate(ts.segments.insert(SegmentType.PROPAGATE, "Coast", "-"))
        (StoppingCondition(coast.stopping_conditions[0].properties)).trip = 2700
        #
        transLunarInjection: "MCSManeuver" = MCSManeuver(
            ts.segments.insert(SegmentType.MANEUVER, "TransLunarInjection", "-")
        )
        transLunarInjection.set_maneuver_type(ManeuverType.IMPULSIVE)
        impulsive: "ManeuverImpulsive" = ManeuverImpulsive(transLunarInjection.maneuver)

        GatorHelper.TestRuntimeTypeInfo(impulsive)

        impulsive.set_attitude_control_type(AttitudeControl.THRUST_VECTOR)
        thrustVector: "AttitudeControlImpulsiveThrustVector" = AttitudeControlImpulsiveThrustVector(
            impulsive.attitude_control
        )

        # ENG98248, BUG98514
        # We are deprecating the DeltaVVector property of AttitudeControlImpulsiveThrustVector, and
        # replacing it with individual properties X, Y, Z (for Cartesian) and Azimuth, Elevation and Magnitude (for spherical)
        # on the ImpulsiveThrustVector interface; we're also adding Assign/Query Cartesian and Spherical to the same interface.
        # The new properties will work in dimensions of 'SmallDistance'/'Time' as opposed to the 'Distance'/'Time' dimensions
        # of the former properties. The deprecation of DeltaVVector is in addition to its predecessor Position (which was
        # deprecated a long time ago, but never removed). Unfortunately the replacement for Position, DeltaVVector, only
        # corrected a poor naming convention. Other underlying issues associated with using a position vector for a
        # DeltaV vector remained. The changes for the referenced BUG and ENG are to address these lingering issues.

        thrustVector.x = 100.0  # new properties X, Y, Z, Magnitude set in small distance/time
        Assert.assertEqual(100.0, thrustVector.x)
        thrustVector.y = 200.0
        Assert.assertEqual(200.0, thrustVector.y)
        thrustVector.z = 300.0
        Assert.assertEqual(300.0, thrustVector.z)

        newVect = thrustVector.query_cartesian()

        Assert.assertEqual(100.0, newVect[0])  # compare against new QueryCartesian results in smalldistance/time
        Assert.assertEqual(200.0, newVect[1])
        Assert.assertEqual(300.0, newVect[2])

        thrustVector.assign_cartesian(-100.0, 100.0, 100.0)  # test AssignCartesian
        newVect = thrustVector.query_cartesian()

        Assert.assertEqual(-100.0, newVect[0])
        Assert.assertEqual(100.0, newVect[1])
        Assert.assertEqual(100.0, newVect[2])

        # The spherical assign call should be in the order of Az, El, Mag as it appears in the GUI and in common usage, but
        # because the underlying vector is a position vector we were trying to double-dip and the associated convention
        # for the position vector is Lat, Long, Rad where Long more closely relates to Az and Lat more closely relates
        # to Az so these are in an unnatural order. Position vectors also allow for other irrelevant Assign calls like
        # AssignCylindrical, AssignGeodetic, etc.

        # el, az, mag [small distance/time]
        thrustVector.assign_spherical(10.0, 20.0, 1000.0)

        # Assert.AreEqual(10.0, thrustVector.Azimuth);
        # Assert.AreEqual(20.0, thrustVector.Elevation);

        # AssignSpherical also introduces noise in the native storage data (in m/sec) making this comparison less accurate.
        # Assert.AreEqual(1000.0, thrustVector.Magnitude, 1e-12); // dimension: [small distance/time]

        thrustVector.azimuth = 10.0
        thrustVector.elevation = 20.0
        thrustVector.magnitude = 1000.0  # dimension: [small distance/time]

        Assert.assertEqual(10.0, thrustVector.azimuth)
        Assert.assertEqual(20.0, thrustVector.elevation)
        Assert.assertEqual(1000.0, thrustVector.magnitude)  # dimension: [small distance/time]

        # This will work because its bounds are handled appropriately in the local scope.
        thrustVector.allow_negative_spherical_magnitude = True
        thrustVector.magnitude = -1000.0
        thrustVector.magnitude = 1000.0

        # This shouldn't let us set the negative value when false.
        thrustVector.allow_negative_spherical_magnitude = False
        with pytest.raises(
            Exception,
            match=RegexSubstringMatch("Value -1000.00000000 m*sec^-1 is invalid. Value minimum is 0 m*sec^-1"),
        ):
            thrustVector.magnitude = -1000.0

        # The radio buttons that control access to the Cartesian/spherical parameters are not enforced through the API, only in the GUI.
        # The attribute flags have been set such that the inactive parameter set is 'hidden' but not 'readonly' - readonly would
        # replicate the GUI behavior. It is possible that the flags were set the way they are to allow the AssignCartesian, AssignSpherical
        # and AllowNegativeSphericalMagnitude behaviors to function. Rather than break backward compatibility the attribute flags are
        # not being changed at this time - they should be changed for the next major release. The following simply tests the ability to
        # change from Cartesian to spherical and back even though doing so still has no consequences for the API.

        currentChoice: "ImpulsiveDeltaVRepresentation" = thrustVector.coord_type

        thrustVector.coord_type = ImpulsiveDeltaVRepresentation.CARTESIAN_IMPULSIVE_DELTA_V
        Assert.assertEqual(ImpulsiveDeltaVRepresentation.CARTESIAN_IMPULSIVE_DELTA_V, thrustVector.coord_type)
        thrustVector.coord_type = ImpulsiveDeltaVRepresentation.SPHERICAL_IMPULSIVE_DELTA_V
        Assert.assertEqual(ImpulsiveDeltaVRepresentation.SPHERICAL_IMPULSIVE_DELTA_V, thrustVector.coord_type)
        thrustVector.coord_type = currentChoice

        sphVect = thrustVector.query_spherical()
        thrustVector.assign_spherical(100.0, 80.0, 500.0)
        sphVect = thrustVector.query_spherical()

        Assert.assertEqual(100.0, sphVect[0])
        Assert.assertEqual(80.0, sphVect[1])
        Assert.assertEqual(500.0, sphVect[2])  # dimension: [small distance/time]

        Assert.assertEqual(100.0, thrustVector.azimuth)
        Assert.assertEqual(80.0, thrustVector.elevation)
        Assert.assertEqual(500.0, thrustVector.magnitude)  # dimension: [small distance/time]

        # This shouldn't let us set the negative value when false.
        thrustVector.allow_negative_spherical_magnitude = False
        with pytest.raises(
            Exception, match=RegexSubstringMatch("Value -500.00000000 m*sec^-1 is invalid. Value minimum is 0 m*sec^-1")
        ):
            thrustVector.assign_spherical(100.0, 80.0, -500.0)
        thrustVector.allow_negative_spherical_magnitude = True
        thrustVector.assign_spherical(100.0, 80.0, -500.0)

        with pytest.raises(Exception):
            thrustVector.assign_spherical(100.0, 100.0, -500.0)

        # end ENG98248, BUG98514

        GatorHelper.TestRuntimeTypeInfo(thrustVector)

        #
        toSwingBy: "MCSPropagate" = MCSPropagate(ts.segments.insert(SegmentType.PROPAGATE, "ToSwingBy", "-"))
        toSwingBy.propagator_name = "CisLunar"
        (StoppingCondition(toSwingBy.stopping_conditions.add("R Magnitude").properties)).trip = 300000
        toSwingBy.stopping_conditions.remove("Duration")
        #
        toPersilene: "MCSPropagate" = MCSPropagate(ts.segments.insert(SegmentType.PROPAGATE, "ToPersilene", "-"))
        toPersilene.propagator_name = "CisLunar"
        (StoppingCondition(toPersilene.stopping_conditions[0].properties)).trip = 864000
        alt: "StoppingCondition" = StoppingCondition(toPersilene.stopping_conditions.add("Altitude").properties)
        alt.trip = 0
        alt.central_body_name = "Moon"
        #
        periapsis: "StoppingCondition" = StoppingCondition(toPersilene.stopping_conditions.add("Periapsis").properties)
        periapsis.central_body_name = "Moon"
        #
        #
        thrustVector.assign_cartesian(3150.0, 0.0, 0.0)

        thrustVector.body_constraint_vector.assign_xyz(1.0, 2.0, 3.0)
        driver.run_mcs()
        #
        launch.enable_control_parameter(ControlLaunch.EPOCH)
        coast.stopping_conditions[0].enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        #
        calcObject: "IComponentInfo" = (IMCSSegment(toPersilene)).results.add("MultiBody/Delta Right Asc")
        (IMCSSegment(toPersilene)).results.add("MultiBody/Delta Declination")
        self.TestCalcObjectCollection((IMCSSegment(toPersilene)).results)
        #
        #
        diffCorrector: "ProfileDifferentialCorrector" = ProfileDifferentialCorrector(ts.profiles[0])
        diffCorrector.name = "Delta RA and Dec"
        diffCorrector.control_parameters.get_control_by_paths("Launch", "Launch.Epoch").perturbation = 60
        diffCorrector.control_parameters.get_control_by_paths("Launch", "Launch.Epoch").max_step = 3600
        diffCorrector.control_parameters.get_control_by_paths("Launch", "Launch.Epoch").enable = True
        diffCorrector.control_parameters.get_control_by_paths(
            "Coast", "StoppingConditions.Duration.TripValue"
        ).perturbation = 60
        diffCorrector.control_parameters.get_control_by_paths(
            "Coast", "StoppingConditions.Duration.TripValue"
        ).max_step = 300
        diffCorrector.control_parameters.get_control_by_paths(
            "Coast", "StoppingConditions.Duration.TripValue"
        ).enable = True
        #
        diffCorrector.results[0].desired_value = 0
        diffCorrector.results[0].enable = True
        #
        diffCorrector.results[1].desired_value = 0
        diffCorrector.results[1].enable = True
        #
        ts.action = TargetSequenceAction.RUN_ACTIVE_PROFILES_ONCE
        driver.run_mcs()
        ts.action = TargetSequenceAction.RUN_ACTIVE_PROFILES
        driver.run_mcs()
        #
        ts.apply_profiles()
        ts.action = TargetSequenceAction.RUN_NOMINAL_SEQUENCE
        driver.run_mcs()
        #
        dcCopy: "ProfileDifferentialCorrector" = ProfileDifferentialCorrector(ts.profiles[0].copy())
        dcCopy.name = "B_Plane_Targeting"
        ts.profiles[0].mode = ProfileMode.NOT_ACTIVE
        #
        (IMCSSegment(toPersilene)).results.add("Epoch")
        (IMCSSegment(toPersilene)).results.add("MultiBody/BDotT")
        (IMCSSegment(toPersilene)).results.add("MultiBody/BDotR")
        #

        transLunarInjection.enable_control_parameter(ControlManeuver.IMPULSIVE_CARTESIAN_X)
        #

        # "ImpulsiveMnvr.Cartesian.X" attribute path deprecated, but backward compatibility translation code allows
        dcCopy.control_parameters.get_control_by_paths("TransLunarInjection", "ImpulsiveMnvr.Cartesian.X").enable = True
        Assert.assertEqual(
            True,
            dcCopy.control_parameters.get_control_by_paths("TransLunarInjection", "ImpulsiveMnvr.Cartesian.X").enable,
        )
        dcCopy.control_parameters.get_control_by_paths("TransLunarInjection", "ImpulsiveMnvr.Cartesian.X").enable = (
            False
        )
        Assert.assertEqual(
            False,
            dcCopy.control_parameters.get_control_by_paths("TransLunarInjection", "ImpulsiveMnvr.Cartesian.X").enable,
        )

        # "ImpulsiveMnvr.Pointing.Cartesian.X" is the new attribute path
        dcCopy.control_parameters.get_control_by_paths(
            "TransLunarInjection", "ImpulsiveMnvr.Pointing.Cartesian.X"
        ).enable = True
        Assert.assertEqual(
            True,
            dcCopy.control_parameters.get_control_by_paths(
                "TransLunarInjection", "ImpulsiveMnvr.Pointing.Cartesian.X"
            ).enable,
        )

        #
        dcCopy.results.get_result_by_paths("ToPersilene", "Delta Declination").enable = False
        dcCopy.results.get_result_by_paths("ToPersilene", "Delta Right Asc").enable = False
        #
        dcCopy.results.get_result_by_paths("ToPersilene", "BDotR").enable = True
        dcCopy.results.get_result_by_paths("ToPersilene", "BDotT").enable = True
        dcCopy.results.get_result_by_paths("ToPersilene", "Epoch").enable = True
        dcCopy.results.get_result_by_paths("ToPersilene", "BDotR").desired_value = 5000
        dcCopy.results.get_result_by_paths("ToPersilene", "BDotT").desired_value = 0
        dcCopy.results.get_result_by_paths("ToPersilene", "Epoch").desired_value = "4 Jan 1993 00:00:00.00"
        if not TestBase.NoGraphicsMode:
            template: "VehicleGraphics3DBPlaneTemplate" = sat.graphics_3d.b_planes.templates.add()
            template.name = "Lunar_B-Plane"
            template.central_body = "Moon"
            template.reference_vector = "CentralBody/Moon Orbit_Normal Vector"
            bPlane: "VehicleGraphics3DBPlaneInstance" = sat.graphics_3d.b_planes.instances.add("Lunar_B-Plane")
            bPlane.name = "LunarBPlane"
            (IMCSSegment(toPersilene)).properties.b_planes.add("LunarBPlane")

        else:
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                template: "VehicleGraphics3DBPlaneTemplate" = sat.graphics_3d.b_planes.templates.add()

        # Test BPlane collection iteration
        bplaneColl: "BPlaneCollection" = (IMCSSegment(toPersilene)).properties.b_planes
        bplane: str
        for bplane in bplaneColl:
            TestBase.logger.WriteLine(bplane)

        i: int = 0
        while i < bplaneColl.count:
            bplane: str = bplaneColl[i]

            i += 1

        (IMCSSegment(toPersilene)).properties.apply_final_state_to_b_planes()
        #
        ts.action = TargetSequenceAction.RUN_ACTIVE_PROFILES_ONCE
        driver.run_mcs()
        #
        ts.action = TargetSequenceAction.RUN_ACTIVE_PROFILES
        driver.run_mcs()
        # //
        ts.apply_profiles()
        ts.action = TargetSequenceAction.RUN_NOMINAL_SEQUENCE
        driver.run_mcs()
        #
        #
        TestBase.Application.execute_command(
            'VectorTool * Moon Create Axes True_Moon_Equator "Aligned and Constrained" Cartesian 0 0 1 "CentralBody/Moon Angular_Velocity"  Cartesian 1 0 0 "CentralBody/Moon VernalEquinox"'
        )
        TestBase.Application.execute_command(
            'VectorTool * Moon Create System True_Lunar_Equatorial "Assembled" "CentralBody/Moon Center" "CentralBody/Moon True_Moon_Equator"'
        )
        #
        #
        altInc: "ProfileDifferentialCorrector" = ProfileDifferentialCorrector(dcCopy.copy())
        altInc.name = "Altitude and Inclination"
        #
        ts.profiles[0].mode = ProfileMode.NOT_ACTIVE
        (dcCopy).mode = ProfileMode.NOT_ACTIVE
        #
        #
        calcAlt: "StateCalcGeodeticElem" = StateCalcGeodeticElem(
            (IMCSSegment(toPersilene)).results.add("Geodetic/Altitude")
        )
        calcAlt.central_body_name = "Moon"
        calcInc: "StateCalcInclination" = StateCalcInclination(
            (IMCSSegment(toPersilene)).results.add("Keplerian Elems/Inclination")
        )
        calcInc.coord_system_name = "CentralBody/Moon True_Lunar_Equatorial"
        #

        count: int = 0
        while count < altInc.results.count:
            altInc.results[count].enable = False

            count += 1

        altInc.results.get_result_by_paths("ToPersilene", "Altitude").enable = True
        altInc.results.get_result_by_paths("ToPersilene", "Epoch").enable = True
        altInc.results.get_result_by_paths("ToPersilene", "Inclination").enable = True
        #
        altInc.results.get_result_by_paths("ToPersilene", "Altitude").desired_value = 100
        altInc.results.get_result_by_paths("ToPersilene", "Inclination").desired_value = 90
        altInc.results.get_result_by_paths("ToPersilene", "Epoch").desired_value = "4 Jan 1993 00:00:00.00"
        #
        ts.action = TargetSequenceAction.RUN_ACTIVE_PROFILES
        driver.run_mcs()
        ts.apply_profiles()
        ts.action = TargetSequenceAction.RUN_NOMINAL_SEQUENCE
        driver.run_mcs()
        #
        prop3Day: "MCSPropagate" = MCSPropagate(driver.main_sequence.insert(SegmentType.PROPAGATE, "Prop3Days", "-"))
        prop3Day.propagator_name = "CisLunar"
        (StoppingCondition(prop3Day.stopping_conditions[0].properties)).trip = 259200
        #
        driver.run_mcs()
        #
        ts2: "MCSTargetSequence" = MCSTargetSequence(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target Sequence2", "Prop3Days")
        )
        loi: "MCSManeuver" = MCSManeuver(ts2.segments.insert(SegmentType.MANEUVER, "LOI", "-"))
        loi.set_maneuver_type(ManeuverType.IMPULSIVE)
        impulsive = ManeuverImpulsive(loi.maneuver)
        impulsive.set_attitude_control_type(AttitudeControl.THRUST_VECTOR)
        thrust: "AttitudeControlImpulsiveThrustVector" = AttitudeControlImpulsiveThrustVector(
            impulsive.attitude_control
        )
        thrust.thrust_axes_name = "Satellite VNC(Moon)"
        loi.enable_control_parameter(ControlManeuver.IMPULSIVE_CARTESIAN_X)
        ecc: "StateCalcEccentricity" = StateCalcEccentricity(
            (IMCSSegment(loi)).results.add("Keplerian Elems/Eccentricity")
        )
        ecc.central_body_name = "Moon"
        #
        diffCorrector = ProfileDifferentialCorrector(ts2.profiles[0])
        diffCorrector.control_parameters[0].enable = True
        diffCorrector.results[0].enable = True
        #
        ts2.action = TargetSequenceAction.RUN_ACTIVE_PROFILES
        driver.run_mcs()
        ts2.apply_profiles()
        ts2.action = TargetSequenceAction.RUN_NOMINAL_SEQUENCE
        driver.run_mcs()
        if not TestBase.NoGraphicsMode:
            (IAnimation(TestBase.Application)).rewind()

        else:
            with pytest.raises(Exception, match=RegexSubstringMatch("NoGraphics property is set to true")):
                (IAnimation(TestBase.Application)).rewind()

        TestBase.LoadTestScenario(Path.Combine("AstrogatorTests", "AstrogatorTests.sc"))
        EarlyBoundTests.AG_SAT = Satellite(TestBase.Application.current_scenario.children["Satellite1"])
        EarlyBoundTests.AG_SAT.set_propagator_type(PropagatorType.ASTROGATOR)
        EarlyBoundTests.AG_VA = MCSDriver(EarlyBoundTests.AG_SAT.propagator)
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - MoonMission END")

    # endregion

    # region ScriptingToolSetControl
    def test_ScriptingToolSetControl(self):
        # Put the target sequence in a sequence
        s43701: "IMCSSequence" = IMCSSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.SEQUENCE, "s43701", "-")
        )
        ts43701: "MCSTargetSequence" = MCSTargetSequence(
            s43701.segments.insert(SegmentType.TARGET_SEQUENCE, "ts43701", "-")
        )

        # Put a propagate segment in a target sequence
        ps43701: "MCSPropagate" = MCSPropagate(ts43701.segments.insert(SegmentType.PROPAGATE, "ps43701", "-"))

        # Make sure Trip Stopping Condition is enabled so can target in the DC
        Assert.assertEqual(1, ps43701.stopping_conditions.count)

        stopcond0: "StoppingConditionElement" = ps43701.stopping_conditions[0]
        stopcond0.active = False
        Assert.assertFalse(stopcond0.active)
        stopcond0.active = True
        Assert.assertTrue(stopcond0.active)

        scc: "IStoppingConditionComponent" = stopcond0.properties
        Assert.assertTrue(stopcond0.control_parameters_available)
        stopcond0.enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        Assert.assertTrue(stopcond0.is_control_parameter_enabled(ControlStoppingCondition.TRIP_VALUE))
        stopcond0.disable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        Assert.assertFalse(stopcond0.is_control_parameter_enabled(ControlStoppingCondition.TRIP_VALUE))
        stopcond0.enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        Assert.assertTrue(stopcond0.is_control_parameter_enabled(ControlStoppingCondition.TRIP_VALUE))

        # target it's trip value in a DC
        dc: "ProfileDifferentialCorrector" = None
        dc = clr.CastAs(ts43701.profiles["Differential Corrector"], ProfileDifferentialCorrector)
        tripcontrol: "DifferentialCorrectorControl" = clr.CastAs(
            dc.control_parameters.get_control_by_paths("ps43701", "StoppingConditions.Duration.TripValue"),
            DifferentialCorrectorControl,
        )
        Assert.assertFalse(tripcontrol.enable)
        tripcontrol.enable = True
        Assert.assertTrue(tripcontrol.enable)

        # go to the sequence's scripting tool.
        scripttool: "ScriptingTool" = s43701.scripting_tool
        Assert.assertFalse(scripttool.enable)
        scripttool.enable = True
        Assert.assertTrue(scripttool.enable)

        GatorHelper.TestRuntimeTypeInfo(scripttool)

        # Create an attribute that is set to the targeter's
        # Profiles.DC.Controls.StoppingConditions.Duration.TripValue.MaxStep
        scriptseg: "ScriptingSegment" = scripttool.segment_properties.add("TargeterMaxStep")

        GatorHelper.TestRuntimeTypeInfo(scriptseg)

        objName: str = "Segments.ts43701"
        foundSegName: bool = False

        availObjs = scriptseg.available_object_names
        Assert.assertIsNotNone(availObjs)

        TestBase.logger.WriteLine("=================Available Segment Names ===========")
        TestBase.logger.WriteLine(("Count: " + str(Array.Length(availObjs))))

        i: int = 1
        choice: str
        for choice in availObjs:
            TestBase.logger.WriteLine(((str(i) + ". ") + choice))
            i += 1
            if objName == choice:
                foundSegName = True

        Assert.assertTrue(foundSegName)

        scriptseg.object_name = objName

        controlattr: str = (
            "Profiles.Differential_Corrector.Controls.ps43701_:_StoppingConditions_Duration_TripValue.MaxStep"
        )
        foundAttr: bool = False

        availattr = scriptseg.available_attribute_values
        Assert.assertIsNotNone(availattr)

        TestBase.logger.WriteLine("===============Available Attribute Values============")
        TestBase.logger.WriteLine(("Count: " + str(Array.Length(availattr))))

        j: int = 1
        choice: str
        for choice in availattr:
            TestBase.logger.WriteLine(((str(j) + ". ") + choice))
            j += 1
            if controlattr == choice:
                foundAttr = True

        Assert.assertTrue(foundAttr)

        scriptseg.attribute = controlattr
        EarlyBoundTests.AG_VA.run_mcs()

        EarlyBoundTests.AG_VA.clear_draw_while_calculating_graphics()

    # endregion

    # region GetChangeReturnSegment
    def test_GetChangeReturnSegment(self):
        EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.INITIAL_STATE, "InitialState", "-")

        targSeq: "MCSTargetSequence" = None
        targSeq = MCSTargetSequence(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence", "-")
        )

        ret: "MCSReturn" = None
        ret = MCSReturn(targSeq.segments.insert(SegmentType.RETURN, "Return", "-"))

        changeReturn: "ProfileChangeReturnSegment" = None
        changeReturn = ProfileChangeReturnSegment(targSeq.profiles.add("Change Return Segment"))
        changeReturn.segment_name = "Return"
        changeReturn.name = "MyReturn"
        crs: "ProfileChangeReturnSegment" = clr.CastAs(targSeq.profiles["MyReturn"], ProfileChangeReturnSegment)
        Assert.assertIsNotNone(crs)

        # Need to remove something, can't just remove the "RemoveAll"
        # Thus remove the added stuff in this test, or else it
        # "corrupts" the Hold or whichever test is post/next this test
        # ( ie GetChangeReturnSegment ) in the NUNIT layout.  BUG47649.
        # This caused by  CL254087 that was trying to fix CL253323 from BUG46465.
        targSeq.profiles.remove("MyReturn")
        targSeq.segments.remove("Return")
        EarlyBoundTests.AG_VA.main_sequence.remove("TargetSequence")
        EarlyBoundTests.AG_VA.main_sequence.remove("InitialState")

    # endregion

    # region TestSegment
    def TestSegment(self, seg: "IMCSSegment"):
        # the follow segment needs the leader to be set with a long enough ephemeris
        EarlyBoundTests.AG_VA.begin_run()
        if clr.Is(seg, MCSFollow):
            with pytest.raises(Exception):
                orbitState: "State" = seg.run()

        elif clr.Is(seg, MCSTargetSequence):
            pass

        else:
            orbitState: "State" = seg.run()

        EarlyBoundTests.AG_VA.end_run()

        type: "SegmentType" = seg.type
        segProperties: "MCSSegmentProperties" = seg.properties
        execSummary: "DataProviderResult" = seg.segment_summary
        finalState: "State" = seg.final_state
        initialState: "State" = seg.initial_state
        properties: "MCSSegmentProperties" = seg.properties
        calcObjectCollection: "CalculationObjectCollection" = seg.results
        typeX: "SegmentType" = seg.type
        resultValue: typing.Any = seg.get_result_value("Epoch")

    # endregion

    # region TestCalcObjectCollection
    def TestCalcObjectCollection(self, calcObjColl: "CalculationObjectCollection"):
        origCount: int = calcObjColl.count

        calcObjColl.add("MultiBody/BTheta")
        Assert.assertEqual((origCount + 1), calcObjColl.count)
        calcObjColl.add("MultiBody/Delta Declination")
        Assert.assertEqual((origCount + 2), calcObjColl.count)

        compInfo: "IComponentInfo"

        for compInfo in calcObjColl:
            name: str = compInfo.name
            compInfoA: "IComponentInfo" = calcObjColl.get_item_by_name(
                name.replace(" ", "_")
            )  # When fetching name, we replace underscores with spaces.
            Assert.assertEqual(
                compInfo.name, compInfoA.name, "propget and GetItemByName should return same IComponentInfo"
            )

        i: int = 0
        while i < calcObjColl.count:
            compInfo: "IComponentInfo" = calcObjColl[i]
            compInfoA: "IComponentInfo" = calcObjColl.get_item_by_index(i)
            Assert.assertEqual(
                compInfo.name, compInfoA.name, "propget and GetItemByIndex should return same IComponentInfo"
            )

            i += 1

        with pytest.raises(Exception):
            compInfo: "IComponentInfo" = calcObjColl[calcObjColl.count]
        with pytest.raises(Exception, match=RegexSubstringMatch("Index Out of Range")):
            compInfoA: "IComponentInfo" = calcObjColl.get_item_by_index(calcObjColl.count)
        with pytest.raises(Exception, match=RegexSubstringMatch("Item specified by ItemOrName could not be found")):
            compInfoA: "IComponentInfo" = calcObjColl.get_item_by_name("bogus")

        compInfo2: "IComponentInfo" = calcObjColl["BTheta"]
        Assert.assertIsNotNone(compInfo2)
        with pytest.raises(Exception):
            compInfo3: "IComponentInfo" = calcObjColl["Item3"]

        calcObjColl.remove((calcObjColl.count - 1))
        Assert.assertEqual((origCount + 1), calcObjColl.count)
        with pytest.raises(Exception):
            calcObjColl.remove(calcObjColl.count)

        calcObjColl.remove("BTheta")
        Assert.assertEqual(origCount, calcObjColl.count)
        with pytest.raises(Exception):
            calcObjColl.remove("Item3")

    # endregion

    # region TestDCProfileResetAndApply
    def test_TestDCProfileResetAndApply(self):
        ms: "MCSSegmentCollection" = EarlyBoundTests.AG_VA.main_sequence

        ms.remove_all()
        ms.insert(SegmentType.INITIAL_STATE, "InitialState", "-")

        targSeg: "IMCSSegment" = None
        targSeg = ms.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence", "-")
        targSeq: "MCSTargetSequence" = clr.CastAs(targSeg, MCSTargetSequence)
        targSeq.action = TargetSequenceAction.RUN_ACTIVE_PROFILES

        propSeg: "IMCSSegment" = None
        propSeg = targSeq.segments.insert(SegmentType.PROPAGATE, "Propagate", "-")
        prop: "MCSPropagate" = clr.CastAs(propSeg, MCSPropagate)

        durStop: "StoppingConditionElement" = prop.stopping_conditions["Duration"]
        durStop.active = True
        durStop.enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        stop: "StoppingCondition" = clr.CastAs(durStop.properties, StoppingCondition)
        stop.trip = 3600

        durationResult: "IComponentInfo" = propSeg.results.add("Time/Duration")

        prof: "IProfile" = targSeq.profiles["Differential Corrector"]
        dc: "ProfileDifferentialCorrector" = clr.CastAs(prof, ProfileDifferentialCorrector)

        dcc: "DifferentialCorrectorControl" = None
        dcc = dc.control_parameters.get_control_by_paths("Propagate", "StoppingConditions.Duration.TripValue")
        dcc.enable = True
        dcc.scaling_method = DifferentialCorrectorScalingMethod.INITIAL_VALUE
        dcc.perturbation = 60
        dcc.max_step = 3600
        Assert.assertEqual(0, dcc.last_update)
        Assert.assertEqual(3600, dcc.initial_value)
        Assert.assertEqual(3600, dcc.final_value)
        Assert.assertEqual(0, dcc.correction)

        dcr: "DifferentialCorrectorResult" = None
        dcr = dc.results.get_result_by_paths("Propagate", "Duration")
        dcr.enable = True
        dcr.desired_value = 7200
        Assert.assertEqual("-Not Set-", dcr.current_value)
        Assert.assertEqual(7200, dcr.desired_value)

        EarlyBoundTests.AG_VA.run_mcs()

        Assert.assertEqual(7200, dcc.final_value)
        Assert.assertEqual(3600, dcc.last_update)
        Assert.assertEqual(3600, dcc.initial_value)
        Assert.assertEqual(3600, dcc.correction)
        Assert.assertEqual(3600, dcc.max_step)

        Assert.assertEqual(7200, dcr.desired_value)
        Assert.assertEqual(7200, dcr.current_value)

        targSeq.reset_profile(prof)

        targSeq.reset_profile_by_name(prof.name)

        Assert.assertEqual(3600, dcc.final_value)
        Assert.assertEqual(0, dcc.last_update)
        Assert.assertEqual(3600, dcc.initial_value)
        Assert.assertEqual(0, dcc.correction)
        Assert.assertEqual(3600, dcc.max_step)

        Assert.assertEqual(7200, dcr.desired_value)
        Assert.assertEqual(7200, dcr.current_value)

        EarlyBoundTests.AG_VA.run_mcs()

        Assert.assertEqual(7200, dcc.final_value)
        Assert.assertEqual(3600, dcc.last_update)
        Assert.assertEqual(3600, dcc.initial_value)
        Assert.assertEqual(3600, dcc.correction)
        Assert.assertEqual(3600, dcc.max_step)

        Assert.assertEqual(7200, dcr.desired_value)
        Assert.assertEqual(7200, dcr.current_value)

        targSeq.apply_profile(prof)

        targSeq.apply_profile_by_name(prof.name)

        # Have to get the dcr again? is this because after apply a new copy of
        # attrs is made and thus our old attrs in memeory are invalid? is this good/bad?
        dcc = dc.control_parameters.get_control_by_paths("Propagate", "StoppingConditions.Duration.TripValue")
        Assert.assertEqual(7200, dcc.final_value)
        Assert.assertEqual(0, dcc.last_update)
        Assert.assertEqual(7200, dcc.initial_value)
        Assert.assertEqual(0, dcc.correction)
        Assert.assertEqual(3600, dcc.max_step)

        # Have to get the dcr again? is this because after apply a new copy of
        # attrs is made and thus our old attrs in memeory are invalid? is this good/bad?
        dcr = dc.results.get_result_by_paths("Propagate", "Duration")
        Assert.assertEqual(7200, dcr.desired_value)
        Assert.assertEqual(7200, dcr.current_value)

        targSeq.profiles.add("Change Maneuver Type")
        targSeq.profiles.add("Change Propagator")
        targSeq.profiles.add("Change Return Segment")
        targSeq.profiles.add("Change Stop Segment")
        targSeq.profiles.add("Change Stopping Condition State")
        targSeq.profiles.add("Run Target Sequence Once")
        targSeq.profiles.add("Scripting Tool")
        targSeq.profiles.add("Seed Finite Maneuver")
        myProf: "IProfile"
        for myProf in targSeq.profiles:
            targSeq.reset_profile(myProf)
            targSeq.reset_profile_by_name(myProf.name)
            EarlyBoundTests.AG_VA.run_mcs()
            targSeq.apply_profile(myProf)
            targSeq.apply_profile_by_name(myProf.name)
            EarlyBoundTests.AG_VA.run_mcs()

        TestBase.LoadTestScenario(Path.Combine("AstrogatorTests", "AstrogatorTests.sc"))
        EarlyBoundTests.AG_SAT = Satellite(TestBase.Application.current_scenario.children["Satellite1"])
        EarlyBoundTests.AG_SAT.set_propagator_type(PropagatorType.ASTROGATOR)
        EarlyBoundTests.AG_VA = MCSDriver(EarlyBoundTests.AG_SAT.propagator)

    # endregion

    # region ApplyAndResetAllProfiles
    def test_ApplyAndResetAllProfiles(self):
        ms: "MCSSegmentCollection" = EarlyBoundTests.AG_VA.main_sequence

        ms.remove_all()
        ms.insert(SegmentType.INITIAL_STATE, "InitialState", "-")

        # region First Target Sequence

        targSeg: "IMCSSegment" = None
        targSeg = ms.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence", "-")
        targSeq: "MCSTargetSequence" = clr.CastAs(targSeg, MCSTargetSequence)
        targSeq.action = TargetSequenceAction.RUN_ACTIVE_PROFILES

        propSeg: "IMCSSegment" = None
        propSeg = targSeq.segments.insert(SegmentType.PROPAGATE, "Propagate", "-")
        prop: "MCSPropagate" = clr.CastAs(propSeg, MCSPropagate)

        durStop: "StoppingConditionElement" = prop.stopping_conditions["Duration"]
        durStop.active = True
        durStop.enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        stop: "StoppingCondition" = clr.CastAs(durStop.properties, StoppingCondition)
        stop.trip = 3600

        durationResult: "IComponentInfo" = propSeg.results.add("Time/Duration")

        # endregion

        # region Second Target Sequence

        targSeg2: "IMCSSegment" = None
        targSeg2 = ms.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence1", "-")
        targSeq2: "MCSTargetSequence" = clr.CastAs(targSeg2, MCSTargetSequence)
        targSeq2.action = TargetSequenceAction.RUN_ACTIVE_PROFILES

        propSeg2: "IMCSSegment" = None
        propSeg2 = targSeq2.segments.insert(SegmentType.PROPAGATE, "Propagate", "-")
        prop2: "MCSPropagate" = clr.CastAs(propSeg2, MCSPropagate)

        durStop2: "StoppingConditionElement" = prop2.stopping_conditions["Duration"]
        durStop2.active = True
        durStop2.enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        stop2: "StoppingCondition" = clr.CastAs(durStop2.properties, StoppingCondition)
        stop2.trip = 3600

        durationResult2: "IComponentInfo" = propSeg2.results.add("Time/Duration")

        # endregion

        # region First DC Profile

        prof: "IProfile" = targSeq.profiles["Differential Corrector"]
        dc: "ProfileDifferentialCorrector" = clr.CastAs(prof, ProfileDifferentialCorrector)

        dcc: "DifferentialCorrectorControl" = None
        dcc = dc.control_parameters.get_control_by_paths("Propagate", "StoppingConditions.Duration.TripValue")
        dcc.enable = True
        dcc.scaling_method = DifferentialCorrectorScalingMethod.INITIAL_VALUE
        dcc.perturbation = 60
        dcc.max_step = 3600
        Assert.assertAlmostEqual(0, float(dcc.last_update), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.final_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc.correction), delta=1e-09)

        dcr: "DifferentialCorrectorResult" = None
        dcr = dc.results.get_result_by_paths("Propagate", "Duration")
        dcr.enable = True
        dcr.desired_value = 7200
        Assert.assertEqual("-Not Set-", dcr.current_value)
        Assert.assertAlmostEqual(7200, float(dcr.desired_value), delta=1e-09)

        # endregion

        # region Second DC Profile

        prof2: "IProfile" = targSeq2.profiles["Differential Corrector"]
        dc2: "ProfileDifferentialCorrector" = clr.CastAs(prof2, ProfileDifferentialCorrector)

        dcc2: "DifferentialCorrectorControl" = None
        dcc2 = dc2.control_parameters.get_control_by_paths("Propagate", "StoppingConditions.Duration.TripValue")
        dcc2.enable = True
        dcc2.scaling_method = DifferentialCorrectorScalingMethod.INITIAL_VALUE
        dcc2.perturbation = 60
        dcc2.max_step = 3600
        Assert.assertAlmostEqual(0, float(dcc2.last_update), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.final_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc2.correction), delta=1e-09)

        dcr2: "DifferentialCorrectorResult" = None
        dcr2 = dc2.results.get_result_by_paths("Propagate", "Duration")
        dcr2.enable = True
        dcr2.desired_value = 7200
        Assert.assertEqual("-Not Set-", dcr2.current_value)
        Assert.assertAlmostEqual(7200, float(dcr2.desired_value), delta=1e-09)

        # endregion

        EarlyBoundTests.AG_VA.run_mcs()

        Assert.assertAlmostEqual(7200, float(dcc.final_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.last_update), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.correction), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.max_step), delta=1e-09)

        Assert.assertAlmostEqual(7200, float(dcr.desired_value), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcr.current_value), delta=1e-09)

        Assert.assertAlmostEqual(7200, float(dcc2.final_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.last_update), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.correction), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.max_step), delta=1e-09)

        Assert.assertAlmostEqual(7200, float(dcr2.desired_value), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcr2.current_value), delta=1e-09)

        EarlyBoundTests.AG_VA.reset_all_profiles()

        Assert.assertAlmostEqual(3600, float(dcc.final_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc.last_update), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc.correction), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.max_step), delta=1e-09)

        Assert.assertAlmostEqual(7200, float(dcr.desired_value), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcr.current_value), delta=1e-09)

        Assert.assertAlmostEqual(3600, float(dcc2.final_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc2.last_update), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc2.correction), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.max_step), delta=1e-09)

        Assert.assertAlmostEqual(7200, float(dcr2.desired_value), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcr2.current_value), delta=1e-09)

        EarlyBoundTests.AG_VA.run_mcs()

        Assert.assertAlmostEqual(7200, float(dcc.final_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.last_update), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.correction), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.max_step), delta=1e-09)

        Assert.assertAlmostEqual(7200, float(dcr.desired_value), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcr.current_value), delta=1e-09)

        Assert.assertAlmostEqual(7200, float(dcc2.final_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.last_update), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.correction), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.max_step), delta=1e-09)

        Assert.assertAlmostEqual(7200, float(dcr2.desired_value), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcr2.current_value), delta=1e-09)

        EarlyBoundTests.AG_VA.apply_all_profile_changes()

        # Have to get the dcr again? is this because after apply a new copy of
        # attrs is made and thus our old attrs in memeory are invalid? is this good/bad?
        dcc = dc.control_parameters.get_control_by_paths("Propagate", "StoppingConditions.Duration.TripValue")
        Assert.assertAlmostEqual(7200, float(dcc.final_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc.last_update), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcc.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc.correction), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc.max_step), delta=1e-09)

        dcc2 = dc2.control_parameters.get_control_by_paths("Propagate", "StoppingConditions.Duration.TripValue")
        Assert.assertAlmostEqual(7200, float(dcc2.final_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc2.last_update), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcc2.initial_value), delta=1e-09)
        Assert.assertAlmostEqual(0, float(dcc2.correction), delta=1e-09)
        Assert.assertAlmostEqual(3600, float(dcc2.max_step), delta=1e-09)

        # Have to get the dcr again? is this because after apply a new copy of
        # attrs is made and thus our old attrs in memeory are invalid? is this good/bad?
        dcr = dc.results.get_result_by_paths("Propagate", "Duration")
        Assert.assertAlmostEqual(7200, float(dcr.desired_value), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcr.current_value), delta=1e-09)

        dcr2 = dc2.results.get_result_by_paths("Propagate", "Duration")
        Assert.assertAlmostEqual(7200, float(dcr2.desired_value), delta=1e-09)
        Assert.assertAlmostEqual(7200, float(dcr2.current_value), delta=1e-09)

        targSeq.profiles.add("Change Maneuver Type")
        targSeq.profiles.add("Change Propagator")
        targSeq.profiles.add("Change Return Segment")
        targSeq.profiles.add("Change Stop Segment")
        targSeq.profiles.add("Change Stopping Condition State")
        targSeq.profiles.add("Run Target Sequence Once")
        targSeq.profiles.add("Scripting Tool")
        targSeq.profiles.add("Seed Finite Maneuver")
        EarlyBoundTests.AG_VA.reset_all_profiles()
        EarlyBoundTests.AG_VA.run_mcs()
        EarlyBoundTests.AG_VA.apply_all_profile_changes()
        EarlyBoundTests.AG_VA.run_mcs()

        TestBase.LoadTestScenario(Path.Combine("AstrogatorTests", "AstrogatorTests.sc"))
        EarlyBoundTests.AG_SAT = Satellite(TestBase.Application.current_scenario.children["Satellite1"])
        EarlyBoundTests.AG_SAT.set_propagator_type(PropagatorType.ASTROGATOR)
        EarlyBoundTests.AG_VA = MCSDriver(EarlyBoundTests.AG_SAT.propagator)

    # endregion

    # region ScriptingToolFunctionality
    def test_ScriptingToolFunctionality(self):
        EarlyBoundTests.AG_VA.main_sequence.remove_all()
        EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.INITIAL_STATE, "Initial State", "-")

        sequence: "IMCSSequence" = clr.CastAs(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.SEQUENCE, "Sequence", "-"), IMCSSequence
        )

        propagate: "MCSPropagate" = clr.CastAs(
            sequence.segments.insert(SegmentType.PROPAGATE, "Propagate", "-"), MCSPropagate
        )
        durationElem: "StoppingConditionElement" = propagate.stopping_conditions["Duration"]
        longitudeElem: "StoppingConditionElement" = propagate.stopping_conditions.add("Longitude")

        duration: "StoppingCondition" = StoppingCondition(durationElem.properties)
        longitude: "StoppingCondition" = StoppingCondition(longitudeElem.properties)

        duration.trip = 3600
        longitude.trip = 120

        # configure the scripting tool to change these values
        sequence.scripting_tool.enable = True
        durationAttr: "ScriptingSegment" = sequence.scripting_tool.segment_properties.add("duration")
        longitudeAttr: "ScriptingSegment" = sequence.scripting_tool.segment_properties.add("longitude")
        durationAttr.object_name = "Propagate"
        durationAttr.attribute = "StoppingConditions.Duration.TripValue"

        longitudeAttr.object_name = "Propagate"
        longitudeAttr.attribute = "StoppingConditions.Longitude.TripValue"

        sequence.scripting_tool.script_text(
            r"""duration=3601;
longitude = 121;"""
        )

        EarlyBoundTests.AG_VA.run_mcs()
        Assert.assertEqual(3600, duration.trip)
        Assert.assertAlmostEqual(120, float(longitude.trip), delta=Math2.Epsilon12)

        propagate.stopping_conditions.remove("Duration")
        longitude.trip = 100

        EarlyBoundTests.AG_VA.run_mcs()
        # make sure that the scripting tool doesn't try to reset this value to 120, the old
        # archived value
        Assert.assertEqual(100, longitude.trip)

        # REQ 57324 - Add Matlab as available script language

        sequence.scripting_tool.language_type = Language.MATLAB
        Assert.assertEqual(sequence.scripting_tool.language_type, Language.MATLAB)

        # set user comment on a parameter, REQ 59661
        param: "ScriptingParameter" = sequence.scripting_tool.parameters.add("Parameter")
        param.user_comment = "This is a custom user comment"
        Assert.assertEqual("This is a custom user comment", param.user_comment)

        # Set back to default configuration
        EarlyBoundTests.AG_VA.main_sequence.remove_all()
        EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.INITIAL_STATE, "Initial State", "-")
        EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.PROPAGATE, "Propagate", "-")

    # endregion

    # region DiffAcrossAndValueAtOtherSatellites

    def test_DiffAcrossAndValueAtOtherSatellites(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - DiffAcrossAndValueAtOtherSatellites START")
        newSat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "DiffAcross"), Satellite
        )
        anotherSat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "NonGator"), Satellite
        )
        newSat.set_propagator_type(PropagatorType.ASTROGATOR)
        otherMCS: "MCSDriver" = clr.CastAs(newSat.propagator, MCSDriver)
        prop: "MCSPropagate" = clr.CastAs(EarlyBoundTests.AG_VA.main_sequence["Propagate"], MCSPropagate)
        result: "IComponentInfo" = (IMCSSegment(prop)).results.add(
            "Segments/Difference Across Segments Across Satellites"
        )
        diffAcrossSegs: "StateCalcDifferenceAcrossSegmentsOtherSatellite" = clr.CastAs(
            result, StateCalcDifferenceAcrossSegmentsOtherSatellite
        )
        diffAcrossSegs.segment_state_to_use = SegmentState.FINAL
        Assert.assertEqual(SegmentState.FINAL, diffAcrossSegs.segment_state_to_use)
        STKUtilHelper.TestComponent(clr.CastAs(diffAcrossSegs, IComponentInfo), False)
        refSat: "LinkToObject" = diffAcrossSegs.reference_satellite
        refSat.bind_to_object("Satellite/DiffAcross")
        Assert.assertEqual("Satellite/DiffAcross", refSat.name)
        with pytest.raises(Exception):
            refSat.bind_to_object("Satellite/NonGator")
        diffAcrossSegs.calculation_object_name = "Keplerian Elems/Eccentricity"
        Assert.assertEqual("Eccentricity", diffAcrossSegs.calculation_object_name)
        diffAcrossSegs.other_segment_name = "Propagate"
        Assert.assertEqual("Propagate", diffAcrossSegs.other_segment_name)
        diffAcrossSegs.difference_order = SegmentDifferenceOrder.SEGMENT_MINUS_CURRENT
        Assert.assertEqual(SegmentDifferenceOrder.SEGMENT_MINUS_CURRENT, diffAcrossSegs.difference_order)

        result = (IMCSSegment(prop)).results.add("Segments/Value At Segment Other Satellite")
        valueAtSegment: "StateCalcValueAtSegmentOtherSat" = clr.CastAs(result, StateCalcValueAtSegmentOtherSat)
        STKUtilHelper.TestComponent(clr.CastAs(valueAtSegment, IComponentInfo), False)
        refSat = valueAtSegment.reference_satellite
        refSat.bind_to_object("Satellite/DiffAcross")
        Assert.assertEqual("Satellite/DiffAcross", refSat.name)
        with pytest.raises(Exception):
            refSat.bind_to_object("Satellite/NonGator")
        valueAtSegment.calculation_object_name = "Keplerian Elems/Eccentricity"
        Assert.assertEqual("Eccentricity", valueAtSegment.calculation_object_name)
        valueAtSegment.other_segment_name = "Propagate"
        Assert.assertEqual("Propagate", valueAtSegment.other_segment_name)
        valueAtSegment.segment_state_to_use = SegmentState.INITIAL
        Assert.assertEqual(SegmentState.INITIAL, valueAtSegment.segment_state_to_use)

        otherMCS.run_mcs()
        EarlyBoundTests.AG_VA.run_mcs()

        value: float = float((IMCSSegment(prop)).get_result_value("Difference_Across_Segments_Across_Satellites"))
        Assert.assertAlmostEqual(0, Math.Round(value, 2), delta=1e-05)
        value = float((IMCSSegment(prop)).get_result_value("Value_At_Segment_Other_Satellite"))
        Assert.assertAlmostEqual(0, Math.Round(value, 2), delta=1e-05)

        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "DiffAcross")
        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "NonGator")
        (IMCSSegment(prop)).results.remove("Difference_Across_Segments_Across_Satellites")
        (IMCSSegment(prop)).results.remove("Value_At_Segment_Other_Satellite")
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - DiffAcrossAndValueAtOtherSatellites STOP")

    # endregion

    # region AppendRun
    def test_AppendRun(self):
        EarlyBoundTests.AG_VA.main_sequence.remove_all()
        initialState: "MCSInitialState" = MCSInitialState(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.INITIAL_STATE, "InitialState", "-")
        )
        propagate: "MCSPropagate" = MCSPropagate(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.PROPAGATE, "Propagate", "-")
        )
        (StoppingCondition(propagate.stopping_conditions["Duration"].properties)).trip = 3600
        maneuver: "MCSManeuver" = MCSManeuver(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.MANEUVER, "Maneuver", "-")
        )
        (
            AttitudeControlImpulsiveVelocityVector((ManeuverImpulsive(maneuver.maneuver)).attitude_control)
        ).delta_v_magnitude = 0.5
        propagate1: "MCSPropagate" = MCSPropagate(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.PROPAGATE, "Propagate1", "-")
        )
        propagate2: "MCSPropagate" = MCSPropagate(
            EarlyBoundTests.AG_VA.main_sequence.insert(SegmentType.PROPAGATE, "Propagate2", "-")
        )

        # region Append
        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (IMCSSegment(maneuver)).run()
        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.append_run()
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()
        spatialInfo: "VehicleSpatialInformation" = (
            IProvideSpatialInfo(EarlyBoundTests.AG_SAT)
        ).get_spatial_information(False)
        spatialState: "SpatialState" = spatialInfo.get_state((IMCSSegment(initialState)).initial_state.epoch)

        # the appended run will be 2 hours long
        convUtil: "ConversionUtility" = TestBase.Application.conversion_utility
        startTime: "Date" = convUtil.new_date("UTCG", str(spatialState.start_time))
        stopTime: "Date" = convUtil.new_date("UTCG", str(spatialState.stop_time))
        span: "Quantity" = stopTime.span(startTime)
        Assert.assertEqual(7200, span.value)

        # endregion

        # region AppendFromTimeClearForward

        # now append after the end of the first propagate and overwrite a maneuver and another propagate
        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 1.0
        (IMCSSegment(propagate2)).run()
        (IMCSSegment(maneuver)).run()
        (IMCSSegment(propagate1)).run()
        EarlyBoundTests.AG_VA.end_run()

        EarlyBoundTests.AG_VA.append_run_from_time(
            (IMCSSegment(propagate)).final_state.epoch, ClearEphemerisDirection.AFTER
        )
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()

        # the appended run will be two hours
        spatialInfo = (IProvideSpatialInfo(EarlyBoundTests.AG_SAT)).get_spatial_information(False)
        spatialState = spatialInfo.get_state((IMCSSegment(initialState)).initial_state.epoch)

        startTime = convUtil.new_date("UTCG", str(spatialState.start_time))
        stopTime = convUtil.new_date("UTCG", str(spatialState.stop_time))
        span = stopTime.span(startTime)
        Assert.assertEqual(7200, span.value)

        # set up getting the SMA from the ephemeris, not the states of the segments
        astgValues: "DataProviderGroup" = clr.CastAs(
            (ISTKObject(EarlyBoundTests.AG_SAT)).data_providers["Astrogator Values"], DataProviderGroup
        )
        dp: "DataProviderTimeVarying" = clr.CastAs(astgValues.group["Keplerian Elems"], DataProviderTimeVarying)
        elems = ["Time", "Semimajor_Axis"]

        # get the sma at the end of the propagate2 segment
        resInfo: "DataProviderResult" = dp.execute_single_elements(str(spatialState.stop_time), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()

        Assert.assertLess(float((result[0])), 7000)  # show that the maneuver doesn't occur

        # endregion

        # region AppendFromTimeClearBackwards

        # now append after the end of the first propagate but clear the stuff before the appended run.
        # there's going to be a strange discontinuity when the hour propagation ends and the satellite jumps
        # to the long propagate1 ephemeris.
        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 1.0
        (IMCSSegment(propagate2)).run()
        (IMCSSegment(maneuver)).run()
        (IMCSSegment(propagate1)).run()
        EarlyBoundTests.AG_VA.end_run()

        EarlyBoundTests.AG_VA.append_run_from_time(
            (IMCSSegment(propagate)).final_state.epoch, ClearEphemerisDirection.BEFORE
        )
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()

        # the appended run will start at the end of the first propagate and end at the end of the long propagate from the previous run
        # bookkeeping should be that the starting epoch is 1 hour after the initial state and the total
        # span is 12 hours 1 second.  The orbit in the first hour will have an SMA around 6678 and after that will be the larger one
        # post-maneuver
        # need to get a new spatial state since the old one isn't in the ephemeris anymore
        spatialInfo = (IProvideSpatialInfo(EarlyBoundTests.AG_SAT)).get_spatial_information(False)
        spatialState = spatialInfo.get_state((IMCSSegment(propagate)).initial_state.epoch)
        startTime.set_date("UTCG", str(spatialState.start_time))
        stopTime.set_date("UTCG", str(spatialState.stop_time))
        span = stopTime.span(startTime)
        Assert.assertEqual(43201, span.value)  # total length of ephemeris

        initialStateEpoch: "Date" = convUtil.new_date("UTCG", str((IMCSSegment(initialState)).initial_state.epoch))
        timeFromEpoch: "Quantity" = startTime.span(initialStateEpoch)
        Assert.assertEqual(3600, timeFromEpoch.value)

        # test that the two orbits are different for the different sections

        firstTestPoint: "Date" = startTime.add("sec", 1800)  # puts us in the middle of the one hour propagate

        resInfo = dp.execute_single_elements(firstTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        secondTestPoint: "Date" = startTime.add("sec", 21600)  # puts us in middle of long propagate
        resInfo = dp.execute_single_elements(secondTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertGreater(float((result[0])), 7000)

        # endregion

        # region AppendFromTimeDontClear

        # append to the end of the propagate but don't clear anything.  This will keep the previous hour propagation
        # and append on the new one and keep the old 12 hour one also...  the total span should be 13 hours 1 second
        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 1.0
        (IMCSSegment(propagate2)).run()
        (IMCSSegment(maneuver)).run()
        (IMCSSegment(propagate1)).run()
        EarlyBoundTests.AG_VA.end_run()

        EarlyBoundTests.AG_VA.append_run_from_time(
            (IMCSSegment(propagate)).final_state.epoch, ClearEphemerisDirection.NO_CLEAR
        )
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()

        spatialInfo = (IProvideSpatialInfo(EarlyBoundTests.AG_SAT)).get_spatial_information(False)
        spatialState = spatialInfo.get_state((IMCSSegment(propagate)).initial_state.epoch)
        startTime.set_date("UTCG", str(spatialState.start_time))
        stopTime.set_date("UTCG", str(spatialState.stop_time))
        span = stopTime.span(startTime)
        # total length of ephemeris should be 13:00:01;
        Assert.assertEqual(46801, span.value)

        initialStateEpoch = convUtil.new_date("UTCG", str((IMCSSegment(initialState)).initial_state.epoch))
        timeFromEpoch = startTime.span(initialStateEpoch)
        # test that ephemeris starts at initial state epoch
        Assert.assertEqual(0, timeFromEpoch.value)

        # test that the orbits are different for the different sections

        # puts us in the middle of the one hour propagate
        firstTestPoint = startTime.add("sec", 1800)

        resInfo = dp.execute_single_elements(firstTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        # test that the second propgate is based on the pre-maneuver state

        # puts us in middle of second hour propagate
        secondTestPoint = startTime.add("sec", 5400)
        resInfo = dp.execute_single_elements(secondTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        # test that the long propagate is still intact and based on the post maneuver state

        thirdTestPoint: "Date" = startTime.add("sec", 21600)
        resInfo = dp.execute_single_elements(thirdTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertGreater(float((result[0])), 7000)

        # endregion

        # region AppendFromTimeWithManeuver

        # append from time using a post maneuver state, orbit should be higher

        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (IMCSSegment(maneuver)).run()
        (IMCSSegment(propagate1)).run()
        EarlyBoundTests.AG_VA.end_run()

        EarlyBoundTests.AG_VA.append_run_from_time(
            (IMCSSegment(propagate)).final_state.epoch, ClearEphemerisDirection.AFTER
        )
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()

        # append from time using the final time of propagate, coincident with maneuver, orbit should
        # be the postmaneuver one

        spatialInfo = (IProvideSpatialInfo(EarlyBoundTests.AG_SAT)).get_spatial_information(False)
        spatialState = spatialInfo.get_state((IMCSSegment(propagate)).initial_state.epoch)
        startTime.set_date("UTCG", str(spatialState.start_time))
        stopTime.set_date("UTCG", str(spatialState.stop_time))
        span = stopTime.span(startTime)
        # total length of ephemeris should be 2:00:00;
        Assert.assertEqual(7200, span.value)

        initialStateEpoch = convUtil.new_date("UTCG", str((IMCSSegment(initialState)).initial_state.epoch))
        timeFromEpoch = startTime.span(initialStateEpoch)
        # test that ephemeris starts at initial state epoch
        Assert.assertEqual(0, timeFromEpoch.value)

        # test that the orbits are different for the different sections

        # puts us in the middle of the one hour propagate
        firstTestPoint = startTime.add("sec", 1800)

        resInfo = dp.execute_single_elements(firstTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        # test that the second propgate is based on the post-maneuver state since
        # we picked at time and the maneuver is included in the state at that time

        # puts us in middle of second hour propagate
        secondTestPoint = startTime.add("sec", 5400)
        resInfo = dp.execute_single_elements(secondTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertGreater(float((result[0])), 7000)

        # endregion

        # region AppendFromStateClearForward
        # append run from the final state of the propagate will not include the maneuver
        # and the orbit should be the low one

        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (IMCSSegment(maneuver)).run()
        (IMCSSegment(propagate1)).run()
        EarlyBoundTests.AG_VA.end_run()

        EarlyBoundTests.AG_VA.append_run_from_state((IMCSSegment(propagate)).final_state, ClearEphemerisDirection.AFTER)
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()

        # append from state using the final state of propagate, orbit should
        # be the pre maneuver one

        spatialInfo = (IProvideSpatialInfo(EarlyBoundTests.AG_SAT)).get_spatial_information(False)
        spatialState = spatialInfo.get_state((IMCSSegment(propagate)).initial_state.epoch)
        startTime.set_date("UTCG", str(spatialState.start_time))
        stopTime.set_date("UTCG", str(spatialState.stop_time))
        span = stopTime.span(startTime)
        # total length of ephemeris should be 2:00:00;
        Assert.assertEqual(7200, span.value)

        initialStateEpoch = convUtil.new_date("UTCG", str((IMCSSegment(initialState)).initial_state.epoch))
        timeFromEpoch = startTime.span(initialStateEpoch)
        # test that ephemeris starts at initial state epoch
        Assert.assertEqual(0, timeFromEpoch.value)
        # test that the orbits are the same for the different sections

        # puts us in the middle of the one hour propagate
        firstTestPoint = startTime.add("sec", 1800)

        resInfo = dp.execute_single_elements(firstTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        # test that the second propgate is based on the pre-maneuver state since
        # we picked at state and the maneuver is not included in the state

        # puts us in middle of second hour propagate
        secondTestPoint = startTime.add("sec", 5400)
        resInfo = dp.execute_single_elements(secondTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)
        # endregion

        # region AppendFromStateClearBackwards
        # append run from the final state of the propagate will not include the maneuver
        # and the orbit should be the low one, clearing ephemeris backwards from state
        # should include only the 1 hour low propagated orbit and the rest of the 12 hour
        # high orbit.  Total span is 12 hours.

        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (IMCSSegment(maneuver)).run()
        (IMCSSegment(propagate1)).run()
        EarlyBoundTests.AG_VA.end_run()

        EarlyBoundTests.AG_VA.append_run_from_state(
            (IMCSSegment(propagate)).final_state, ClearEphemerisDirection.BEFORE
        )
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()

        # the appended run will start at the end of the first propagate and end at the end of the long propagate from the previous run
        # bookkeeping should be that the starting epoch is 1 hour after the initial state and the total
        # span is 12 hours.  The orbit in the first hour will have an SMA around 6678 and after that will be the larger one
        # post-maneuver

        spatialInfo = (IProvideSpatialInfo(EarlyBoundTests.AG_SAT)).get_spatial_information(False)
        spatialState = spatialInfo.get_state((IMCSSegment(propagate)).initial_state.epoch)
        startTime.set_date("UTCG", str(spatialState.start_time))
        stopTime.set_date("UTCG", str(spatialState.stop_time))
        span = stopTime.span(startTime)
        Assert.assertEqual(43200, span.value)  # total length of ephemeris

        initialStateEpoch = convUtil.new_date("UTCG", str((IMCSSegment(initialState)).initial_state.epoch))
        timeFromEpoch = startTime.span(initialStateEpoch)
        Assert.assertEqual(3600, timeFromEpoch.value)

        # test that the two orbits are different for the different sections

        firstTestPoint = startTime.add("sec", 1800)  # puts us in the middle of the one hour propagate

        resInfo = dp.execute_single_elements(firstTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        secondTestPoint = startTime.add("sec", 21600)  # puts us in middle of long propagate
        resInfo = dp.execute_single_elements(secondTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertGreater(float((result[0])), 7000)
        # endregion

        # region AppendFromStateDontClear
        # append run from the final state of the propagate will not include the maneuver
        # and the orbit should be the low one, keeping the hour of low orbit before and
        # also keeping the remnants of the 12 hour high orbit

        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (IMCSSegment(maneuver)).run()
        (IMCSSegment(propagate1)).run()
        EarlyBoundTests.AG_VA.end_run()

        EarlyBoundTests.AG_VA.append_run_from_state(
            (IMCSSegment(propagate)).final_state, ClearEphemerisDirection.NO_CLEAR
        )
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()

        # append from state using the final state of propagate, orbit should
        # be the pre maneuver one

        spatialInfo = (IProvideSpatialInfo(EarlyBoundTests.AG_SAT)).get_spatial_information(False)
        spatialState = spatialInfo.get_state((IMCSSegment(propagate)).initial_state.epoch)
        startTime.set_date("UTCG", str(spatialState.start_time))
        stopTime.set_date("UTCG", str(spatialState.stop_time))
        span = stopTime.span(startTime)
        # total length of ephemeris should be 13:00:00;
        Assert.assertEqual(46800, span.value)

        initialStateEpoch = convUtil.new_date("UTCG", str((IMCSSegment(initialState)).initial_state.epoch))
        timeFromEpoch = startTime.span(initialStateEpoch)
        # test that ephemeris starts at initial state epoch
        Assert.assertEqual(0, timeFromEpoch.value)

        # test that the orbits are different for the different sections

        # puts us in the middle of the one hour propagate
        firstTestPoint = startTime.add("sec", 1800)

        resInfo = dp.execute_single_elements(firstTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        # test that the second propgate is based on the pre-maneuver state

        # puts us in middle of second hour propagate
        secondTestPoint = startTime.add("sec", 5400)
        resInfo = dp.execute_single_elements(secondTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        # test that the long propagate is still intact and based on the post maneuver state

        thirdTestPoint = startTime.add("sec", 21600)
        resInfo = dp.execute_single_elements(thirdTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertGreater(float((result[0])), 7000)
        # endregion

        # region CheckInitialStateWorks

        # append run from the inital state of the maneuver will not include the maneuver
        # and the orbit should be the low one

        EarlyBoundTests.AG_VA.end_run()
        EarlyBoundTests.AG_VA.begin_run()
        (IMCSSegment(initialState)).run()
        (IMCSSegment(propagate)).run()
        (IMCSSegment(maneuver)).run()
        (IMCSSegment(propagate1)).run()
        EarlyBoundTests.AG_VA.end_run()

        EarlyBoundTests.AG_VA.append_run_from_state(
            (IMCSSegment(maneuver)).initial_state, ClearEphemerisDirection.AFTER
        )
        (StoppingCondition(propagate2.stopping_conditions["Duration"].properties)).trip = 3600
        (IMCSSegment(propagate2)).run()
        EarlyBoundTests.AG_VA.end_run()

        # append from state using the intial state of the maneuver, orbit should
        # be the pre maneuver one

        spatialInfo = (IProvideSpatialInfo(EarlyBoundTests.AG_SAT)).get_spatial_information(False)
        spatialState = spatialInfo.get_state((IMCSSegment(propagate)).initial_state.epoch)
        startTime.set_date("UTCG", str(spatialState.start_time))
        stopTime.set_date("UTCG", str(spatialState.stop_time))
        span = stopTime.span(startTime)
        # total length of ephemeris should be 2:00:00;
        Assert.assertEqual(7200, span.value)

        initialStateEpoch = convUtil.new_date("UTCG", str((IMCSSegment(initialState)).initial_state.epoch))
        timeFromEpoch = startTime.span(initialStateEpoch)
        # test that ephemeris starts at initial state epoch
        Assert.assertEqual(0, timeFromEpoch.value)
        # test that the orbits are the same for the different sections

        # puts us in the middle of the one hour propagate
        firstTestPoint = startTime.add("sec", 1800)

        resInfo = dp.execute_single_elements(firstTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        # test that the second propgate is based on the pre-maneuver state since
        # we picked at state and the maneuver is not included in the state

        # puts us in middle of second hour propagate
        secondTestPoint = startTime.add("sec", 5400)
        resInfo = dp.execute_single_elements(secondTestPoint.format("UTCG"), elems)
        result = resInfo.data_sets.get_data_set_by_name("Semimajor_Axis").get_values()
        Assert.assertLess(float((result[0])), 7000)

        # endregion

        # region ResetToBefore

        TestBase.LoadTestScenario(Path.Combine("AstrogatorTests", "AstrogatorTests.sc"))
        EarlyBoundTests.AG_SAT = Satellite(TestBase.Application.current_scenario.children["Satellite1"])
        EarlyBoundTests.AG_SAT.set_propagator_type(PropagatorType.ASTROGATOR)
        EarlyBoundTests.AG_VA = MCSDriver(EarlyBoundTests.AG_SAT.propagator)

    # endregion

    # region RunCodes
    def test_RunCodes(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - DiffAcrossAndValueAtOtherSatellites START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "RunCodes"), Satellite
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence", "-"), MCSTargetSequence
        )
        targSeq.action = TargetSequenceAction.RUN_ACTIVE_PROFILES

        code0: "RunCode" = RunCode.ERROR

        code: "RunCode" = driver.run_mcs()
        Assert.assertEqual(code0, code)

        code = driver.run_and_check_mcs()
        Assert.assertEqual(code0, code)

        driver.begin_run()
        try:
            (IMCSSegment(targSeq)).run()
            Assert.fail("Expected an exception, none thrown.")

        except RuntimeError as e:
            Assert.assertEqual(
                "An error occurred while running the segment.  See the Message Viewer for details, or try running the segment from the user interface.",
                str(e),
            )

        except Exception as e:
            Assert.fail(("Expected a COM exception, but got a " + type(e).FullName))

        driver.end_run()
        Assert.assertEqual(RunCode.ERROR, (IMCSSegment(targSeq)).properties.last_run_code)

        prop: "MCSPropagate" = clr.CastAs(targSeq.segments.insert(SegmentType.PROPAGATE, "Prop", "-"), MCSPropagate)
        prop.stopping_conditions["Duration"].enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        (IMCSSegment(prop)).results.add("Epoch")
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles["Differential_Corrector"], ProfileDifferentialCorrector
        )
        diffCorr.control_parameters[0].enable = True
        diffCorr.results[0].enable = True
        diffCorr.max_iterations = 1

        code = driver.run_mcs()
        code0 = RunCode.PROFILE_FAILURE
        Assert.assertEqual(code0, code)

        code = driver.run_and_check_mcs()
        Assert.assertEqual(code0, code)

        driver.begin_run()
        (IMCSSegment(targSeq)).run()
        driver.end_run()
        Assert.assertEqual(RunCode.PROFILE_FAILURE, (IMCSSegment(targSeq)).properties.last_run_code)

        driver.main_sequence.remove("TargetSequence")

        stop: "IMCSSegment" = driver.main_sequence.insert(SegmentType.STOP, "STOP", "Initial_State")

        code = driver.run_mcs()
        code0 = RunCode.STOPPED
        Assert.assertEqual(code0, code)

        code = driver.run_and_check_mcs()
        Assert.assertEqual(code0, code)

        driver.begin_run()
        stop.run()
        driver.end_run()
        Assert.assertEqual(RunCode.STOPPED, (stop).properties.last_run_code)

        driver.main_sequence.remove("STOP")

        code = driver.run_mcs()
        code0 = RunCode.MARCHING
        Assert.assertEqual(code0, code)

        code = driver.run_and_check_mcs()
        Assert.assertEqual(code0, code)

        seg: "IMCSSegment" = driver.main_sequence["Propagate"]
        driver.begin_run()
        seg.run()
        driver.end_run()
        Assert.assertEqual(RunCode.MARCHING, seg.properties.last_run_code)

        # TODO: fix NUNIT2JUNIT test conversion to handle OnPercentCompleteUpdate tests
        (ISTKObject(sat)).unload()

    def Application_OnPercentCompleteUpdate(self, args: "ProgressBarEventArguments"):
        args.cancel()

    # endregion

    # region NumIterations
    def test_NumIterations(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - NumIterations START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "NumIterations"), Satellite
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence", "-"), MCSTargetSequence
        )
        targSeq.action = TargetSequenceAction.RUN_ACTIVE_PROFILES

        prop: "MCSPropagate" = clr.CastAs(targSeq.segments.insert(SegmentType.PROPAGATE, "Prop", "-"), MCSPropagate)
        prop.stopping_conditions["Duration"].enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        (IMCSSegment(prop)).results.add("Time/Duration")

        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles["Differential_Corrector"], ProfileDifferentialCorrector
        )
        Assert.assertEqual(0, diffCorr.number_of_iterations)
        diffCorr.control_parameters[0].enable = True
        diffCorr.results[0].enable = True
        diffCorr.results[0].desired_value = 86400

        driver.run_mcs()
        Assert.assertEqual(12, diffCorr.number_of_iterations)

        # test the "Values" attribute
        Assert.assertEqual(13, Array.Length(diffCorr.control_parameters[0].values))
        Assert.assertAlmostEqual(43200.0, float(diffCorr.control_parameters[0].values[0]), delta=1e-06)
        Assert.assertAlmostEqual(46800.0, float(diffCorr.control_parameters[0].values[1]), delta=1e-06)
        Assert.assertAlmostEqual(86400.0, float(diffCorr.control_parameters[0].values[12]), delta=1e-06)

        Assert.assertEqual(13, Array.Length(diffCorr.results[0].values))
        Assert.assertAlmostEqual(43200.0, float(diffCorr.results[0].values[0]), delta=1e-06)
        Assert.assertAlmostEqual(46800.0, float(diffCorr.results[0].values[1]), delta=1e-06)
        Assert.assertAlmostEqual(86400.0, float(diffCorr.results[0].values[12]), delta=1e-06)

        # make sure Values are being treated as a quantity
        TestBase.Application.current_scenario.root.units_preferences.set_current_unit("TimeUnit", "day")
        Assert.assertAlmostEqual(1.0, float(diffCorr.control_parameters[0].values[12]), delta=1e-06)
        Assert.assertAlmostEqual(1.0, float(diffCorr.results[0].values[12]), delta=1e-06)
        TestBase.Application.current_scenario.root.units_preferences.set_current_unit("TimeUnit", "sec")

        # test "Values" for dates
        diffCorr.control_parameters[0].enable = False
        diffCorr.results[0].enable = False
        initialStateSeg: "MCSInitialState" = clr.CastAs(driver.main_sequence["Initial_State"], MCSInitialState)
        initialStateSeg.orbit_epoch = "01 Jul 2000 12:00:00"

        prop.stopping_conditions["Duration"].active = False

        epochStop: "StoppingConditionElement" = prop.stopping_conditions.add("Epoch")
        epochStop.active = True
        epochStop.enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        stop: "StoppingCondition" = clr.CastAs(epochStop.properties, StoppingCondition)
        stop.trip = "02 Jul 2000 12:00:00.000"

        (IMCSSegment(prop)).results.add("Epoch")

        epochControl: "DifferentialCorrectorControl" = diffCorr.control_parameters.get_control_by_paths(
            "Prop", "StoppingConditions.Epoch.TripValue"
        )
        epochResult: "DifferentialCorrectorResult" = diffCorr.results.get_result_by_paths("Prop", "Epoch")

        epochControl.enable = True
        epochControl.max_step = 3600.0

        epochResult.enable = True
        epochResult.desired_value = "2 Jul 2000 14:00:00.000"

        driver.run_mcs()

        Assert.assertEqual("2 Jul 2000 14:00:00.000", epochControl.values[2])
        Assert.assertEqual("2 Jul 2000 14:00:00.000", epochResult.values[2])

        (ISTKObject(sat)).unload()

    # endregion

    # region CustomUnits
    @category("ExcludeOnLinux")
    def test_CustomUnits(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - NumIterations START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "CustomUnits"), Satellite
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "TargetSequence", "-"), MCSTargetSequence
        )
        targSeq.action = TargetSequenceAction.RUN_ACTIVE_PROFILES

        prop: "MCSPropagate" = clr.CastAs(targSeq.segments.insert(SegmentType.PROPAGATE, "Prop", "-"), MCSPropagate)
        prop.stopping_conditions["Duration"].enable_control_parameter(ControlStoppingCondition.TRIP_VALUE)
        (IMCSSegment(prop)).results.add("Time/Duration")
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles["Differential_Corrector"], ProfileDifferentialCorrector
        )

        control: "DifferentialCorrectorControl" = diffCorr.control_parameters[0]
        control.enable = True
        control.use_custom_display_unit = True
        Assert.assertTrue(control.use_custom_display_unit)
        control.use_custom_display_unit = False
        Assert.assertFalse(control.use_custom_display_unit)
        with pytest.raises(Exception):
            control.custom_display_unit = "hr"
        control.use_custom_display_unit = True
        control.custom_display_unit = "hr"
        Assert.assertEqual("hr", control.custom_display_unit)

        result: "DifferentialCorrectorResult" = diffCorr.results[0]
        result.enable = True
        result.use_custom_display_unit = True
        Assert.assertTrue(result.use_custom_display_unit)
        result.use_custom_display_unit = False
        Assert.assertFalse(result.use_custom_display_unit)
        with pytest.raises(Exception):
            result.custom_display_unit = "hr"
        result.use_custom_display_unit = True
        result.custom_display_unit = "hr"
        Assert.assertEqual("hr", result.custom_display_unit)

        (ISTKObject(sat)).unload()

    # endregion

    # region GeodeticInitState
    def test_GeodeticInitState(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - GeodeticInitState START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "GeodeticInitState"), Satellite
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        initState: "MCSInitialState" = clr.CastAs(driver.main_sequence["Initial_State"], MCSInitialState)
        initState.coord_system_name = "CentralBody/Earth Inertial"
        with pytest.raises(Exception):
            initState.set_element_type(ElementSetType.GEODETIC)
        initState.coord_system_name = "CentralBody/Earth Fixed"
        initState.set_element_type(ElementSetType.GEODETIC)
        Assert.assertEqual(ElementSetType.GEODETIC, initState.element_type)
        geodetic: "ElementGeodetic" = clr.CastAs(initState.element, ElementGeodetic)
        Assert.assertIsNotNone(geodetic)

        geodetic.latitude = 45
        Assert.assertAlmostEqual(45, float(geodetic.latitude), delta=1e-09)
        with pytest.raises(Exception):
            geodetic.latitude = 100

        geodetic.longitude = 135
        Assert.assertAlmostEqual(135, float(geodetic.longitude), delta=1e-09)

        geodetic.altitude = 150
        Assert.assertAlmostEqual(150, float(geodetic.altitude), delta=1e-09)
        with pytest.raises(Exception):
            geodetic.altitude = -1000

        geodetic.radius_magnitude = 7000
        Assert.assertAlmostEqual(7000, float(geodetic.radius_magnitude), delta=1e-09)
        with pytest.raises(Exception):
            geodetic.radius_magnitude = 5000

        geodetic.latitude_rate = 0.001
        Assert.assertAlmostEqual(0.001, float(geodetic.latitude_rate), delta=1e-09)

        geodetic.longitude_rate = 0.001
        Assert.assertAlmostEqual(0.001, float(geodetic.longitude_rate), delta=1e-09)

        geodetic.altitude_rate = 0.001
        Assert.assertAlmostEqual(0.001, float(geodetic.altitude_rate), delta=1e-09)

        geodetic.radius_rate = 0.001
        Assert.assertAlmostEqual(0.001, float(geodetic.radius_rate), delta=1e-09)

        components: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)
        geodeticElems: "ComponentInfoCollection" = components.get_folder("Calculation Objects").get_folder("Geodetic")
        geodeticElem: "StateCalcGeodeticElem" = clr.CastAs(
            (ICloneable(geodeticElems["LatitudeRate"])).clone_object(), StateCalcGeodeticElem
        )
        Assert.assertIsNotNone(geodeticElem)
        geodeticElem.central_body_name = "Jupiter"
        Assert.assertEqual("Jupiter", geodeticElem.central_body_name)

        (ISTKObject(sat)).unload()

    # endregion

    # region NormalizedVectors
    def test_NormalizedVectors(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - GeodeticInitState START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "NormalizedVectors"), Satellite
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)

        initState: "MCSInitialState" = clr.CastAs(driver.main_sequence["Initial_State"], MCSInitialState)
        initState.set_element_type(ElementSetType.CARTESIAN)
        cart: "ElementCartesian" = clr.CastAs(initState.element, ElementCartesian)
        cart.x = 5000
        cart.y = 5000
        cart.z = 5000
        vecX: "StateCalcVectorX" = clr.CastAs((IMCSSegment(initState)).results.add("Vector/Vector X"), StateCalcVectorX)
        vecX.vector_name = "Satellite/NormalizedVectors Position"
        vecX.unit_dimension = "DistanceUnit"

        vecY: "StateCalcVectorY" = clr.CastAs((IMCSSegment(initState)).results.add("Vector/Vector Y"), StateCalcVectorY)
        vecY.vector_name = "Satellite/NormalizedVectors Position"
        vecY.unit_dimension = "DistanceUnit"

        vecZ: "StateCalcVectorZ" = clr.CastAs((IMCSSegment(initState)).results.add("Vector/Vector Z"), StateCalcVectorZ)
        vecZ.vector_name = "Satellite/NormalizedVectors Position"
        vecZ.unit_dimension = "DistanceUnit"

        driver.run_mcs()

        Assert.assertAlmostEqual(5000, float((IMCSSegment(initState)).get_result_value("Vector_X")), delta=1e-09)
        Assert.assertAlmostEqual(5000, float((IMCSSegment(initState)).get_result_value("Vector_Y")), delta=1e-09)
        Assert.assertAlmostEqual(5000, float((IMCSSegment(initState)).get_result_value("Vector_Z")), delta=1e-09)

        vecX.normalize = True
        vecY.normalize = True
        vecZ.normalize = True

        Assert.assertEqual("Unitless", vecX.unit_dimension)
        Assert.assertEqual("Unitless", vecY.unit_dimension)
        Assert.assertEqual("Unitless", vecZ.unit_dimension)

        Assert.assertAlmostEqual(
            0.5773502691896258, float((IMCSSegment(initState)).get_result_value("Vector_X")), delta=1e-09
        )
        Assert.assertAlmostEqual(
            0.5773502691896258, float((IMCSSegment(initState)).get_result_value("Vector_Y")), delta=1e-09
        )
        Assert.assertAlmostEqual(
            0.5773502691896258, float((IMCSSegment(initState)).get_result_value("Vector_Z")), delta=1e-09
        )
        (ISTKObject(sat)).unload()

    # endregion

    # region ManeuverSummary
    def test_ManeuverSummary(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - ManeuverSummary START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "ManeuverSummary"), Satellite
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)

        # set up the epochs
        scene: "Scenario" = Scenario(TestBase.Application.current_scenario)
        scene.stop_time = "3 Jan 2010 12:00:00.000"
        scene.start_time = "1 Jan 2010 12:00:00.000"
        scene.epoch = "1 Jan 2010 12:00:00.000"

        initState: "MCSInitialState" = clr.CastAs(driver.main_sequence["Initial_State"], MCSInitialState)
        initState.orbit_epoch = "2 Jan 2010 12:00:00.000"

        # set up the MCS
        man1: "MCSManeuver" = clr.CastAs(driver.main_sequence.insert(SegmentType.MANEUVER, "Man1", "-"), MCSManeuver)
        man1.set_maneuver_type(ManeuverType.FINITE)
        man1Fin: "ManeuverFinite" = clr.CastAs(man1.maneuver, ManeuverFinite)
        man1FinStop: "StoppingCondition" = clr.CastAs(
            man1Fin.propagator.stopping_conditions[0].properties, StoppingCondition
        )
        man1FinStop.trip = 300.0

        prop2: "MCSPropagate" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.PROPAGATE, "Prop2", "-"), MCSPropagate
        )
        prop2Stop: "StoppingCondition" = clr.CastAs(prop2.stopping_conditions[0].properties, StoppingCondition)
        prop2Stop.trip = 1000.0

        man2: "MCSManeuver" = clr.CastAs(driver.main_sequence.insert(SegmentType.MANEUVER, "Man2", "-"), MCSManeuver)
        man2.set_maneuver_type(ManeuverType.FINITE)
        man2Fin: "ManeuverFinite" = clr.CastAs(man2.maneuver, ManeuverFinite)
        man2FinStop: "StoppingCondition" = clr.CastAs(
            man2Fin.propagator.stopping_conditions[0].properties, StoppingCondition
        )
        man2FinStop.trip = 300.0

        prop3: "MCSPropagate" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.PROPAGATE, "Prop3", "-"), MCSPropagate
        )
        prop3Stop: "StoppingCondition" = clr.CastAs(prop3.stopping_conditions[0].properties, StoppingCondition)
        prop3Stop.trip = 1000.0

        man3: "MCSManeuver" = clr.CastAs(driver.main_sequence.insert(SegmentType.MANEUVER, "Man3", "-"), MCSManeuver)
        man3.set_maneuver_type(ManeuverType.FINITE)
        man3Fin: "ManeuverFinite" = clr.CastAs(man3.maneuver, ManeuverFinite)
        man3FinStop: "StoppingCondition" = clr.CastAs(
            man3Fin.propagator.stopping_conditions[0].properties, StoppingCondition
        )
        man3FinStop.trip = 300.0

        prop4: "MCSPropagate" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.PROPAGATE, "Prop4", "-"), MCSPropagate
        )
        prop4Stop: "StoppingCondition" = clr.CastAs(prop4.stopping_conditions[0].properties, StoppingCondition)
        prop4Stop.trip = 1000.0

        # run the MCS
        driver.run_mcs()

        # Run the data provider
        satObj: "ISTKObject" = clr.CastAs(sat, ISTKObject)
        intvl: "DataProviderInterval" = clr.CastAs(satObj.data_providers["Maneuver Summary"], DataProviderInterval)
        result: "DataProviderResult" = intvl.execute(scene.start_time, scene.stop_time)
        intervals: "DataProviderResultIntervalCollection" = result.intervals

        Assert.assertEqual("3 Jan 2010 00:00:00.000", intervals[0].start_time)
        Assert.assertEqual("3 Jan 2010 00:48:20.000", intervals[0].stop_time)

        Assert.assertEqual(9, intervals[0].data_sets.count)
        Assert.assertEqual(3, intervals[0].data_sets[0].count)

        Assert.assertEqual("Maneuver Number", intervals[0].data_sets[0].element_name)
        dataSet = intervals[0].data_sets[0].get_values()
        Assert.assertEqual(1, dataSet[0])
        Assert.assertEqual(2, dataSet[1])
        Assert.assertEqual(3, dataSet[2])

        Assert.assertEqual("Segment", intervals[0].data_sets[1].element_name)
        dataSet = intervals[0].data_sets[1].get_values()
        Assert.assertEqual("Man1", dataSet[0])
        Assert.assertEqual("Man2", dataSet[1])
        Assert.assertEqual("Man3", dataSet[2])

        Assert.assertEqual("Start Time", intervals[0].data_sets[2].element_name)
        dataSet = intervals[0].data_sets[2].get_values()
        Assert.assertEqual("3 Jan 2010 00:00:00.000000000", dataSet[0])
        Assert.assertEqual("3 Jan 2010 00:21:40.000000000", dataSet[1])
        Assert.assertEqual("3 Jan 2010 00:43:20.000000000", dataSet[2])

        Assert.assertEqual("Stop Time", intervals[0].data_sets[3].element_name)
        dataSet = intervals[0].data_sets[3].get_values()
        Assert.assertEqual("3 Jan 2010 00:05:00.000000000", dataSet[0])
        Assert.assertEqual("3 Jan 2010 00:26:40.000000000", dataSet[1])
        Assert.assertEqual("3 Jan 2010 00:48:20.000000000", dataSet[2])

        Assert.assertEqual("Duration", intervals[0].data_sets[4].element_name)
        dataSet = intervals[0].data_sets[4].get_values()
        Assert.assertEqual(300.0, dataSet[0])
        Assert.assertEqual(300.0, dataSet[1])
        Assert.assertEqual(300.0, dataSet[2])

        Assert.assertEqual("Finite Burn Duration", intervals[0].data_sets[5].element_name)
        dataSet = intervals[0].data_sets[5].get_values()
        Assert.assertEqual(300.0, dataSet[0])
        Assert.assertEqual(300.0, dataSet[1])
        Assert.assertEqual(300.0, dataSet[2])

        Assert.assertEqual("Delta V", intervals[0].data_sets[6].element_name)
        dataSet = intervals[0].data_sets[6].get_values()
        Assert.assertAlmostEqual(2039.24, float(dataSet[0]), delta=0.02)
        Assert.assertAlmostEqual(0.0, float(dataSet[1]), delta=0.02)
        Assert.assertAlmostEqual(0.0, float(dataSet[2]), delta=0.02)

        Assert.assertEqual("Fuel Used", intervals[0].data_sets[7].element_name)
        dataSet = intervals[0].data_sets[7].get_values()
        Assert.assertAlmostEqual(50.0, float(dataSet[0]), delta=0.02)
        Assert.assertAlmostEqual(0.0, float(dataSet[1]), delta=0.02)
        Assert.assertAlmostEqual(0.0, float(dataSet[2]), delta=0.02)

        Assert.assertEqual("Thruster/Engine", intervals[0].data_sets[8].element_name)
        dataSet = intervals[0].data_sets[8].get_values()
        Assert.assertEqual("Constant_Thrust_and_Isp", dataSet[0])
        Assert.assertEqual("Constant_Thrust_and_Isp", dataSet[1])
        Assert.assertEqual("Constant_Thrust_and_Isp", dataSet[2])

        # now try a b/w sequence
        bwSeq: "MCSBackwardSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.BACKWARD_SEQUENCE, "Backwards Sequence", "Propagate"),
            MCSBackwardSequence,
        )

        driver.main_sequence.cut("Propagate")
        bwSeq.segments.paste("-")
        driver.main_sequence.cut("Man1")
        bwSeq.segments.paste("-")
        driver.main_sequence.cut("Prop2")
        bwSeq.segments.paste("-")
        driver.main_sequence.cut("Man2")
        bwSeq.segments.paste("-")
        driver.main_sequence.cut("Prop3")
        bwSeq.segments.paste("-")
        driver.main_sequence.cut("Man3")
        bwSeq.segments.paste("-")
        driver.main_sequence.cut("Prop4")
        bwSeq.segments.paste("-")

        driver.run_mcs()

        # Run the data provider again
        intvl = clr.CastAs(satObj.data_providers["Maneuver Summary"], DataProviderInterval)
        result = intvl.execute(scene.start_time, scene.stop_time)
        intervals = result.intervals

        Assert.assertEqual("1 Jan 2010 23:11:40.000", intervals[0].start_time)
        Assert.assertEqual("2 Jan 2010 00:00:00.000", intervals[0].stop_time)

        Assert.assertEqual(9, intervals[0].data_sets.count)
        Assert.assertEqual(3, intervals[0].data_sets[0].count)

        Assert.assertEqual("Maneuver Number", intervals[0].data_sets[0].element_name)
        dataSet = intervals[0].data_sets[0].get_values()
        Assert.assertEqual(1, dataSet[0])
        Assert.assertEqual(2, dataSet[1])
        Assert.assertEqual(3, dataSet[2])

        Assert.assertEqual("Segment", intervals[0].data_sets[1].element_name)
        dataSet = intervals[0].data_sets[1].get_values()
        Assert.assertEqual("Backwards_Sequence.Man1", dataSet[0])
        Assert.assertEqual("Backwards_Sequence.Man2", dataSet[1])
        Assert.assertEqual("Backwards_Sequence.Man3", dataSet[2])

        Assert.assertEqual("Start Time", intervals[0].data_sets[2].element_name)
        dataSet = intervals[0].data_sets[2].get_values()
        Assert.assertEqual("1 Jan 2010 23:55:00.000000000", dataSet[0])
        Assert.assertEqual("1 Jan 2010 23:33:20.000000000", dataSet[1])
        Assert.assertEqual("1 Jan 2010 23:11:40.000000000", dataSet[2])

        Assert.assertEqual("Stop Time", intervals[0].data_sets[3].element_name)
        dataSet = intervals[0].data_sets[3].get_values()
        Assert.assertEqual("2 Jan 2010 00:00:00.000000000", dataSet[0])
        Assert.assertEqual("1 Jan 2010 23:38:20.000000000", dataSet[1])
        Assert.assertEqual("1 Jan 2010 23:16:40.000000000", dataSet[2])

        Assert.assertEqual("Duration", intervals[0].data_sets[4].element_name)
        dataSet = intervals[0].data_sets[4].get_values()
        Assert.assertEqual(300.0, dataSet[0])
        Assert.assertEqual(300.0, dataSet[1])
        Assert.assertEqual(300.0, dataSet[2])

        Assert.assertEqual("Finite Burn Duration", intervals[0].data_sets[5].element_name)
        dataSet = intervals[0].data_sets[5].get_values()
        Assert.assertEqual(300.0, dataSet[0])
        Assert.assertEqual(300.0, dataSet[1])
        Assert.assertEqual(300.0, dataSet[2])

        Assert.assertEqual("Delta V", intervals[0].data_sets[6].element_name)
        dataSet = intervals[0].data_sets[6].get_values()
        Assert.assertAlmostEqual(1212.15, float(dataSet[0]), delta=0.02)
        Assert.assertAlmostEqual(827.09, float(dataSet[1]), delta=0.02)
        Assert.assertAlmostEqual(0.0, float(dataSet[2]), delta=0.02)

        Assert.assertEqual("Fuel Used", intervals[0].data_sets[7].element_name)
        dataSet = intervals[0].data_sets[7].get_values()
        Assert.assertAlmostEqual(50.99, float(dataSet[0]), delta=0.02)
        Assert.assertAlmostEqual(49.01, float(dataSet[1]), delta=0.02)
        Assert.assertAlmostEqual(0.0, float(dataSet[2]), delta=0.02)

        Assert.assertEqual("Thruster/Engine", intervals[0].data_sets[8].element_name)
        dataSet = intervals[0].data_sets[8].get_values()
        Assert.assertEqual("Constant_Thrust_and_Isp", dataSet[0])
        Assert.assertEqual("Constant_Thrust_and_Isp", dataSet[1])
        Assert.assertEqual("Constant_Thrust_and_Isp", dataSet[2])

        (ISTKObject(sat)).unload()

    # endregion

    # region ScriptingToolParameters
    @category("ExcludeOnLinux")
    def test_ScriptingToolParameters(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - ScriptingToolParameters START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "ScriptingToolParams"),
            Satellite,
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        driver.main_sequence.insert(SegmentType.SEQUENCE, "Sequence", "-")
        driver.main_sequence.cut("Propagate")
        sequence: "IMCSSequence" = IMCSSequence(driver.main_sequence["Sequence"])
        prop: "MCSPropagate" = clr.CastAs(sequence.segments.paste("-"), MCSPropagate)
        sequence.scripting_tool.enable = True
        parameter: "ScriptingParameter" = sequence.scripting_tool.parameters.add("Parameter")

        # region ENG57636 / ENG59714 / ENG 59760
        # Parameters have dimension and units and min and max.

        # region ChangingUnits
        parameter.type = ScriptingParameterType.QUANTITY
        parameter.dimension = "TimeUnit"
        Assert.assertEqual("TimeUnit", parameter.dimension)
        parameter.unit = "hr"
        Assert.assertEqual("hr", parameter.unit)
        with pytest.raises(Exception):
            parameter.unit = "km"

        # this should be 60 seconds because of the object model unit prefs
        parameter.parameter_value = 60
        with pytest.raises(Exception):
            parameter.parameter_value = "bogus"

        attribute: "ScriptingSegment" = sequence.scripting_tool.segment_properties.add("Attribute")
        attribute.object_name = "Propagate"
        attribute.attribute = "StoppingConditions.Duration.TripValue"
        attribute.unit = "hr"

        sequence.scripting_tool.script_text("Attribute = Parameter;")
        sequence.apply_script()
        Assert.assertAlmostEqual(
            60, float((StoppingCondition(prop.stopping_conditions["Duration"].properties)).trip), delta=1e-09
        )

        TestBase.Application.units_preferences.set_current_unit("TimeUnit", "hr")
        parameter.use_max_value = True
        parameter.max_value = 70  # should be hours
        Assert.assertAlmostEqual(70, float(parameter.max_value), delta=1e-13)
        parameter.parameter_value = 60  # this should be 60 hours
        sequence.apply_script()
        TestBase.Application.units_preferences.set_current_unit("TimeUnit", "sec")
        Assert.assertAlmostEqual(
            (60 * 3600), float((StoppingCondition(prop.stopping_conditions["Duration"].properties)).trip), delta=1e-09
        )
        Assert.assertAlmostEqual((70 * 3600), float(parameter.max_value), delta=1e-13)
        parameter.use_min_value = False
        parameter.use_max_value = False

        # endregion

        # test setting and using the new types
        # region Boolean
        parameter.type = ScriptingParameterType.BOOLEAN
        Assert.assertEqual(ScriptingParameterType.BOOLEAN, parameter.type)
        with pytest.raises(Exception):
            parameter.dimension = "TimeUnit"
        with pytest.raises(Exception):
            parameter.unit = "hr"
        parameter.parameter_value = True
        Assert.assertEqual(True, parameter.parameter_value)
        parameter.parameter_value = False
        Assert.assertEqual(False, parameter.parameter_value)
        with pytest.raises(Exception):
            parameter.use_min_value = True
        with pytest.raises(Exception):
            parameter.use_max_value = True
        with pytest.raises(Exception):
            parameter.min_value = -1
        with pytest.raises(Exception):
            parameter.max_value = 1
        # endregion

        # region Integer
        parameter.type = ScriptingParameterType.INTEGER
        with pytest.raises(Exception):
            parameter.dimension = "TimeUnit"
        with pytest.raises(Exception):
            parameter.unit = "hr"
        parameter.parameter_value = True
        Assert.assertEqual(-1, parameter.parameter_value)  # VARIANT_TRUE is -1
        parameter.parameter_value = 1
        Assert.assertEqual(1, parameter.parameter_value)
        parameter.parameter_value = 2.1
        Assert.assertEqual(2, parameter.parameter_value)  # converted to int
        with pytest.raises(Exception):
            parameter.parameter_value = "integer"
        parameter.parameter_value = "5"
        Assert.assertEqual(5, parameter.parameter_value)
        parameter.use_max_value = True
        Assert.assertEqual(True, parameter.use_max_value)
        parameter.max_value = 100
        Assert.assertEqual(100, parameter.max_value)
        with pytest.raises(Exception):
            parameter.parameter_value = 101
        parameter.use_min_value = True
        Assert.assertEqual(True, parameter.use_min_value)
        parameter.min_value = -100
        Assert.assertEqual(-100, parameter.min_value)
        with pytest.raises(Exception):
            parameter.parameter_value = -101
        parameter.use_min_value = False
        parameter.use_max_value = False
        with pytest.raises(Exception):
            parameter.max_value = 100
        with pytest.raises(Exception):
            parameter.min_value = 100
        # endregion

        # region Double
        parameter.type = ScriptingParameterType.DOUBLE
        with pytest.raises(Exception):
            parameter.dimension = "TimeUnit"
        with pytest.raises(Exception):
            parameter.unit = "hr"
        parameter.parameter_value = True
        Assert.assertEqual(-1, parameter.parameter_value)  # VARIANT_TRUE is -1
        parameter.parameter_value = 1.1
        Assert.assertEqual(1.1, parameter.parameter_value)
        with pytest.raises(Exception):
            parameter.parameter_value = "integer"
        parameter.parameter_value = "5.4"
        Assert.assertEqual(5.4, parameter.parameter_value)
        with pytest.raises(Exception):
            parameter.max_value = 100.4
        with pytest.raises(Exception):
            parameter.min_value = 100.4
        parameter.use_max_value = True
        Assert.assertEqual(True, parameter.use_max_value)
        parameter.max_value = 100.4
        Assert.assertAlmostEqual(100.4, float(parameter.max_value), delta=1e-13)
        with pytest.raises(Exception):
            parameter.parameter_value = 101.8
        parameter.use_min_value = True
        Assert.assertEqual(True, parameter.use_min_value)
        parameter.min_value = -100.4
        Assert.assertAlmostEqual(-100.4, float(parameter.min_value), delta=1e-13)
        with pytest.raises(Exception):
            parameter.parameter_value = -101.8
        parameter.use_min_value = False
        parameter.use_max_value = False
        with pytest.raises(Exception):
            parameter.max_value = 100
        with pytest.raises(Exception):
            parameter.min_value = 100
        # endregion

        # region Quantity
        parameter.type = ScriptingParameterType.QUANTITY
        parameter.dimension = "TimeUnit"
        Assert.assertEqual("TimeUnit", parameter.dimension)
        parameter.unit = "hr"
        Assert.assertEqual("hr", parameter.unit)
        with pytest.raises(Exception):
            parameter.dimension = "NoDimension"
        with pytest.raises(Exception):
            parameter.unit = "km"
        parameter.parameter_value = 1.1
        Assert.assertEqual(1.1, parameter.parameter_value)
        with pytest.raises(Exception):
            parameter.parameter_value = "quantity"
        parameter.parameter_value = "5.4"
        Assert.assertEqual(5.4, parameter.parameter_value)
        with pytest.raises(Exception):
            parameter.max_value = 100.4
        with pytest.raises(Exception):
            parameter.min_value = 100.4
        parameter.use_max_value = True
        Assert.assertEqual(True, parameter.use_max_value)
        parameter.max_value = 100.4
        Assert.assertAlmostEqual(100.4, float(parameter.max_value), delta=1e-13)
        with pytest.raises(Exception):
            parameter.parameter_value = 101.8
        parameter.use_min_value = True
        Assert.assertEqual(True, parameter.use_min_value)
        parameter.min_value = -100.4
        Assert.assertAlmostEqual(-100.4, float(parameter.min_value), delta=1e-13)
        with pytest.raises(Exception):
            parameter.parameter_value = -101.8
        parameter.use_min_value = False
        parameter.use_max_value = False
        with pytest.raises(Exception):
            parameter.max_value = 100
        with pytest.raises(Exception):
            parameter.min_value = 100
        # endregion

        # region Date
        parameter.type = ScriptingParameterType.DATE
        with pytest.raises(Exception):
            parameter.dimension = "DateFormat"
        parameter.unit = "EpSec"
        Assert.assertEqual("EpSec", parameter.unit)

        # switch object model to use epsec
        TestBase.Application.units_preferences.set_current_unit("DateFormat", "EpSec")
        parameter.parameter_value = 0.0
        with pytest.raises(Exception):
            parameter.max_value = 100.4
        with pytest.raises(Exception):
            parameter.min_value = 100.4
        parameter.use_max_value = True
        Assert.assertEqual(True, parameter.use_max_value)
        Console.WriteLine(("param date value is " + str(parameter.parameter_value)))
        parameter.max_value = 100.4
        Assert.assertAlmostEqual(100.4, float(parameter.max_value), delta=1e-13)
        with pytest.raises(Exception):
            parameter.parameter_value = 101.8
        parameter.use_min_value = True
        Assert.assertEqual(True, parameter.use_min_value)
        parameter.min_value = -100.4
        Assert.assertAlmostEqual(-100.4, float(parameter.min_value), delta=1e-13)
        with pytest.raises(Exception):
            parameter.parameter_value = -101.8
        parameter.use_min_value = False
        parameter.use_max_value = False
        with pytest.raises(Exception):
            parameter.max_value = 100
        with pytest.raises(Exception):
            parameter.min_value = 100

        parameter.unit = "UTCG"
        Assert.assertEqual("UTCG", parameter.unit)
        TestBase.Application.units_preferences.set_current_unit("DateFormat", "UTCG")
        parameter.parameter_value = "21 Dec 2012 12:00:00"
        Assert.assertEqual("21 Dec 2012 12:00:00.000", parameter.parameter_value)
        with pytest.raises(Exception):
            parameter.max_value = "21 Dec 2012 13:00:00"
        with pytest.raises(Exception):
            parameter.min_value = "21 Dec 2012 11:00:00"
        parameter.use_max_value = True
        Assert.assertEqual(True, parameter.use_max_value)
        with pytest.raises(Exception):
            parameter.max_value = 100.4

        parameter.max_value = "21 Dec 2012 13:00:00"
        Assert.assertEqual("21 Dec 2012 13:00:00.000", parameter.max_value)
        with pytest.raises(Exception):
            parameter.parameter_value = "21 Dec 2012 13:01:00"
        parameter.use_min_value = True
        Assert.assertEqual(True, parameter.use_min_value)
        with pytest.raises(Exception):
            parameter.min_value = -100.4
        parameter.min_value = "21 Dec 2012 11:00:00"
        Assert.assertEqual("21 Dec 2012 11:00:00.000", parameter.min_value)
        with pytest.raises(Exception):
            parameter.parameter_value = "21 Dec 2012 10:59:00.000"
        parameter.use_min_value = False
        parameter.use_max_value = False
        with pytest.raises(Exception):
            parameter.max_value = "21 Dec 2012 10:59:00.000"
        with pytest.raises(Exception):
            parameter.min_value = "21 Dec 2012 10:59:00.000"
        # endregion

        # region String
        parameter.type = ScriptingParameterType.STRING
        parameter.parameter_value = "Awesome"
        with pytest.raises(Exception):
            parameter.dimension = "TimeUnit"
        with pytest.raises(Exception):
            parameter.unit = "hr"
        Assert.assertEqual("Awesome", parameter.parameter_value)
        with pytest.raises(Exception):
            parameter.use_min_value = True
        with pytest.raises(Exception):
            parameter.use_max_value = True
        with pytest.raises(Exception):
            parameter.min_value = "min"
        with pytest.raises(Exception):
            parameter.max_value = "max"
        # endregion

        # region Enumeration
        parameter.type = ScriptingParameterType.ENUMERATION
        enumChoices: "ScriptingParameterEnumerationChoiceCollection" = parameter.enumeration_choices
        choice1: "ScriptingParameterEnumerationChoice" = enumChoices[0]
        choice1A: "ScriptingParameterEnumerationChoice" = enumChoices.get_item_by_index(0)
        choice1B: "ScriptingParameterEnumerationChoice" = enumChoices.get_item_by_name(choice1.name)
        Assert.assertEqual(
            choice1.name,
            choice1A.name,
            "propget and GetItemByIndex should return same ScriptingParameterEnumerationChoice",
        )
        Assert.assertEqual(
            choice1.name,
            choice1B.name,
            "propget and GetItemByName should return same ScriptingParameterEnumerationChoice",
        )
        choice1.name = "Enum1"
        Assert.assertEqual("Enum1", choice1.name)
        choice1.value = 15
        Assert.assertEqual(15, choice1.value)
        choice2: "ScriptingParameterEnumerationChoice" = enumChoices.add("Enum2")
        Assert.assertEqual(2, parameter.enumeration_choices.count)
        parameter.enumeration_choices.remove("Enum2")
        Assert.assertEqual(1, parameter.enumeration_choices.count)
        choice2 = parameter.enumeration_choices.insert_copy(choice1)
        Assert.assertEqual(2, parameter.enumeration_choices.count)
        Assert.assertEqual("Enum2", choice2.name)
        Assert.assertEqual(0, choice2.value)  # value required to be unique.
        parameter.enumeration_choices.cut("Enum2")
        choice2 = parameter.enumeration_choices.paste()
        Assert.assertEqual(2, parameter.enumeration_choices.count)
        Assert.assertEqual("Enum2", choice2.name)
        enumChoices.add("Enum3")
        parameter.parameter_value = "Enum2"
        Assert.assertEqual("Enum2", parameter.parameter_value)
        with pytest.raises(Exception):
            parameter.dimension = "TimeUnit"
        with pytest.raises(Exception):
            parameter.unit = "hr"
        with pytest.raises(Exception):
            parameter.use_min_value = True
        with pytest.raises(Exception):
            parameter.use_max_value = True
        with pytest.raises(Exception):
            parameter.min_value = "min"
        with pytest.raises(Exception):
            parameter.max_value = "max"
        # endregion

        rttip: "IRuntimeTypeInfoProvider" = clr.CastAs(enumChoices, IRuntimeTypeInfoProvider)
        Assert.assertIsNotNone(rttip)
        rtti: "RuntimeTypeInfo" = rttip.provide_runtime_type_info
        if rtti.is_collection:
            i: int = 0
            while i < rtti.count:
                pi: "PropertyInfo" = rtti.get_item(i)
                rttip2: "IRuntimeTypeInfoProvider" = clr.CastAs(pi.get_value(), IRuntimeTypeInfoProvider)
                if rttip2 != None:
                    rtti2: "RuntimeTypeInfo" = rttip2.provide_runtime_type_info
                    EarlyBoundTests.ScriptingToolParametersCheckNameValue(
                        enumChoices[i].name, enumChoices[i].value, rtti2
                    )

                i += 1

        # endregion

        # region ENG57699
        # Parameters can be strings.
        attribute.attribute = "Propagator"
        parameter.type = ScriptingParameterType.STRING
        Assert.assertEqual(ScriptingParameterType.STRING, parameter.type)
        parameter.parameter_value = "Earth J2"
        sequence.apply_script()
        Assert.assertEqual("Earth J2", prop.propagator_name)

        # endregion

        # region ENG57878
        # Parameter values can be inherited from previous profiles.
        driver.main_sequence.remove("Sequence")

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence", "-"), MCSTargetSequence
        )
        targSeq.segments.insert(SegmentType.PROPAGATE, "Propagate", "-")
        dc1: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles["Differential_Corrector"], ProfileDifferentialCorrector
        )
        dc1.scripting_tool.enable = True
        param: "ScriptingParameter" = dc1.scripting_tool.parameters.add("Parameter")
        # set up some initial parameter values
        param.type = ScriptingParameterType.QUANTITY
        param.dimension = "TimeUnit"
        param.unit = "hr"
        param.parameter_value = "21"

        # places you shouldn't be able to inherit:  first profile, standalone profiles, sequence scripting tools
        with pytest.raises(Exception):
            param.inherit_value = True
        scriptTool: "ProfileScriptingTool" = clr.CastAs(targSeq.profiles.add("Scripting Tool"), ProfileScriptingTool)
        scriptTool.enable = True
        standAloneParam: "ScriptingParameter" = scriptTool.parameters.add("Parameter")
        with pytest.raises(Exception):
            standAloneParam.inherit_value = True
        standAloneSeq: "IMCSSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.SEQUENCE, "Sequence", "-"), IMCSSequence
        )
        standAloneSeq.scripting_tool.enable = True
        seqParam: "ScriptingParameter" = standAloneSeq.scripting_tool.parameters.add("Parameter")
        with pytest.raises(Exception):
            seqParam.inherit_value = True
        targSeq.profiles.remove("Scripting Tool")
        driver.main_sequence.remove("Sequence")

        # add a second differential corrector
        dc2: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add("Differential_Corrector"), ProfileDifferentialCorrector
        )
        dc2.scripting_tool.enable = True
        param2: "ScriptingParameter" = dc2.scripting_tool.parameters.add("Parameter")

        # now with identically named parameters we can get somewhere
        # set up some initial values
        param2.type = ScriptingParameterType.QUANTITY
        param2.dimension = "DistanceUnit"
        param2.unit = "km"
        param2.parameter_value = 42

        param2.inherit_value = True
        Assert.assertEqual(True, param2.inherit_value)

        # all values should now be identical to the first parameters.
        Assert.assertEqual(param.type, param2.type)
        Assert.assertEqual(param.dimension, param2.dimension)
        Assert.assertEqual(param.unit, param2.unit)
        Assert.assertEqual(param.parameter_value, param2.parameter_value)

        # turn off inherit and everything should go back to before
        param2.inherit_value = False
        Assert.assertEqual("DistanceUnit", param2.dimension)
        Assert.assertEqual("km", param2.unit)
        Assert.assertEqual(42, float(param2.parameter_value))

        # change name and shouldn't be able to inherit
        param2.inherit_value = True
        param2.name = "NewName"
        Assert.assertEqual(False, param2.inherit_value)
        param2.name = "Parameter"

        # when inherit is on, the second parameter should inherit all properties from first and shouldn't be able to set them
        param.type = ScriptingParameterType.QUANTITY
        param.dimension = "TimeUnit"
        param.unit = "hr"
        param.parameter_value = "21"
        param2.inherit_value = True
        Assert.assertEqual(ScriptingParameterType.QUANTITY, param2.type)
        with pytest.raises(Exception):
            param2.type = ScriptingParameterType.INTEGER
        Assert.assertEqual("TimeUnit", param2.dimension)
        with pytest.raises(Exception):
            param2.dimension = "TimeUnit"
        Assert.assertEqual("hr", param2.unit)
        with pytest.raises(Exception):
            param2.unit = "hr"
        Assert.assertEqual(21, param2.parameter_value)
        with pytest.raises(Exception):
            param2.parameter_value = 21

        # rename the first guy and see that inherit is disabled
        param.name = "Rename"
        Assert.assertEqual(False, param2.inherit_value)
        param.name = "Parameter"

        # change the name of the inherited parameter to another one
        anotherParam: "ScriptingParameter" = dc1.scripting_tool.parameters.add("AnotherParam")
        anotherParam.type = ScriptingParameterType.QUANTITY
        anotherParam.dimension = "AngleUnit"
        anotherParam.unit = "rad"
        anotherParam.parameter_value = 2.6
        param2.name = anotherParam.name
        Assert.assertEqual(anotherParam.type, param2.type)
        Assert.assertEqual(anotherParam.dimension, param2.dimension)
        Assert.assertEqual(anotherParam.unit, param2.unit)
        Assert.assertEqual(anotherParam.parameter_value, param2.parameter_value)

        # turn off the first script
        dc1.scripting_tool.enable = False
        Assert.assertEqual(False, param2.inherit_value)
        dc1.scripting_tool.enable = True
        Assert.assertEqual(True, param2.inherit_value)

        # disable first profile
        (dc1).mode = ProfileMode.NOT_ACTIVE
        Assert.assertEqual(False, param2.inherit_value)
        (dc1).mode = ProfileMode.ITERATE
        Assert.assertEqual(True, param2.inherit_value)

        # functional test...
        driver.main_sequence.remove_all()

        initState: "MCSInitialState" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.INITIAL_STATE, "Initial_State", "-"), MCSInitialState
        )
        initState.set_element_type(ElementSetType.KEPLERIAN)
        elems: "ElementKeplerian" = clr.CastAs(initState.element, ElementKeplerian)
        elems.periapsis_altitude_size = 300
        elems.eccentricity = 0.01
        elems.inclination = 28.5
        elems.raan = 0
        elems.arg_of_periapsis = 0
        elems.true_anomaly = 0

        targSeq = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence", "-"), MCSTargetSequence
        )
        man1: "MCSManeuver" = clr.CastAs(targSeq.segments.insert(SegmentType.MANEUVER, "Maneuver1", "-"), MCSManeuver)
        prop1: "MCSPropagate" = clr.CastAs(
            targSeq.segments.insert(SegmentType.PROPAGATE, "Propagate1", "-"), MCSPropagate
        )
        man2: "MCSManeuver" = clr.CastAs(targSeq.segments.insert(SegmentType.MANEUVER, "Maneuver2", "-"), MCSManeuver)
        prop2: "MCSPropagate" = clr.CastAs(
            targSeq.segments.insert(SegmentType.PROPAGATE, "Propagate2", "-"), MCSPropagate
        )

        (IMCSSegment(man1)).results.add("Maneuver/Inertial_DeltaV_Magnitude")

        prop1.stopping_conditions.add("Periapsis")
        prop1.stopping_conditions.remove("Duration")
        prop1.propagator_name = "Earth Point Mass"

        (IMCSSegment(man2)).results.add("Maneuver/Inertial_DeltaV_Magnitude")

        prop2.stopping_conditions.add("Apoapsis")
        prop2.stopping_conditions.remove("Duration")
        (IMCSSegment(prop2)).results.add("Spherical Elems/R_Mag")

        targSeq.action = TargetSequenceAction.RUN_ACTIVE_PROFILES
        targSeq.profiles.remove_all()

        chngProp: "ProfileChangePropagator" = clr.CastAs(
            targSeq.profiles.add("Change Propagator"), ProfileChangePropagator
        )
        chngProp.name = "Change Propagator1 to 2B"
        chngProp.propagator_name = "Earth Point Mass"

        chngProp = clr.CastAs(targSeq.profiles.add("Change Propagator"), ProfileChangePropagator)
        chngProp.name = "Change Propagator2 to 2B"
        chngProp.propagator_name = "Earth Point Mass"

        diffCorr2b: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add("Differential Corrector"), ProfileDifferentialCorrector
        )
        diffCorr2b.name = "target 2B"
        scriptingTool2b: "ScriptingTool" = diffCorr2b.scripting_tool
        scriptingTool2b.enable = True
        deltav12b: "ScriptingSegment" = scriptingTool2b.segment_properties.add("DeltaV1")
        deltav12b.object_name = "Maneuver1"
        deltav12b.attribute = "ImpulsiveMnvr.Spherical.Magnitude"
        deltav12b.unit = "km/sec"
        deltav22b: "ScriptingSegment" = scriptingTool2b.segment_properties.add("DeltaV2")
        deltav22b.object_name = "Maneuver2"
        deltav22b.attribute = "ImpulsiveMnvr.Spherical.Magnitude"
        deltav22b.unit = "km/sec"
        deltaV2b: "ScriptingParameter" = scriptingTool2b.parameters.add("DeltaV")
        deltaV2b.type = ScriptingParameterType.QUANTITY
        deltaV2b.dimension = "Rate"
        deltaV2b.unit = "km/sec"
        deltaV2b.parameter_value = 0
        scriptingTool2b.script_text((("DeltaV1 = DeltaV;" + Environment.NewLine) + "DeltaV2 = DeltaV;"))
        control2b: "DifferentialCorrectorControl" = diffCorr2b.control_parameters.get_control_by_paths(
            "Scripting_Tool", "DeltaV"
        )
        control2b.enable = True
        control2b.perturbation = 0.0001
        control2b.max_step = 0.1
        result2b: "DifferentialCorrectorResult" = diffCorr2b.results.get_result_by_paths("Propagate2", "R_Mag")
        result2b.enable = True
        result2b.desired_value = 15000
        result2b.tolerance = 0.1

        chngProp = clr.CastAs(targSeq.profiles.add("Change Propagator"), ProfileChangePropagator)
        chngProp.name = "Change Propagator1 to full"
        chngProp.propagator_name = "Earth HPOP Default v8-1-1"

        chngProp = clr.CastAs(targSeq.profiles.add("Change Propagator"), ProfileChangePropagator)
        chngProp.name = "Change Propagator2 to full"
        chngProp.propagator_name = "Earth HPOP Default v8-1-1"

        diffCorrff: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add("Differential Corrector"), ProfileDifferentialCorrector
        )
        diffCorrff.name = "target full"
        scriptingToolff: "ScriptingTool" = diffCorrff.scripting_tool
        scriptingToolff.enable = True
        deltav1ff: "ScriptingSegment" = scriptingToolff.segment_properties.add("DeltaV1")
        deltav1ff.object_name = "Maneuver1"
        deltav1ff.attribute = "ImpulsiveMnvr.Spherical.Magnitude"
        deltav1ff.unit = "km/sec"
        deltav2ff: "ScriptingSegment" = scriptingToolff.segment_properties.add("DeltaV2")
        deltav2ff.object_name = "Maneuver2"
        deltav2ff.attribute = "ImpulsiveMnvr.Spherical.Magnitude"
        deltav2ff.unit = "km/sec"
        deltaVff: "ScriptingParameter" = scriptingToolff.parameters.add("DeltaV")
        deltaVff.type = ScriptingParameterType.QUANTITY
        deltaVff.dimension = "Rate"
        deltaVff.unit = "km/sec"
        deltaVff.parameter_value = 0
        deltaVff.inherit_value = True
        scriptingToolff.script_text((("DeltaV1 = DeltaV;" + Environment.NewLine) + "DeltaV2 = DeltaV;"))
        controlff: "DifferentialCorrectorControl" = diffCorrff.control_parameters.get_control_by_paths(
            "Scripting_Tool", "DeltaV"
        )
        controlff.enable = True
        controlff.perturbation = 0.0001
        controlff.max_step = 0.1
        resultff: "DifferentialCorrectorResult" = diffCorrff.results.get_result_by_paths("Propagate2", "R_Mag")
        resultff.enable = True
        resultff.desired_value = 15000
        resultff.tolerance = 0.1
        # endregion

        (ISTKObject(sat)).unload()

    @staticmethod
    def ScriptingToolParametersCheckNameValue(expectedName: str, expectedValue: int, rtti2: "RuntimeTypeInfo"):
        name: "PropertyInfo" = rtti2.properties[0]
        Assert.assertEqual(expectedName, str(name.get_value()))
        value: "PropertyInfo" = rtti2.properties[1]
        rttiValue: typing.Any = value.get_value()
        Assert.assertEqual(expectedValue, int(rttiValue))

    # endregion

    # region BUG86787
    @category("ExcludeOnLinux")
    def test_BUG86787(self):
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "ScriptingToolParamsBUG"),
            Satellite,
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        driver.main_sequence.remove_all()

        initState: "MCSInitialState" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.INITIAL_STATE, "Initial_State", "-"), MCSInitialState
        )
        initState.set_element_type(ElementSetType.KEPLERIAN)
        elems: "ElementKeplerian" = clr.CastAs(initState.element, ElementKeplerian)
        elems.periapsis_altitude_size = 300
        elems.eccentricity = 0.01
        elems.inclination = 28.5
        elems.raan = 0
        elems.arg_of_periapsis = 0
        elems.true_anomaly = 0

        targSeq: "MCSTargetSequence" = None  # I added
        targSeq = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence", "-"), MCSTargetSequence
        )
        targSeq.action = TargetSequenceAction.RUN_ACTIVE_PROFILES
        targSeq.profiles.remove_all()

        man1: "MCSManeuver" = clr.CastAs(targSeq.segments.insert(SegmentType.MANEUVER, "Maneuver1", "-"), MCSManeuver)
        prop1: "MCSPropagate" = clr.CastAs(
            targSeq.segments.insert(SegmentType.PROPAGATE, "Propagate1", "-"), MCSPropagate
        )
        man2: "MCSManeuver" = clr.CastAs(targSeq.segments.insert(SegmentType.MANEUVER, "Maneuver2", "-"), MCSManeuver)
        prop2: "MCSPropagate" = clr.CastAs(
            targSeq.segments.insert(SegmentType.PROPAGATE, "Propagate2", "-"), MCSPropagate
        )

        (IMCSSegment(man1)).results.add("Maneuver/Inertial_DeltaV_Magnitude")

        prop1.stopping_conditions.add("Periapsis")
        prop1.stopping_conditions.remove("Duration")
        prop1.propagator_name = "Earth Point Mass"

        (IMCSSegment(man2)).results.add("Maneuver/Inertial_DeltaV_Magnitude")

        prop2.stopping_conditions.add("Apoapsis")
        prop2.stopping_conditions.remove("Duration")
        (IMCSSegment(prop2)).results.add("Spherical Elems/R_Mag")

        diffCorr2b: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add("Differential Corrector"), ProfileDifferentialCorrector
        )
        diffCorr2b.name = "target 2B"
        scriptingTool2b: "ScriptingTool" = diffCorr2b.scripting_tool
        scriptingTool2b.enable = True
        deltav12b: "ScriptingSegment" = scriptingTool2b.segment_properties.add("DeltaV1")
        deltav12b.object_name = "Maneuver1"
        deltav12b.attribute = "ImpulsiveMnvr.Spherical.Magnitude"
        deltav12b.unit = "km/sec"
        deltav22b: "ScriptingSegment" = scriptingTool2b.segment_properties.add("DeltaV2")
        deltav22b.object_name = "Maneuver2"
        deltav22b.attribute = "ImpulsiveMnvr.Spherical.Magnitude"
        deltav22b.unit = "km/sec"
        deltaV2b: "ScriptingParameter" = scriptingTool2b.parameters.add("DeltaV")
        deltaV2b.type = ScriptingParameterType.QUANTITY
        deltaV2b.dimension = "Rate"
        deltaV2b.unit = "km/sec"
        deltaV2b.parameter_value = 0
        scriptingTool2b.script_text((("DeltaV1 = DeltaV;" + Environment.NewLine) + "DeltaV2 = DeltaV;"))
        control2b: "DifferentialCorrectorControl" = diffCorr2b.control_parameters.get_control_by_paths(
            "Scripting_Tool", "DeltaV"
        )
        control2b.enable = True
        control2b.perturbation = 0.0001
        control2b.max_step = 0.1
        result2b: "DifferentialCorrectorResult" = diffCorr2b.results.get_result_by_paths("Propagate2", "R_Mag")
        result2b.enable = True
        result2b.desired_value = 15000
        result2b.tolerance = 0.1

        diffCorrff: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add("Differential Corrector"), ProfileDifferentialCorrector
        )
        diffCorrff.name = "target full"
        scriptingToolff: "ScriptingTool" = diffCorrff.scripting_tool
        scriptingToolff.enable = True
        deltav1ff: "ScriptingSegment" = scriptingToolff.segment_properties.add("DeltaV1")
        deltav1ff.object_name = "Maneuver1"
        deltav1ff.attribute = "ImpulsiveMnvr.Spherical.Magnitude"
        deltav1ff.unit = "km/sec"
        deltav2ff: "ScriptingSegment" = scriptingToolff.segment_properties.add("DeltaV2")
        deltav2ff.object_name = "Maneuver2"
        deltav2ff.attribute = "ImpulsiveMnvr.Spherical.Magnitude"
        deltav2ff.unit = "km/sec"
        deltaVff: "ScriptingParameter" = scriptingToolff.parameters.add("DeltaV")
        deltaVff.type = ScriptingParameterType.QUANTITY
        deltaVff.dimension = "Rate"
        deltaVff.unit = "km/sec"
        deltaVff.parameter_value = 0
        deltaVff.inherit_value = True
        scriptingToolff.script_text((("DeltaV1 = DeltaV;" + Environment.NewLine) + "DeltaV2 = DeltaV;"))
        controlff: "DifferentialCorrectorControl" = diffCorrff.control_parameters.get_control_by_paths(
            "Scripting_Tool", "DeltaV"
        )
        controlff.enable = True
        controlff.perturbation = 0.0001
        controlff.max_step = 0.1
        resultff: "DifferentialCorrectorResult" = diffCorrff.results.get_result_by_paths("Propagate2", "R_Mag")
        resultff.enable = True
        resultff.desired_value = 15000
        resultff.tolerance = 0.1

        (ISTKObject(sat)).unload()

    # endregion

    # region BUG108892
    def test_BUG108892(self):
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "BUG108892"), Satellite
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        maneuver: "MCSManeuver" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.MANEUVER, "Maneuver1", "-"), MCSManeuver
        )
        maneuver.set_maneuver_type(ManeuverType.FINITE)
        driver.run_mcs()
        # Save the satellite here, and notice the "Begin OverrideTrajectory" section in the file.

        sat.set_propagator_type(PropagatorType.TWO_BODY)
        twoBody: "PropagatorTwoBody" = clr.CastAs(sat.propagator, PropagatorTwoBody)
        twoBody.propagate()
        # Save the satellite here, and notice that the "Begin OverrideTrajectory" section is NOT in the file.

        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "BUG108892")

    # endregion

    # region BUG121530
    def test_ZZZ_BUG121530(self):
        TestBase.Application.close_scenario()
        TestBase.Application.load_scenario(TestBase.GetScenarioFile("BUG121530", "debug_stk_euler_angles_template.sc"))

        depl_sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children["deployed_template"], Satellite
        )
        deuler0: typing.Any = 10
        deuler1: typing.Any = 20
        deuler2: typing.Any = 30
        driver: "MCSDriver" = clr.CastAs(depl_sat.propagator, MCSDriver)
        maneuver: "MCSManeuver" = clr.CastAs(driver.main_sequence["Maneuver"], MCSManeuver)
        impulse: "ManeuverImpulsive" = ManeuverImpulsive(maneuver.maneuver)
        att: "AttitudeControlImpulsiveAttitude" = AttitudeControlImpulsiveAttitude(impulse.attitude_control)
        att.orientation.assign_euler_angles(EulerOrientationSequenceType.SEQUENCE_312, deuler0, deuler1, deuler2)
        a: typing.Any = None
        b: typing.Any = None
        c: typing.Any = None

        arEulerAngles = att.orientation.query_euler_angles_array(EulerOrientationSequenceType.SEQUENCE_312)
        a = arEulerAngles[0]
        b = arEulerAngles[1]
        c = arEulerAngles[2]
        Assert.assertEqual(10.0, Math.Round(float(a), 4))
        Assert.assertEqual(20.0, Math.Round(float(b), 4))
        Assert.assertEqual(30.0, Math.Round(float(c), 4))

        ref_sat: "Satellite" = clr.CastAs(TestBase.Application.current_scenario.children["ref_template"], Satellite)
        euler0: typing.Any = -90
        euler1: typing.Any = 0
        euler2: typing.Any = 120
        driver2: "MCSDriver" = clr.CastAs(ref_sat.propagator, MCSDriver)
        settle: "MCSManeuver" = clr.CastAs(driver2.main_sequence["Settle"], MCSManeuver)
        impulse2: "ManeuverImpulsive" = ManeuverImpulsive(maneuver.maneuver)
        att2: "AttitudeControlImpulsiveAttitude" = AttitudeControlImpulsiveAttitude(impulse2.attitude_control)
        att2.orientation.assign_euler_angles(EulerOrientationSequenceType.SEQUENCE_312, euler0, euler1, euler2)
        arEulerAngles = att.orientation.query_euler_angles_array(EulerOrientationSequenceType.SEQUENCE_312)
        a = arEulerAngles[0]
        b = arEulerAngles[1]
        c = arEulerAngles[2]
        Assert.assertEqual(-90.0, Math.Round(float(a), 4))
        Assert.assertEqual(0.0, Math.Round(float(b), 4))
        Assert.assertEqual(120.0, Math.Round(float(c), 4))

    # endregion

    # region CalculationGraphs

    def test_CalculationGraphs(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Calculation Graphs START")
        sat: "Satellite" = Satellite(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "CalculationGraphs")
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = MCSDriver(sat.propagator)

        graphs: "CalculationGraphCollection" = driver.calculation_graphs
        graphs.add("Classical Orbit Elements")
        graphs.add("Inertial Position Velocity")
        Assert.assertTrue((graphs.count == 2))
        graphs.remove("Classical Orbit Elements")
        Assert.assertTrue((graphs.count == 1))
        with pytest.raises(Exception):
            badindex: str = graphs[1]
        with pytest.raises(Exception):
            graphs.remove("Invalid")
        graphs.remove_all()
        Assert.assertTrue((graphs.count == 0))
        with pytest.raises(Exception):
            graphs.add("Invalid")
        graphs.add("Classical Orbit Elements")
        graphs.add("Inertial Position Velocity")
        interesting: str = graphs[0]
        graphs.remove(interesting)
        graphs.add("Classical Orbit Elements")
        graphs.add("Classical Orbit Elements")  # add dup

        # make a copy of the graphs to avoid modifying while iterating
        graphsToRemove = []
        graph: str
        for graph in graphs:
            graphsToRemove.append(graph)
        graph: str
        for graph in graphsToRemove:
            graphs.remove(graph)

        Assert.assertTrue((graphs.count == 0))
        (ISTKObject(sat)).unload()

    # endregion

    # region FlightDynamicsRecordCreator
    def test_FlightDynamicsRecordCreator(self):
        # Create a new propagator to be used by the FDR
        gatorComps: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)
        propComps: "ComponentInfoCollection" = gatorComps.get_folder("Propagators")
        propEarthJ2: "IComponentInfo" = propComps["Earth J2"]
        propEarthJ2Clone: "IComponentInfo" = clr.CastAs(
            (clr.CastAs(propEarthJ2, ICloneable)).clone_object(), IComponentInfo
        )
        propEarthJ2Clone.name = "Test Earth J2"
        Assert.assertEqual("Test Earth J2", propEarthJ2Clone.name)

        # Create an Astrogator satelllite using the new propagator
        sat: "Satellite" = Satellite(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "FlightDynamicsRecordCreator")
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = MCSDriver(sat.propagator)
        propSeg: "MCSPropagate" = clr.CastAs(driver.main_sequence["Propagate"], MCSPropagate)
        propSeg.propagator_name = "Test Earth J2"

        # Configure and Export the new FDR
        FlightDynamicsRecordCreator: "FlightDynamicsRecordCreator" = driver.flight_dynamics_record_creator
        FlightDynamicsRecordCreator.desired_epoch_type = FlightDynamicsRecordEpochType.FIRST_POINT

        with pytest.raises(Exception, match=RegexSubstringMatch("Select a segment.")):
            prev1: typing.Any = FlightDynamicsRecordCreator.preview

        Assert.assertEqual("-Not Set-", FlightDynamicsRecordCreator.segment_name)
        FlightDynamicsRecordCreator.segment_name = "Propagate"
        Assert.assertEqual("Propagate", FlightDynamicsRecordCreator.segment_name)
        with pytest.raises(Exception, match=RegexSubstringMatch("Invalid object specified")):
            FlightDynamicsRecordCreator.segment_name = "Bogus"
        with pytest.raises(
            Exception, match=RegexSubstringMatch("Cannot obtain state from segment. Segment has not been run.")
        ):
            prev1: typing.Any = FlightDynamicsRecordCreator.preview

        FlightDynamicsRecordCreator.desired_epoch_type = FlightDynamicsRecordEpochType.FIRST_POINT
        Assert.assertEqual(FlightDynamicsRecordEpochType.FIRST_POINT, FlightDynamicsRecordCreator.desired_epoch_type)
        with pytest.raises(Exception, match=RegexSubstringMatch("Epoch can only be set for closest point")):
            FlightDynamicsRecordCreator.epoch = "2 Jul 1999 00:00:00.000"
        with pytest.raises(Exception, match=RegexSubstringMatch("Cannot obtain state from segment")):
            prev2: typing.Any = FlightDynamicsRecordCreator.preview

        FlightDynamicsRecordCreator.desired_epoch_type = FlightDynamicsRecordEpochType.LAST_POINT
        Assert.assertEqual(FlightDynamicsRecordEpochType.LAST_POINT, FlightDynamicsRecordCreator.desired_epoch_type)
        with pytest.raises(Exception, match=RegexSubstringMatch("Epoch can only be set for closest point")):
            FlightDynamicsRecordCreator.epoch = "2 Jul 1999 00:00:00.000"
        with pytest.raises(Exception, match=RegexSubstringMatch("Cannot obtain state from segment")):
            prev2: typing.Any = FlightDynamicsRecordCreator.preview

        FlightDynamicsRecordCreator.desired_epoch_type = FlightDynamicsRecordEpochType.CLOSEST_POINT
        Assert.assertEqual(FlightDynamicsRecordEpochType.CLOSEST_POINT, FlightDynamicsRecordCreator.desired_epoch_type)
        with pytest.raises(Exception, match=RegexSubstringMatch("Error obtaining ephemeris.")):
            prev2: typing.Any = FlightDynamicsRecordCreator.preview

        FlightDynamicsRecordCreator.epoch = "2 Jul 1999 00:00:00.000"
        Assert.assertEqual("2 Jul 1999 00:00:00.000", FlightDynamicsRecordCreator.epoch)
        with pytest.raises(Exception, match=RegexSubstringMatch("Invalid value")):
            FlightDynamicsRecordCreator.epoch = "1 Jul 1999 Bogus"

        with pytest.raises(Exception, match=RegexSubstringMatch("Error obtaining ephemeris.")):
            FlightDynamicsRecordCreator.export()

        driver.run_mcs()

        Assert.assertTrue(FlightDynamicsRecordCreator.use_default_record_name)
        Assert.assertEqual(String.Empty, FlightDynamicsRecordCreator.record_name)
        FlightDynamicsRecordCreator.use_default_record_name = False
        Assert.assertFalse(FlightDynamicsRecordCreator.use_default_record_name)
        FlightDynamicsRecordCreator.record_name = "My Dynamics Record"
        Assert.assertEqual("My Dynamics Record", FlightDynamicsRecordCreator.record_name)
        FlightDynamicsRecordCreator.record_notes = "Test Record Notes"
        Assert.assertEqual("Test Record Notes", FlightDynamicsRecordCreator.record_notes)

        # Preview with epoch after the end time of the segment
        FlightDynamicsRecordCreator.epoch = "2 Jul 1999 00:00:00.000"
        preview: "FlightDynamicsRecordPreview" = FlightDynamicsRecordCreator.preview
        Assert.assertEqual("Epoch: 1 Jul 1999 12:00:00.000", preview.epoch_label)

        # Preview with epoch before the start time of the segment
        FlightDynamicsRecordCreator.reset()
        Assert.assertEqual("-Not Set-", FlightDynamicsRecordCreator.segment_name)
        FlightDynamicsRecordCreator.epoch = "30 Jun 1999 00:00:00.000"
        preview = FlightDynamicsRecordCreator.preview
        Assert.assertEqual("Epoch: 1 Jul 1999 00:00:00.000", preview.epoch_label)

        # Preview from the start time of the segment
        FlightDynamicsRecordCreator.segment_name = "Propagate"
        FlightDynamicsRecordCreator.epoch = "1 Jul 1999 00:00:00.000"
        Assert.assertEqual("1 Jul 1999 00:00:00.000", FlightDynamicsRecordCreator.epoch)
        preview = FlightDynamicsRecordCreator.preview

        Assert.assertTrue(("Epoch:" in preview.epoch_label))
        Assert.assertTrue(("Coordinate System: Earth Inertial" in preview.preview_result_label))
        Assert.assertEqual("6878.137000", preview.rx_label)
        Assert.assertEqual("0.000000", preview.ry_label)
        Assert.assertEqual("0.000000", preview.rz_label)
        Assert.assertEqual("0.000000", preview.vx_label)
        Assert.assertEqual("6.690090", preview.vy_label)
        Assert.assertEqual("3.632423", preview.vz_label)

        FlightDynamicsRecordCreator.export()

        # Update the MCS to not use the new propagator (but don't RunMCS)
        propSeg.propagator_name = "Earth J2"

        # Delete the new propagator (so it can be recreated later).
        propComps.remove("Test Earth J2")

        # Test importing the FDR into the Initial State Segment
        initState: "MCSInitialState" = MCSInitialState(driver.main_sequence.get_item_by_name("Initial State"))
        Assert.assertEqual("", initState.flight_dynamics_record_name)
        Assert.assertEqual("No Flight Dynamics Record selected", initState.propagator_name)
        initState.unlock_initial_state_segment()

        # TODO - As a part of GATOR-3530, this connect command should be replaced with the OM commands created to import FDRs into the Intial State
        TestBase.Application.execute_command(
            'InitialState */Satellite/FlightDynamicsRecordCreator Import Flight_Dynamics_Record "My Dynamics Record"'
        )

        Assert.assertEqual("My_Dynamics_Record", initState.flight_dynamics_record_name)
        Assert.assertEqual("Test_Earth_J2", initState.propagator_name)
        initState.unlock_initial_state_segment()

        self.Test_FDRCreator_Component()

        (ISTKObject(sat)).unload()

    def Test_FDRCreator_Component(self):
        gatorComps: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)
        FDRComps: "ComponentInfoCollection" = gatorComps.get_folder("Flight Dynamics Records")
        Assert.assertEqual(2, FDRComps.count)

        # Default FDR - read only, cannot clone
        compInfoFDRC: "IComponentInfo" = FDRComps.get_item_by_name("Flight Dynamics Record")
        STKUtilHelper.TestComponent(compInfoFDRC, True)  # read-only
        clonable: "ICloneable" = clr.CastAs(compInfoFDRC, ICloneable)
        # PLAT-40755 TryCatchAssertBlock.ExpectedException("invalid", delegate () { object objClone = clonable.CloneObject(); });    // cannot Clone, or Export

        # Exported FDR
        compInfoFDRC = FDRComps.get_item_by_name("My Dynamics Record")
        # STKUtilHelper.TestComponent(compInfoFDRC, false);

        # FlightDynamicsRecord
        fdr: "FlightDynamicsRecord" = clr.CastAs(compInfoFDRC, FlightDynamicsRecord)
        Assert.assertIsNotNone(fdr)
        Assert.assertEqual("Test_Earth_J2", fdr.propagator_name)
        Assert.assertEqual("Test Record Notes", fdr.notes)
        fdr.notes = "These are my notes!"
        Assert.assertEqual("These are my notes!", fdr.notes)
        Assert.assertTrue(("Record created on:" in fdr.record_time_stamp))

        self.Test_IAgVAStateConfigCollection(fdr.state_configuration_properties)

        compInfoPropagator: "IComponentInfo" = fdr.propagator
        Assert.assertEqual("Test Earth J2", compInfoPropagator.name)

        propagators: "ComponentInfoCollection" = (
            (Scenario(TestBase.Application.current_scenario))
            .component_directory.get_components(Component.ASTROGATOR)
            .get_folder("Propagators")
        )

        with pytest.raises(Exception, match=RegexSubstringMatch("One or more arguments are invalid.")):
            propTestEarthJ2X: "IComponentInfo" = propagators["Test Earth J2"]

        fdr.export_propulsion_to_browser()
        propTestEarthJ2: "IComponentInfo" = propagators["Test Earth J2"]
        Assert.assertIsNotNone(propTestEarthJ2)
        Assert.assertEqual("Test Earth J2", propTestEarthJ2.name)

        # IComponentInfo
        Assert.assertFalse(compInfoFDRC.is_read_only())
        Assert.assertTrue(("Test Earth J2" in compInfoFDRC.description))
        compInfoFDRC.user_comment = "My new user comment!"
        Assert.assertEqual("My new user comment!", compInfoFDRC.user_comment)
        compInfoFDRC.name = "My Dynamics Record XYZ"
        Assert.assertEqual("My Dynamics Record XYZ", compInfoFDRC.name)

        myClone: "IComponentInfo" = clr.CastAs((clr.CastAs(compInfoFDRC, ICloneable)).clone_object(), IComponentInfo)
        Assert.assertEqual("My Dynamics Record XYZ1", myClone.name)

        # Export
        compInfoFDRC.export()

        # ExportWithFilenamePath
        exportDir: str = Path.Combine(TestBase.ScenarioDirectory, r"ExportDir")
        if Directory.Exists(exportDir):
            Directory.Delete(exportDir, True)

        Directory.CreateDirectory(exportDir)
        compCloneName: str = compInfoFDRC.name
        filename: str = Path.Combine(exportDir, (compCloneName + r".exported"))
        compInfoFDRC.export_with_filename_path(filename)
        FDRComps.load_component(filename)
        FDRComps.remove(compCloneName)
        if Directory.Exists(exportDir):
            Directory.Delete(exportDir, True)

    def Test_IAgVAStateConfigCollection(self, scc: "StateConfigurationCollection"):
        counter: int = 0
        scX: "StateConfiguration"
        for scX in scc:
            counter += 1

        Assert.assertEqual(scc.count, counter)

        sc: "StateConfiguration" = scc[0]
        Assert.assertEqual("Epoch", sc.name)
        Assert.assertEqual("1 Jul 1999 00:00:00.000", sc.value)
        Assert.assertEqual("The epoch input for the requested state", sc.description)

        sc = scc["CentralBody"]
        Assert.assertEqual("CentralBody", sc.name)
        Assert.assertEqual("Earth", sc.value)
        Assert.assertEqual("A string representing the spacecraft central body", sc.description)

        sc = scc[3]
        Assert.assertEqual("PositionX", sc.name)
        Assert.assertEqual(6878.137, sc.value)
        Assert.assertEqual("X Position of the state in CoordinateSystem", sc.description)

        sc = scc["VelocityY"]
        Assert.assertEqual("VelocityY", sc.name)
        Assert.assertAlmostEqual(6.69009, float(sc.value), delta=1e-05)
        Assert.assertEqual("Y Velocity of the state in CoordinateSystem", sc.description)

        sc = scc.get_item_by_index(8)
        Assert.assertEqual("VelocityZ", sc.name)
        Assert.assertAlmostEqual(3.63242, float(sc.value), delta=1e-05)
        Assert.assertEqual("Z Velocity of the state in CoordinateSystem", sc.description)

        sc = scc.get_item_by_name("CdNominal")
        Assert.assertEqual("CdNominal", sc.name)
        Assert.assertEqual(2.2, sc.value)
        Assert.assertEqual("The nominal coefficient of drag of the spacecraft", sc.description)

        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            bogus: "StateConfiguration" = scc[counter]
        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            bogus: "StateConfiguration" = scc["Bogus"]
        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            bogus: "StateConfiguration" = scc.get_item_by_index(counter)
        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            bogus: "StateConfiguration" = scc.get_item_by_name("Bogus")

    # endregion

    # region DPExecElements

    def test_DPExecElements(self):
        satellite: "Satellite" = Satellite(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "TestSat")
        )
        satellite.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = MCSDriver(satellite.propagator)

        driver.main_sequence.insert(SegmentType.MANEUVER, "Man1", "-")
        driver.main_sequence.insert(SegmentType.PROPAGATE, "Prop2", "-")
        driver.main_sequence.insert(SegmentType.MANEUVER, "Man2", "-")
        driver.main_sequence.insert(SegmentType.PROPAGATE, "Prop3", "-")

        driver.run_mcs()

        timevar: "DataProviderTimeVarying" = (
            ISTKObject(satellite)
        ).data_providers.get_data_provider_time_varying_from_path("Astrogator Targeter Data")
        Assert.assertIsNotNone(timevar)  # Verify 58379

        interval: "DataProviderInterval" = (ISTKObject(satellite)).data_providers.get_data_provider_interval_from_path(
            "Maneuver Summary"
        )
        elements = ["Maneuver Number", "Start Time"]

        result: "DataProviderResult" = interval.execute_elements(
            (Scenario(TestBase.Application.current_scenario)).start_time,
            (Scenario(TestBase.Application.current_scenario)).stop_time,
            elements,
        )

        dataSetcount1: int = result.intervals[0].data_sets.count
        Assert.assertEqual(2, dataSetcount1)

        interval2: "DataProviderInterval" = (ISTKObject(satellite)).data_providers.get_data_provider_interval_from_path(
            "Astrogator MCS Ephemeris Segments"
        )
        elements2 = ["Segment Name", "Segment Type", "Start Time"]

        result2: "DataProviderResult" = interval2.execute_elements(
            (Scenario(TestBase.Application.current_scenario)).start_time,
            (Scenario(TestBase.Application.current_scenario)).stop_time,
            elements2,
        )

        dataSetcount2: int = result2.intervals[0].data_sets.count
        Assert.assertEqual(3, dataSetcount2)

        interval3: "DataProviderInterval" = (ISTKObject(satellite)).data_providers.get_data_provider_interval_from_path(
            "Astrogator MCS Ephemeris Segments"
        )

        elements3 = []

        result3: "DataProviderResult" = interval3.execute_elements(
            (Scenario(TestBase.Application.current_scenario)).start_time,
            (Scenario(TestBase.Application.current_scenario)).stop_time,
            elements3,
        )

        dataSetcount3: int = result3.intervals[0].data_sets.count
        Assert.assertEqual(6, dataSetcount3)

        interval4: "DataProviderInterval" = (ISTKObject(satellite)).data_providers.get_data_provider_interval_from_path(
            "Astrogator MCS Ephemeris Segments"
        )
        elements4 = ["Bogus"]
        with pytest.raises(Exception):
            result4: "DataProviderResult" = interval4.execute_elements(
                (Scenario(TestBase.Application.current_scenario)).start_time,
                (Scenario(TestBase.Application.current_scenario)).stop_time,
                elements4,
            )

        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "TestSat")

    # endregion

    # region CompBrowsCutCopyPaste
    @category("NUNITTestFails")
    def test_CompBrowsCutCopyPaste(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - Calculation Graphs START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "CompBrowsCutCopyPaste"),
            Satellite,
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        prop1: "MCSPropagate" = clr.CastAs(driver.main_sequence["Propagate"], MCSPropagate)

        NULL_EXCEPTION_MESSAGE: str = "Invalid object instance"

        # AsTriggerCondition cond1;
        prop2: "MCSPropagate" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.PROPAGATE, "Propagate", "-"), MCSPropagate
        )

        # StoppingConditionCollection test

        apoElem: "StoppingConditionElement" = prop1.stopping_conditions.add("Apoapsis")
        apo: "StoppingCondition" = clr.CastAs(apoElem.properties, StoppingCondition)
        apo.central_body_name = "Moon"

        with pytest.raises(Exception, match=RegexSubstringMatch("Index Out of Range")):
            prop1.stopping_conditions.get_item_by_index(prop1.stopping_conditions.count)
        with pytest.raises(Exception, match=RegexSubstringMatch("Item specified by IndexOrName could not be found")):
            prop1.stopping_conditions.get_item_by_name("bogus")

        conditionA: "StoppingConditionElement" = prop1.stopping_conditions.get_item_by_index(0)
        conditionB: "StoppingConditionElement" = prop1.stopping_conditions.get_item_by_name("Apoapsis")
        Assert.assertIsNotNone(conditionA)
        Assert.assertIsNotNone(conditionB)

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            prop2.stopping_conditions.paste()

        apoElem2: "StoppingConditionElement" = prop2.stopping_conditions.insert_copy(apoElem)
        apo2: "StoppingCondition" = clr.CastAs(apoElem2.properties, StoppingCondition)
        Assert.assertEqual(2, prop2.stopping_conditions.count)
        Assert.assertEqual(apo.central_body_name, apo2.central_body_name)
        apoElem2 = prop2.stopping_conditions.insert_copy(apoElem)
        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            apoElem2 = prop2.stopping_conditions.insert_copy(None)

        prop1.stopping_conditions.cut(1)
        prop2.stopping_conditions.paste()
        Assert.assertEqual(1, prop1.stopping_conditions.count)
        Assert.assertEqual(4, prop2.stopping_conditions.count)

        prop2.stopping_conditions.cut("Apoapsis")
        prop1.stopping_conditions.paste()
        Assert.assertEqual(2, prop1.stopping_conditions.count)
        Assert.assertEqual(3, prop2.stopping_conditions.count)

        with pytest.raises(Exception, match=RegexSubstringMatch("Index out of bounds")):
            prop1.stopping_conditions.cut(4)
        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            prop2.stopping_conditions.cut("bogus")

        # ConstraintCollection test

        apoElem: "StoppingConditionElement" = prop1.stopping_conditions["Apoapsis"]
        apo: "StoppingCondition" = clr.CastAs(apoElem.properties, StoppingCondition)

        cond1: "AsTriggerCondition" = apo.constraints.add("UserDefined")
        cond1.calculation_object_name = "Cartesian Elems/X"
        Assert.assertEqual(1, apo.constraints.count)

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            apo.constraints.paste()

        # test copy within stopping condition
        cond2: "AsTriggerCondition" = apo.constraints.insert_copy(cond1)
        Assert.assertEqual(2, apo.constraints.count)
        Assert.assertEqual("X", apo.constraints[1].calculation_object.name)

        # test copy to another stopping condition
        apoElem2a: "StoppingConditionElement" = prop2.stopping_conditions["Apoapsis1"]
        comp: "IStoppingConditionComponent" = apoElem2a.properties
        apo2: "StoppingCondition" = clr.CastAs(comp, StoppingCondition)
        condAnotherStopCond: "AsTriggerCondition" = apo2.constraints.insert_copy(cond1)
        Assert.assertEqual(1, apo2.constraints.count)
        Assert.assertEqual("X", apo2.constraints[0].calculation_object_name)

        apo.constraints.cut(1)
        apo2.constraints.paste()
        Assert.assertEqual(1, apo.constraints.count)
        Assert.assertEqual(2, apo2.constraints.count)

        apo2.constraints.cut("UserDefined1")
        apo.constraints.paste()
        Assert.assertEqual(2, apo.constraints.count)
        Assert.assertEqual(1, apo2.constraints.count)

        with pytest.raises(Exception, match=RegexSubstringMatch("out of range")):
            apo.constraints.cut(4)
        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            apo2.constraints.cut("bogus")

        # ProfileCollection test

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence", "-"), MCSTargetSequence
        )
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles["Differential_Corrector"], ProfileDifferentialCorrector
        )
        (diffCorr).mode = ProfileMode.NOT_ACTIVE

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            targSeq.profiles.paste(0, ProfileInsertDirection.AFTER)
        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            targSeq.profiles.cut("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of range")):
            targSeq.profiles.cut(3)

        targSeq.profiles.cut("Differential Corrector")
        Assert.assertEqual(0, targSeq.profiles.count)
        with pytest.raises(Exception, match=RegexSubstringMatch("Could not find")):
            targSeq.profiles.paste("Differential Corrector", ProfileInsertDirection.BEFORE)
        with pytest.raises(Exception, match=RegexSubstringMatch("out of range")):
            targSeq.profiles.paste(5, ProfileInsertDirection.BEFORE)

        targSeq.profiles.add("Scripting Tool")
        targSeq.profiles.paste(0, ProfileInsertDirection.AFTER)
        Assert.assertEqual(2, targSeq.profiles.count)
        Assert.assertEqual("Differential Corrector", targSeq.profiles[1].name)
        targSeq.profiles.paste(1, ProfileInsertDirection.AFTER)
        targSeq.profiles.paste(2, ProfileInsertDirection.AFTER)
        Assert.assertEqual(4, targSeq.profiles.count)
        targSeq.profiles.remove_all()

        with pytest.raises(Exception, match=RegexSubstringMatch("Index Out of Range")):
            targSeq.profiles.get_item_by_index(targSeq.profiles.count)
        with pytest.raises(Exception, match=RegexSubstringMatch("Item specified by IndexOrName could not be found")):
            targSeq.profiles.get_item_by_name("bogus")

        targSeq.profiles.add("Scripting Tool")
        profile: "IProfile" = targSeq.profiles.get_item_by_index(0)
        profileA: "IProfile" = targSeq.profiles.get_item_by_name("Scripting Tool")
        Assert.assertIsNotNone(profile)
        Assert.assertIsNotNone(profileA)
        Assert.assertEqual(
            profile.name, profileA.name, "GetItemByName and GetItemByIndex should return the same IProfile"
        )
        targSeq.profiles.remove("Scripting Tool")

        targSeq.profiles.add("Differential Corrector")
        targSeq.profiles.add("Scripting Tool")
        targSeq.profiles.cut(0)

        targSeq.profiles.paste("Scripting Tool", ProfileInsertDirection.AFTER)
        Assert.assertEqual("Differential Corrector", targSeq.profiles[1].name)
        targSeq.profiles.remove(1)

        targSeq.profiles.paste("Scripting Tool", ProfileInsertDirection.BEFORE)
        Assert.assertEqual("Differential Corrector", targSeq.profiles[0].name)
        targSeq.profiles.remove(0)

        targSeq.profiles.paste(0, ProfileInsertDirection.AFTER)
        Assert.assertEqual("Differential Corrector", targSeq.profiles[1].name)
        targSeq.profiles.remove(1)

        targSeq.profiles.paste(0, ProfileInsertDirection.BEFORE)
        Assert.assertEqual("Differential Corrector", targSeq.profiles[0].name)
        targSeq.profiles.remove(0)

        targSeq.profiles.remove("Scripting Tool")

        # Add2 before 0th guy
        dc: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE),
            ProfileDifferentialCorrector,
        )
        Assert.assertEqual(1, targSeq.profiles.count)
        targSeq.profiles.remove_all()

        # Add2 after 0th guy
        dc2: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.AFTER),
            ProfileDifferentialCorrector,
        )
        Assert.assertEqual(1, targSeq.profiles.count)

        # Add2 before 1st guy, should be new first profile
        dc3: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE),
            ProfileDifferentialCorrector,
        )
        dc3.name = "NewFirstProfile"
        Assert.assertEqual("NewFirstProfile", targSeq.profiles[0].name)

        # Add2 after 1st guy, should be second profile
        dc4: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.AFTER),
            ProfileDifferentialCorrector,
        )
        dc4.name = "NewSecondProfile"
        Assert.assertEqual("NewSecondProfile", targSeq.profiles[1].name)

        # Add2 after second guy, should be third profile
        dc5: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 1, ProfileInsertDirection.AFTER),
            ProfileDifferentialCorrector,
        )
        dc5.name = "NewThirdProfile"
        Assert.assertEqual("NewThirdProfile", targSeq.profiles[2].name)
        Assert.assertEqual(4, targSeq.profiles.count)

        # what happens if I Add2 after a nonexistent index
        with pytest.raises(Exception, match=RegexSubstringMatch("out of range")):
            dc6: "IProfile" = targSeq.profiles.add2("Differential Corrector", 5, ProfileInsertDirection.AFTER)

        # what happens if I Add2 after the last index?
        dc7: "IProfile" = targSeq.profiles.add2("Differential Corrector", 3, ProfileInsertDirection.AFTER)
        dc7.name = "LastProfile"
        Assert.assertEqual("LastProfile", targSeq.profiles[4].name)
        Assert.assertEqual(5, targSeq.profiles.count)

        # Add2 before last index?
        dc8: "IProfile" = targSeq.profiles.add2("Differential Corrector", 4, ProfileInsertDirection.BEFORE)
        dc8.name = "SecondToLastProfile"
        Assert.assertEqual("SecondToLastProfile", targSeq.profiles[4].name)
        Assert.assertEqual(6, targSeq.profiles.count)

        targSeq.profiles.remove_all()
        targSeq.profiles.add("Scripting Tool")
        targSeq.profiles.add("Differential Corrector")
        profile0: "IProfile" = targSeq.profiles["Scripting Tool"]
        profile1: "IProfile" = targSeq.profiles["Differential Corrector"]

        targSeq.profiles.insert_copy(profile0, 0, ProfileInsertDirection.BEFORE)
        Assert.assertEqual(3, targSeq.profiles.count)
        Assert.assertEqual(targSeq.profiles[0].name, "Scripting Tool1")

        targSeq.profiles.insert_copy(profile0, 0, ProfileInsertDirection.AFTER)
        Assert.assertEqual(4, targSeq.profiles.count)
        Assert.assertEqual(targSeq.profiles[1].name, "Scripting Tool2")

        targSeq.profiles.insert_copy(profile1, 3, ProfileInsertDirection.BEFORE)
        Assert.assertEqual(5, targSeq.profiles.count)
        Assert.assertEqual(targSeq.profiles[3].name, "Differential Corrector1")

        targSeq.profiles.insert_copy(profile1, 3, ProfileInsertDirection.AFTER)
        Assert.assertEqual(6, targSeq.profiles.count)
        Assert.assertEqual(targSeq.profiles[4].name, "Differential Corrector2")

        targSeq.profiles.insert_copy(profile0, 6, ProfileInsertDirection.AFTER)
        Assert.assertEqual(7, targSeq.profiles.count)
        Assert.assertEqual(targSeq.profiles[6].name, "Scripting Tool3")

        with pytest.raises(Exception, match=RegexSubstringMatch("Could not find")):
            targSeq.profiles.insert_copy(profile0, "bogus", ProfileInsertDirection.AFTER)
        with pytest.raises(Exception, match=RegexSubstringMatch("out of range")):
            targSeq.profiles.insert_copy(profile0, 8, ProfileInsertDirection.AFTER)

        # ThrusterSetCollection test

        astComps: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)
        thrusterSets: "ComponentInfoCollection" = astComps.get_folder("Thruster Sets")
        newThrusterSet: "ThrusterSet" = clr.CastAs(
            (ICloneable(thrusterSets["Thruster Set"])).clone_object(), ThrusterSet
        )
        thrusterSetColl: "ThrusterSetCollection" = newThrusterSet.thrusters
        thrusterSetColl.remove_all()

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            thrusterSetColl.paste()

        thrusterSetColl.add("Thruster1")
        thrusterSetColl.add("Thruster2")
        thrusterSetColl.add("Thruster3")

        x: "Thruster" = thrusterSetColl["Thruster1"]
        y: "Thruster" = thrusterSetColl.get_item_by_index(0)
        z: "Thruster" = thrusterSetColl.get_item_by_name("Thruster1")
        Assert.assertEqual(x.name, y.name)
        Assert.assertEqual(x.name, z.name)

        thrusterSetColl.cut("Thruster2")
        Assert.assertEqual(2, thrusterSetColl.count)
        thrusterSetColl.cut(0)
        Assert.assertEqual(1, thrusterSetColl.count)

        # and now, try to remove guys that aren't there

        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            thrusterSetColl.cut("NonExistent Thruster")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of range")):
            thrusterSetColl.cut(1)

        newThruster: "Thruster" = thrusterSetColl.paste()
        Assert.assertEqual(2, thrusterSetColl.count)
        Assert.assertEqual("Thruster1", newThruster.name)

        newThruster.thruster_efficiency = 0.5
        anotherNewThruster: "Thruster" = thrusterSetColl.insert_copy(newThruster)
        Assert.assertEqual(3, thrusterSetColl.count)
        Assert.assertEqual(0.5, anotherNewThruster.thruster_efficiency)

        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            thrusterSetColl.insert_copy(None)

        # PropagatorFunctionCollection test

        astComps: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)
        propagators: "ComponentInfoCollection" = astComps.get_folder("Propagators")
        newPropagator: "NumericalPropagatorWrapper" = clr.CastAs(
            (ICloneable(propagators["Earth J2"])).clone_object(), NumericalPropagatorWrapper
        )

        propFuncColl: "PropagatorFunctionCollection" = newPropagator.propagator_functions

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            propFuncColl.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("while removing an item")):
            propFuncColl.cut("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of bounds")):
            propFuncColl.cut(3)

        ci0: "IComponentInfo" = propFuncColl["WGS84"]
        ci1: "IComponentInfo" = propFuncColl.get_item_by_index(0)
        ci2: "IComponentInfo" = propFuncColl.get_item_by_name("WGS84")
        Assert.assertEqual(ci0.name, ci1.name)
        Assert.assertEqual(ci0.name, ci2.name)

        gravField: "GravityFieldFunction" = clr.CastAs(propFuncColl["WGS84"], GravityFieldFunction)
        gravField.degree = 16
        gravField.order = 16
        propFuncColl.cut("WGS84")
        sameGravField: "GravityFieldFunction" = clr.CastAs(propFuncColl.paste(), GravityFieldFunction)
        Assert.assertEqual(16, sameGravField.degree)
        Assert.assertEqual(1, propFuncColl.count)

        with pytest.raises(Exception, match=RegexSubstringMatch("while removing an item")):
            propFuncColl.cut("NonExistent Prop Func")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of bounds")):
            propFuncColl.cut(99)

        anotherNewPropagator: "NumericalPropagatorWrapper" = clr.CastAs(
            (ICloneable(propagators["Earth J2"])).clone_object(), NumericalPropagatorWrapper
        )
        propFuncColl2: "PropagatorFunctionCollection" = anotherNewPropagator.propagator_functions
        with pytest.raises(Exception, match=RegexSubstringMatch("Element already in List")):
            propFuncColl2.paste()
        propFuncColl2.remove(0)
        Assert.assertEqual(0, propFuncColl2.count)

        with pytest.raises(Exception, match=RegexSubstringMatch("Element already in List")):
            propFuncColl.paste()

        anotherFunc: "GravityFieldFunction" = clr.CastAs(propFuncColl2.paste(), GravityFieldFunction)
        Assert.assertEqual(16, anotherFunc.degree)
        Assert.assertEqual(1, propFuncColl2.count)
        propFuncColl2.remove_all()

        lastFunc: "GravityFieldFunction" = clr.CastAs(
            propFuncColl2.insert_copy(IComponentInfo(anotherFunc)), GravityFieldFunction
        )
        Assert.assertEqual(16, lastFunc.degree)

        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            propFuncColl2.insert_copy(None)

        # CalculationObjectCollection test

        initState: "IMCSSegment" = driver.main_sequence["Initial State"]
        calcObjColl: "CalculationObjectCollection" = initState.results

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            calcObjColl.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("while removing an item")):
            calcObjColl.cut("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of bounds")):
            calcObjColl.cut(3)

        alt: "StateCalcGeodeticElem" = clr.CastAs(calcObjColl.add("Geodetic/Altitude"), StateCalcGeodeticElem)
        alt.central_body_name = "Mars"
        calcObjColl.cut("Altitude")
        pasted: "StateCalcGeodeticElem" = clr.CastAs(calcObjColl.paste(), StateCalcGeodeticElem)
        Assert.assertEqual("Mars", pasted.central_body_name)

        calcObjColl.cut(0)
        pasted2: "StateCalcGeodeticElem" = clr.CastAs(calcObjColl.paste(), StateCalcGeodeticElem)
        Assert.assertEqual("Mars", pasted2.central_body_name)

        prop: "IMCSSegment" = driver.main_sequence["Propagate"]
        pasted = clr.CastAs(prop.results.paste(), StateCalcGeodeticElem)
        Assert.assertEqual("Mars", pasted.central_body_name)

        prop.results.remove(0)
        Assert.assertEqual(0, prop.results.count)

        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            calcObjColl.insert_copy(None)

        pasted = clr.CastAs(prop.results.insert_copy(IComponentInfo(alt)), StateCalcGeodeticElem)
        Assert.assertEqual("Mars", pasted.central_body_name)

        # TargeterGraphCollection test

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence2", "-"), MCSTargetSequence
        )
        dc8: "IProfile" = targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE)
        diffCorr: "ProfileDifferentialCorrector" = ProfileDifferentialCorrector(dc8)
        targGraphColl: "TargeterGraphCollection" = diffCorr.targeter_graphs

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            targGraphColl.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("while removing an item")):
            targGraphColl.cut("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of bounds")):
            targGraphColl.cut(3)

        with pytest.raises(Exception, match=RegexSubstringMatch("Index Out of Range")):
            targGraphColl.get_item_by_index(targGraphColl.count)
        with pytest.raises(Exception, match=RegexSubstringMatch("Item specified by IndexOrName could not be found")):
            targGraphColl.get_item_by_name("bogus")

        targGraphColl.remove_graph(0)
        graph: "TargeterGraph" = targGraphColl.add_graph()
        graph.name = "NewGraph"
        targGraphColl.cut("NewGraph")
        Assert.assertEqual(0, targGraphColl.count)

        pastedGraph: "TargeterGraph" = targGraphColl.paste()
        Assert.assertEqual(1, targGraphColl.count)
        Assert.assertEqual("NewGraph", pastedGraph.name)

        graphA: "TargeterGraph" = targGraphColl.get_item_by_index(0)
        graphB: "TargeterGraph" = targGraphColl.get_item_by_name("NewGraph")
        Assert.assertIsNotNone(graphA)
        Assert.assertIsNotNone(graphB)
        Assert.assertEqual(
            graphA.name, graphB.name, "GetItemByName and GetItemByIndex should return the same TargeterGraph"
        )

        targGraphColl.cut(0)
        Assert.assertEqual(0, targGraphColl.count)

        pastedGraph2: "TargeterGraph" = targGraphColl.paste()
        Assert.assertEqual(1, targGraphColl.count)
        Assert.assertEqual("NewGraph", pastedGraph2.name)

        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            targGraphColl.insert_copy(None)

        newPastedGraph: "TargeterGraph" = targGraphColl.insert_copy(pastedGraph)
        Assert.assertEqual("NewGraph1", newPastedGraph.name)
        Assert.assertEqual(2, targGraphColl.count)

        # ScriptingSegmentCollection test

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence3", "-"), MCSTargetSequence
        )
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE),
            ProfileDifferentialCorrector,
        )
        scriptTool: "ProfileScriptingTool" = clr.CastAs(targSeq.profiles.add("Scripting Tool"), ProfileScriptingTool)
        ssColl: "ScriptingSegmentCollection" = scriptTool.segment_properties

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            ssColl.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("while removing an item")):
            ssColl.cut("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of bounds")):
            ssColl.cut(3)

        with pytest.raises(Exception, match=RegexSubstringMatch("Index Out of Range")):
            ssColl.get_item_by_index(ssColl.count)
        with pytest.raises(Exception, match=RegexSubstringMatch("Item specified by IndexOrName could not be found")):
            ssColl.get_item_by_name("bogus")

        ssColl.add("TestProperty")
        scriptingSegment: "ScriptingSegment" = ssColl.get_item_by_index(0)
        scriptingSegmentA: "ScriptingSegment" = ssColl.get_item_by_name("TestProperty")
        Assert.assertIsNotNone(scriptingSegment)
        Assert.assertIsNotNone(scriptingSegmentA)
        Assert.assertEqual(
            scriptingSegment.object_name,
            scriptingSegmentA.object_name,
            "GetItemByName and GetItemByIndex should return the same ScriptingSegment",
        )
        ssColl.remove("TestProperty")

        objProp: "ScriptingSegment" = ssColl.add("ObjectProperty")
        objProp2: "ScriptingSegment" = ssColl.insert_copy(objProp)
        Assert.assertEqual("ObjectProperty1", objProp2.component_name)
        Assert.assertEqual(2, ssColl.count)

        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            ssColl.insert_copy(None)

        ssColl.cut(objProp2.component_name)
        Assert.assertEqual(1, ssColl.count)
        diffCorr = clr.CastAs(targSeq.profiles.add("Differential Corrector"), ProfileDifferentialCorrector)
        diffCorr.scripting_tool.enable = True
        newObjProp: "ScriptingSegment" = diffCorr.scripting_tool.segment_properties.paste()
        Assert.assertEqual("ObjectProperty2", newObjProp.component_name)

        ssColl.cut(0)
        Assert.assertEqual(0, ssColl.count)
        diffCorr = clr.CastAs(targSeq.profiles.add("Differential Corrector"), ProfileDifferentialCorrector)
        diffCorr.scripting_tool.enable = True
        newObjProp2: "ScriptingSegment" = diffCorr.scripting_tool.segment_properties.paste()
        Assert.assertEqual("ObjectProperty1", newObjProp2.component_name)

        # ScriptingCalculationObjectCollection test

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence4", "-"), MCSTargetSequence
        )
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE),
            ProfileDifferentialCorrector,
        )
        scriptTool: "ProfileScriptingTool" = clr.CastAs(targSeq.profiles.add("Scripting Tool"), ProfileScriptingTool)
        coColl: "ScriptingCalculationObjectCollection" = scriptTool.calculation_objects

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            coColl.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("while removing an item")):
            coColl.cut("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of bounds")):
            coColl.cut(3)

        calcObj: "ScriptingCalculationObject" = coColl.add("NewCalcObj")
        calcObj2: "ScriptingCalculationObject" = coColl.insert_copy(calcObj)
        Assert.assertEqual("NewCalcObj1", calcObj2.component_name)

        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            coColl.insert_copy(None)

        scriptTool.calculation_objects.cut("NewCalcObj1")
        Assert.assertEqual(1, coColl.count)

        scriptTool.enable = False
        with pytest.raises(Exception, match=RegexSubstringMatch("Unable to paste")):
            scriptTool.calculation_objects.paste()

        scriptTool.enable = True
        newCalcObj: "ScriptingCalculationObject" = scriptTool.calculation_objects.paste()
        Assert.assertEqual("NewCalcObj2", newCalcObj.component_name)
        Assert.assertEqual(2, scriptTool.calculation_objects.count)

        scriptTool.calculation_objects.cut(0)
        Assert.assertEqual(1, coColl.count)
        newCalcObj2: "ScriptingCalculationObject" = scriptTool.calculation_objects.paste()
        Assert.assertEqual("NewCalcObj1", newCalcObj2.component_name)
        Assert.assertEqual(2, scriptTool.calculation_objects.count)

        # ScriptingParameterCollection test

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence5", "-"), MCSTargetSequence
        )
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE),
            ProfileDifferentialCorrector,
        )
        scriptTool: "ProfileScriptingTool" = clr.CastAs(targSeq.profiles.add("Scripting Tool"), ProfileScriptingTool)
        paramColl: "ScriptingParameterCollection" = scriptTool.parameters

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            paramColl.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("while removing an item")):
            paramColl.cut("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("out of bounds")):
            paramColl.cut(3)

        with pytest.raises(Exception, match=RegexSubstringMatch("Index Out of Range")):
            paramColl.get_item_by_index(paramColl.count)
        with pytest.raises(Exception, match=RegexSubstringMatch("Item specified by IndexOrName could not be found")):
            paramColl.get_item_by_name("bogus")

        paramColl.add("TestParam")
        paramA: "ScriptingParameter" = paramColl.get_item_by_index(0)
        paramB: "ScriptingParameter" = paramColl.get_item_by_name("TestParam")
        Assert.assertIsNotNone(paramA)
        Assert.assertIsNotNone(paramB)
        Assert.assertEqual(
            paramA.name, paramB.name, "GetItemByName and GetItemByIndex should return the same ScriptingParameter"
        )
        paramColl.remove("TestParam")

        param: "ScriptingParameter" = scriptTool.parameters.add("NewParam")
        param2: "ScriptingParameter" = scriptTool.parameters.insert_copy(param)
        Assert.assertEqual("NewParam1", param2.name)

        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            paramColl.insert_copy(None)

        paramColl.cut("NewParam1")
        Assert.assertEqual(1, paramColl.count)

        scriptTool.enable = False
        with pytest.raises(Exception, match=RegexSubstringMatch("Unable to paste item")):
            scriptTool.parameters.paste()

        scriptTool.enable = True
        newParam: "ScriptingParameter" = scriptTool.parameters.paste()
        Assert.assertEqual("NewParam2", newParam.name)
        Assert.assertEqual(2, scriptTool.parameters.count)

        paramColl.cut(0)
        Assert.assertEqual(1, paramColl.count)
        newParam2: "ScriptingParameter" = scriptTool.parameters.paste()
        Assert.assertEqual("NewParam1", newParam2.name)
        Assert.assertEqual(2, scriptTool.parameters.count)

        # ProfileScriptingTool - CopyToClipboard and PasteFromClipboard

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence6", "-"), MCSTargetSequence
        )
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE),
            ProfileDifferentialCorrector,
        )
        psTool: "ProfileScriptingTool" = clr.CastAs(targSeq.profiles.add("Scripting Tool"), ProfileScriptingTool)

        # psTool.Parameters.RemoveAll();
        param: "ScriptingParameter" = psTool.parameters.add("TestParameterWoot")
        psTool.copy_to_clipboard()
        param.name = "ChangedName"
        psTool.paste_from_clipboard()
        Assert.assertEqual("TestParameterWoot", psTool.parameters[0].name)

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            psTool.calculation_objects.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            psTool.segment_properties.paste()
        calcObj: "ScriptingCalculationObject" = psTool.calculation_objects.add("NewCalcObj")
        psTool.calculation_objects.cut(0)
        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            psTool.parameters.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("item is not a Scripting Tool")):
            psTool.paste_from_clipboard()
        with pytest.raises(Exception, match=RegexSubstringMatch("item is not a Scripting Tool")):
            psTool.paste_from_clipboard()

        # ScriptingTool - CopyToClipboard and PasteFromClipboard

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence7", "-"), MCSTargetSequence
        )
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE),
            ProfileDifferentialCorrector,
        )

        scriptTool: "ScriptingTool" = diffCorr.scripting_tool
        scriptTool.parameters.remove_all()
        scriptTool.enable = True
        param: "ScriptingParameter" = scriptTool.parameters.add("TestParameterWoot")
        scriptTool.copy_to_clipboard()
        param.name = "ChangedName"
        scriptTool.paste_from_clipboard()
        Assert.assertEqual("TestParameterWoot", scriptTool.parameters[0].name)

        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            scriptTool.calculation_objects.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            scriptTool.segment_properties.paste()
        calcObj: "ScriptingCalculationObject" = scriptTool.calculation_objects.add("NewCalcObj")
        scriptTool.calculation_objects.cut(0)
        with pytest.raises(Exception, match=RegexSubstringMatch("not of correct type")):
            scriptTool.parameters.paste()
        with pytest.raises(Exception, match=RegexSubstringMatch("is not a Scripting Tool")):
            scriptTool.paste_from_clipboard()
        with pytest.raises(Exception, match=RegexSubstringMatch("is not a Scripting Tool")):
            scriptTool.paste_from_clipboard()

        # test copying calc objects in UserSelect stopping conditions, stopping condition constraints, calc object wrappers
        apoElem: "StoppingConditionElement" = prop1.stopping_conditions["Apoapsis"]
        apo: "StoppingCondition" = clr.CastAs(apoElem.properties, StoppingCondition)
        cond1: "AsTriggerCondition" = apo.constraints.add("UserDefined")

        targSeq: "MCSTargetSequence" = clr.CastAs(
            driver.main_sequence.insert(SegmentType.TARGET_SEQUENCE, "Target_Sequence8", "-"), MCSTargetSequence
        )
        diffCorr: "ProfileDifferentialCorrector" = clr.CastAs(
            targSeq.profiles.add2("Differential Corrector", 0, ProfileInsertDirection.BEFORE),
            ProfileDifferentialCorrector,
        )
        scriptTool: "ScriptingTool" = diffCorr.scripting_tool
        scriptTool.enable = True
        newCalcObj: "ScriptingCalculationObject" = scriptTool.calculation_objects.add("NewCalcObj")

        stopCondElem: "StoppingConditionElement" = prop1.stopping_conditions.add("UserSelect")
        stopCond: "StoppingCondition" = StoppingCondition(stopCondElem.properties)

        with pytest.raises(Exception, match=RegexSubstringMatch("not a calculation object")):
            stopCond.paste_user_calculation_object_from_clipboard()
        with pytest.raises(Exception, match=RegexSubstringMatch("not a calculation object")):
            cond1.paste_calculation_object_from_clipboard()
        with pytest.raises(Exception, match=RegexSubstringMatch("not a calculation object")):
            newCalcObj.paste_calculation_object_from_clipboard()

        # user select stopping condition
        stopCond.user_calculation_object_name = "Cartesian Elems/X"
        cartX: "IComponentInfo" = stopCond.user_calculation_object
        stopCond.user_calculation_object_name = "Cartesian Elems/Y"
        stopCond.user_calculation_object = cartX
        Assert.assertEqual("X", stopCond.user_calculation_object.name)

        newCalcObj.calculation_object = cartX
        Assert.assertEqual("X", newCalcObj.calculation_object.name)
        cond1.calculation_object_name = "Cartesian Elems/Y"
        cond1.calculation_object = cartX
        Assert.assertEqual("X", cond1.calculation_object.name)

        cartX.name = "NewName"
        Assert.assertEqual("X", stopCond.user_calculation_object.name)
        Assert.assertEqual("X", newCalcObj.calculation_object.name)
        Assert.assertEqual("X", cond1.calculation_object.name)

        # test that these things can be pasted on top of existing calc objects from the clipboard, including adding a copied
        # calc object to the results list.

        stopCond.user_calculation_object.name = "ClipboardInstance"

        stopCond.copy_user_calculation_object_to_clipboard()
        stopCond.paste_user_calculation_object_from_clipboard()
        Assert.assertEqual("ClipboardInstance", stopCond.user_calculation_object.name)
        newCalcObj.paste_calculation_object_from_clipboard()
        Assert.assertEqual("ClipboardInstance", newCalcObj.calculation_object.name)
        cond1.paste_calculation_object_from_clipboard()
        Assert.assertEqual("ClipboardInstance", cond1.calculation_object.name)

        newCalcObj.calculation_object.name = "NewClipboardInstance"
        newCalcObj.copy_calculation_object_to_clipboard()
        stopCond.paste_user_calculation_object_from_clipboard()
        Assert.assertEqual("NewClipboardInstance", stopCond.user_calculation_object.name)

        cond1.calculation_object.name = "ThirdClipboardInstance"
        cond1.copy_calculation_object_to_clipboard()
        stopCond.paste_user_calculation_object_from_clipboard()
        Assert.assertEqual("ThirdClipboardInstance", stopCond.user_calculation_object.name)

        # paste a clipboard calc object as a result
        fromClipboard: "IComponentInfo" = (IMCSSegment(prop1)).results.paste()
        Assert.assertEqual("ThirdClipboardInstance", fromClipboard.name)

        # CentralBodyComponent - Cut, Copy, Paste

        # Gravity Model
        astComps: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)
        cbs: "ComponentInfoCollection" = astComps.get_folder("Central Bodies")
        cb: "CentralBodyComponent" = clr.CastAs(
            (ICloneable(cbs["AsteroidTemplate"])).clone_object(), CentralBodyComponent
        )
        model: "CentralBodyComponentGravityModel" = cb.add_gravity_model(
            CentralBodyGravityModel.EARTH_SIMPLE, "NewGrav"
        )
        model.gravitational_parameter = 1337

        with pytest.raises(Exception, match=RegexSubstringMatch("not a gravity model")):
            cb.paste_gravity_model()
        with pytest.raises(Exception, match=RegexSubstringMatch("Error cutting the gravity model")):
            cb.cut_gravity_model_by_name("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            cb.add_copy_of_gravity_model(None)

        # cut
        cb.cut_gravity_model_by_name("NewGrav")
        pastedGrav: "CentralBodyComponentGravityModel" = cb.paste_gravity_model()
        Assert.assertEqual(1337, pastedGrav.gravitational_parameter)

        # copy
        cb.copy_gravity_model_by_name("NewGrav")
        clipGravity: "CentralBodyComponentGravityModel" = cb.paste_gravity_model()
        Assert.assertEqual(1337, clipGravity.gravitational_parameter)

        # paste same name...
        pastedGrav = cb.paste_gravity_model()

        # insert copy
        copiedGrav: "CentralBodyComponentGravityModel" = cb.add_copy_of_gravity_model(pastedGrav)
        Assert.assertEqual(1337, copiedGrav.gravitational_parameter)

        # make sure there's a new instance
        copiedGrav.gravitational_parameter = 1336
        Assert.assertEqual(1337, pastedGrav.gravitational_parameter)

        # Shape
        with pytest.raises(Exception, match=RegexSubstringMatch("item is not a shape")):
            cb.paste_shape()
        with pytest.raises(Exception, match=RegexSubstringMatch("Error cutting the shape")):
            cb.cut_shape_by_name("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            cb.add_copy_of_shape(None)

        shape: "CentralBodyComponentShapeOblateSpheroid" = clr.CastAs(
            cb.add_shape(CentralBodyShape.OBLATE_SPHEROID, "NewShape"), CentralBodyComponentShapeOblateSpheroid
        )
        shape.min_radius = 1337
        cb.cut_shape_by_name("NewShape")
        pastedShape: "CentralBodyComponentShapeOblateSpheroid" = clr.CastAs(
            cb.paste_shape(), CentralBodyComponentShapeOblateSpheroid
        )
        Assert.assertEqual(1337, pastedShape.min_radius)

        # copy
        cb.copy_shape_by_name("NewShape")
        clipShape: "CentralBodyComponentShapeOblateSpheroid" = clr.CastAs(
            cb.paste_shape(), CentralBodyComponentShapeOblateSpheroid
        )
        Assert.assertEqual(1337, clipShape.min_radius)

        # paste same name...
        pastedShape = clr.CastAs(cb.paste_shape(), CentralBodyComponentShapeOblateSpheroid)

        # insert copy
        copiedShape: "CentralBodyComponentShapeOblateSpheroid" = clr.CastAs(
            cb.add_copy_of_shape(pastedShape), CentralBodyComponentShapeOblateSpheroid
        )
        Assert.assertEqual(1337, copiedShape.min_radius)

        # new instance
        copiedShape.min_radius = 1336
        Assert.assertEqual(1337, pastedShape.min_radius)

        # Attitude Definition
        with pytest.raises(Exception, match=RegexSubstringMatch("item is not an attitude")):
            cb.paste_attitude()
        with pytest.raises(Exception, match=RegexSubstringMatch("Error cutting the attitude")):
            cb.cut_attitude_by_name("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            cb.add_copy_of_attitude(None)

        newAtt: "CentralBodyComponentAttitudeIAU1994" = clr.CastAs(
            cb.add_attitude(CentralBodyAttitude.IAU1994, "NewAttitude"), CentralBodyComponentAttitudeIAU1994
        )
        newAtt.rotation_rate = 1
        cb.cut_attitude_by_name("NewAttitude")
        pastedAttitude: "CentralBodyComponentAttitudeIAU1994" = clr.CastAs(
            cb.paste_attitude(), CentralBodyComponentAttitudeIAU1994
        )
        Assert.assertEqual(1, pastedAttitude.rotation_rate)

        # copy
        cb.copy_attitude_by_name("NewAttitude")
        clipAtt: "CentralBodyComponentAttitudeIAU1994" = clr.CastAs(
            cb.paste_attitude(), CentralBodyComponentAttitudeIAU1994
        )
        Assert.assertEqual(1, clipAtt.rotation_rate)

        # paste same name...
        pastedAttitude = clr.CastAs(cb.paste_attitude(), CentralBodyComponentAttitudeIAU1994)

        copiedAtt: "CentralBodyComponentAttitudeIAU1994" = clr.CastAs(
            cb.add_copy_of_attitude(pastedAttitude), CentralBodyComponentAttitudeIAU1994
        )
        Assert.assertEqual(1, copiedAtt.rotation_rate)

        # test that we have a new instance
        copiedAtt.rotation_rate = 1.1
        Assert.assertEqual(1, pastedAttitude.rotation_rate)

        # Ephemeris Definition
        with pytest.raises(Exception, match=RegexSubstringMatch("item is not an Ephemeris")):
            cb.paste_ephemeris()
        with pytest.raises(Exception, match=RegexSubstringMatch("Error cutting the Ephemeris")):
            cb.cut_ephemeris_by_name("bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch(NULL_EXCEPTION_MESSAGE)):
            cb.add_copy_of_ephemeris(None)

        newEphem: "CentralBodyComponentEphemerisAnalyticOrbit" = clr.CastAs(
            cb.add_ephemeris(CentralBodyEphemeris.ANALYTIC_ORBIT, "NewEphem"),
            CentralBodyComponentEphemerisAnalyticOrbit,
        )
        newEphem.inclination = 25
        cb.cut_ephemeris_by_name("NewEphem")
        pastedEphem: "CentralBodyComponentEphemerisAnalyticOrbit" = clr.CastAs(
            cb.paste_ephemeris(), CentralBodyComponentEphemerisAnalyticOrbit
        )
        Assert.assertEqual(25, pastedEphem.inclination)

        # copy
        cb.copy_ephemeris_by_name("NewEphem")
        clipEphem: "CentralBodyComponentEphemerisAnalyticOrbit" = clr.CastAs(
            cb.paste_ephemeris(), CentralBodyComponentEphemerisAnalyticOrbit
        )
        Assert.assertEqual(25, clipEphem.inclination)

        # paste same name...
        pastedEphem = clr.CastAs(cb.paste_ephemeris(), CentralBodyComponentEphemerisAnalyticOrbit)

        copiedEphem: "CentralBodyComponentEphemerisAnalyticOrbit" = clr.CastAs(
            cb.add_copy_of_ephemeris(pastedEphem), CentralBodyComponentEphemerisAnalyticOrbit
        )
        Assert.assertEqual(25, copiedEphem.inclination)

        # test that we have a new instance
        copiedEphem.inclination = 26
        Assert.assertEqual(25, pastedEphem.inclination)

        del cb

    # endregion

    def test_TestComponentsInFolders(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - ComponentsInFolders START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "ComponentsInFolders"),
            Satellite,
        )
        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)

        astComps: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)
        propagators: "ComponentInfoCollection" = astComps.get_folder("Propagators")
        newPropagator: "NumericalPropagatorWrapper" = clr.CastAs(
            (ICloneable(propagators["Earth J2"])).clone_object(), NumericalPropagatorWrapper
        )
        propFuncColl: "PropagatorFunctionCollection" = newPropagator.propagator_functions

        # tests the Prop Function collection, components are in subfolders
        propFuncColl.add("Atmospheric Models/Cira72")
        Assert.assertIsNotNone(propFuncColl["Cira72"])
        propFuncColl.remove("Cira72")
        propFuncColl.add("Cira72")
        Assert.assertIsNotNone(propFuncColl["Cira72"])
        propFuncColl.remove("Cira72")
        # top level component
        propFuncColl.add("General Relativity")
        Assert.assertIsNotNone(propFuncColl["General Relativity"])
        propFuncColl.remove("General Relativity")
        with pytest.raises(Exception):
            propFuncColl.add("Nonexistent")
        with pytest.raises(Exception):
            propFuncColl.add("Nonexistent/Cira72")
        with pytest.raises(Exception):
            propFuncColl.add("Atmospheric Models/Nonexistent")

        # tests Calc Object Collection
        propagate: "IMCSSegment" = driver.main_sequence["Propagate"]
        propagate.results.add("Keplerian Elems/Eccentricity")
        propagate.results.add("Inclination")
        propagate.results.add("Epoch")  # top level component
        Assert.assertEqual(3, propagate.results.count)
        with pytest.raises(Exception):
            propagate.results.add("Nonexistent")
        with pytest.raises(Exception):
            propagate.results.add("Nonexistent/Inclination")
        with pytest.raises(Exception):
            propagate.results.add("Keplerian Elems/Nonexistent")

        # tests embeds
        userSel: "StoppingCondition" = StoppingCondition(
            (MCSPropagate(propagate)).stopping_conditions.add("UserSelect").properties
        )
        userSel.user_calculation_object_name = "Keplerian Elems/Eccentricity"
        Assert.assertEqual("Eccentricity", userSel.user_calculation_object_name)
        userSel.user_calculation_object_name = "Inclination"
        Assert.assertEqual("Inclination", userSel.user_calculation_object_name)

        # tests links (propagators)
        (MCSPropagate(propagate)).propagator_name = "Previous Versions/Earth HPOP Default v8-1-1"
        Assert.assertEqual("Earth HPOP Default v8-1-1", (MCSPropagate(propagate)).propagator_name)
        (MCSPropagate(propagate)).propagator_name = "Earth HPOP Default v8-1"
        Assert.assertEqual("Earth HPOP Default v8-1", (MCSPropagate(propagate)).propagator_name)

        # backward comp.
        (MCSPropagate(propagate)).propagator_name = "Earth HPOP Default v8-1-1"
        Assert.assertEqual("Earth HPOP Default v8-1-1", (MCSPropagate(propagate)).propagator_name)
        with pytest.raises(Exception):
            (MCSPropagate(propagate)).propagator_name = "Nonexistent"
        with pytest.raises(Exception):
            (MCSPropagate(propagate)).propagator_name = "Nonexistent/Earth HPOP Default v11"
        with pytest.raises(Exception):
            (MCSPropagate(propagate)).propagator_name = "Previous Versions/Nonexistent"

        # test segment collection
        driver.main_sequence.insert_by_name("Hohmann Transfer", "-")
        Assert.assertIsNotNone(driver.main_sequence["Hohmann Transfer"])

        with pytest.raises(Exception):
            driver.main_sequence.insert_by_name("Nonexistent", "-")
        with pytest.raises(Exception):
            driver.main_sequence.insert_by_name("Nonexistent/Propagate", "-")
        with pytest.raises(Exception):
            driver.main_sequence.insert_by_name("Examples/Propagate", "-")

        driver.main_sequence.insert_by_name("Examples/Hohmann Transfer", "-")
        Assert.assertIsNotNone(driver.main_sequence["Hohmann Transfer1"])

        (ISTKObject(sat)).unload()

    def test_SpacesInVGTPath(self):
        TestBase.logger.WriteLine("*** Astrogator - EarlyBound - SpacesInVGTPath START")
        sat: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "VGT"), Satellite
        )
        satWithSpaces: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "VGT_Space"), Satellite
        )

        sat.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat.propagator, MCSDriver)
        propSeg: "IMCSSegment" = driver.main_sequence["Propagate"]
        vecX: "StateCalcVectorX" = StateCalcVectorX(propSeg.results.add("Vector/Vector X"))
        vecX.vector_name = "Satellite/VGT_Space Position"
        Assert.assertEqual("Satellite/VGT_Space Position", vecX.vector_name)
        vecX.vector_name = "Satellite/VGT Position"
        Assert.assertEqual("Satellite/VGT Position", vecX.vector_name)
        # make sure templates still work
        vecX.vector_name = "Satellite Position"
        Assert.assertEqual("Satellite Position", vecX.vector_name)

        # backwards compatible with not including underscores (also seen in prevous tests)
        vecX.vector_name = "CentralBody/Earth BBR Axes.X"
        Assert.assertEqual("CentralBody/Earth BBR_Axes.X", vecX.vector_name)
        vecX.vector_name = "CentralBody/Earth BBR_Axes.X"
        Assert.assertEqual("CentralBody/Earth BBR_Axes.X", vecX.vector_name)
        with pytest.raises(Exception):
            vecX.vector_name = "Satellite/Invalid Position"
        with pytest.raises(Exception):
            vecX.vector_name = "Invalid/Invalid Position"
        with pytest.raises(Exception):
            vecX.vector_name = "Invalid/VGT Position"
        with pytest.raises(Exception):
            vecX.vector_name = "Satellite/VGT Invalid"
        (ISTKObject(satWithSpaces)).unload()
        (ISTKObject(sat)).unload()

    @category("ExcludeOnLinux")
    def test_MarsGRAM(self):
        scenario: "Scenario" = Scenario(TestBase.Application.current_scenario)
        compCollection: "ComponentInfoCollection" = scenario.component_directory.get_components(Component.ASTROGATOR)
        propObjs: "ComponentInfoCollection" = compCollection.get_folder("Propagators")
        epmProp: "ICloneable" = clr.CastAs(propObjs["Earth Point Mass"], ICloneable)
        epmProp.clone_object()
        mpmProp: "IComponentInfo" = propObjs["Earth Point Mass1"]
        mpmProp.name = "Mars HPOP"
        (NumericalPropagatorWrapper(mpmProp)).central_body_name = "Mars"

        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.add("Atmospheric Models/Mars GRAM 2000")
        Assert.assertIsNotNone((NumericalPropagatorWrapper(mpmProp)).propagator_functions["Mars GRAM 2000"])
        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.remove("Mars GRAM 2000")

        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.add("Atmospheric Models/Mars GRAM 2001")
        Assert.assertIsNotNone((NumericalPropagatorWrapper(mpmProp)).propagator_functions["Mars GRAM 2001"])
        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.remove("Mars GRAM 2001")

        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.add("Atmospheric Models/Mars GRAM 2005")
        Assert.assertIsNotNone((NumericalPropagatorWrapper(mpmProp)).propagator_functions["Mars GRAM 2005"])
        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.remove("Mars GRAM 2005")

        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.add("Atmospheric Models/Mars GRAM 2010")
        Assert.assertIsNotNone((NumericalPropagatorWrapper(mpmProp)).propagator_functions["Mars GRAM 2010"])
        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.remove("Mars GRAM 2010")

        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.add("Atmospheric Models/Mars GRAM 3 7")
        Assert.assertIsNotNone((NumericalPropagatorWrapper(mpmProp)).propagator_functions["Mars GRAM 3 7"])
        (NumericalPropagatorWrapper(mpmProp)).propagator_functions.remove("Mars GRAM 3 7")

        propObjs.remove("Mars HPOP")

    def test_BUG78776(self):
        sat78776: "Satellite" = clr.CastAs(
            TestBase.Application.current_scenario.children.new(STKObjectType.SATELLITE, "Sat78776"), Satellite
        )
        sat78776.set_propagator_type(PropagatorType.ASTROGATOR)
        driver: "MCSDriver" = clr.CastAs(sat78776.propagator, MCSDriver)
        prop: "MCSPropagate" = clr.CastAs(driver.main_sequence.insert(SegmentType.PROPAGATE, "Prop", "-"), MCSPropagate)

        scePeriapsis: "StoppingConditionElement" = prop.stopping_conditions.add("Periapsis")
        scePeriapsis.active = True
        sc: "StoppingCondition" = clr.CastAs(scePeriapsis.properties, StoppingCondition)
        sc.tolerance = 0.1
        Assert.assertEqual(0.1, sc.tolerance)
        sc.tolerance = 0.01
        Assert.assertEqual(0.01, sc.tolerance)

        sceApoapsis: "StoppingConditionElement" = prop.stopping_conditions.add("Apoapsis")
        sceApoapsis.active = True
        sc = clr.CastAs(sceApoapsis.properties, StoppingCondition)
        sc.tolerance = 0.1
        Assert.assertEqual(0.1, sc.tolerance)
        sc.tolerance = 0.01
        Assert.assertEqual(0.01, sc.tolerance)

        TestBase.Application.current_scenario.children.unload(STKObjectType.SATELLITE, "Sat78776")

    # region NPlate_Stochastic_Params
    def test_NPlate_Stochastic_Params(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        FDRFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Flight Dynamics Records")
        fdr: "IComponentInfo" = FDRFolder.load_component(TestBase.GetScenarioFile("NPlate_Record.FlightDynamicsRecord"))

        propagatorFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagators")
        prop: "IComponentInfo" = propagatorFolder["Copy of Earth Default High Fidelity v13"]
        wrapper: "NumericalPropagatorWrapper" = clr.CastAs(prop, NumericalPropagatorWrapper)

        jr: "JacchiaRoberts" = clr.CastAs(wrapper.propagator_functions["Jacchia-Roberts"], JacchiaRoberts)
        self.Test_IAgVANPlateStochasticParamsCollection(jr.n_plate_stochastic_parameters)

        nplateSRP: "SRPNPlate" = clr.CastAs(wrapper.propagator_functions["NPlate SRP"], SRPNPlate)
        self.Test_IAgVANPlateStochasticParamsCollection(nplateSRP.n_plate_stochastic_parameters)

        # Cleanup
        propagatorFolder.remove("Copy of Earth Default High Fidelity v13")
        FDRFolder.remove("NPlate Record")

    def Test_IAgVANPlateStochasticParamsCollection(self, nplateStochParamsCol: "NPlateStochasticParametersCollection"):
        Assert.assertEqual(2, nplateStochParamsCol.count)

        names: str = ""
        nplateStochParam1: "NPlateStochasticParameter"
        for nplateStochParam1 in nplateStochParamsCol:
            names += nplateStochParam1.name

        Assert.assertEqual("SolarPanelsBody", names)

        names = ""
        i: int = 0
        while i < nplateStochParamsCol.count:
            nplateStochParam2: "NPlateStochasticParameter" = nplateStochParamsCol[i]
            names += nplateStochParam2.name

            i += 1

        Assert.assertEqual("SolarPanelsBody", names)

        nplateStochParam3: "NPlateStochasticParameter" = nplateStochParamsCol.get_item_by_name("SolarPanels")
        self.Test_IAgVANPlateStochasticParam(nplateStochParam3, "SolarPanels")

        nplateStochParam4: "NPlateStochasticParameter" = nplateStochParamsCol.get_item_by_index(1)  # Body
        self.Test_IAgVANPlateStochasticParam(nplateStochParam4, "Body")

        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            nplateStochParam3 = nplateStochParamsCol.get_item_by_name("Bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("Out of Range")):
            nplateStochParam3 = nplateStochParamsCol.get_item_by_index(2)

    def Test_IAgVANPlateStochasticParam(self, param: "NPlateStochasticParameter", name: str):
        Assert.assertEqual(name, param.name)

        param.nominal_value = 2
        Assert.assertEqual(2, param.nominal_value)

        param.estimate_parameter = True
        Assert.assertTrue(param.estimate_parameter)
        param.estimate_parameter = False
        Assert.assertFalse(param.estimate_parameter)

        param.half_life = 86401
        Assert.assertEqual(86401, param.half_life)

        param.sigma = 3
        Assert.assertEqual(3, param.sigma)

        param.long_term_sigma = 4
        Assert.assertEqual(4, param.long_term_sigma)

        holdUnit: str = TestBase.Application.units_preferences.get_current_unit_abbrv("TimeUnit")
        TestBase.Application.units_preferences.set_current_unit("TimeUnit", "min")
        param.half_life2 = 2
        Assert.assertEqual(2, param.half_life2)
        TestBase.Application.units_preferences.set_current_unit("TimeUnit", holdUnit)

    # endregion

    # region InitialState_Stochastic_Params
    def test_InitialState_Stochastic_Params(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        FDRFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Flight Dynamics Records")
        fdr: "IComponentInfo" = FDRFolder.load_component(TestBase.GetScenarioFile("NPlate_Record.FlightDynamicsRecord"))
        propagatorFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagators")
        TestBase.Application.execute_command(
            'InitialState */Satellite/Satellite1 Import Flight_Dynamics_Record "NPlate Record"'
        )  # no OM support for Initial State Tool

        sat: "Satellite" = clr.CastAs(TestBase.Application.current_scenario.children["Satellite1"], Satellite)
        initState: "MCSInitialState" = clr.CastAs(EarlyBoundTests.AG_VA.main_sequence["Initial State"], MCSInitialState)

        # Locked - properties read-only

        dragCorrections: "NPlateStochasticCorrectionParametersCollection" = (
            initState.stochastic_parameters.drag_n_plate_stochastic_correction_parameters
        )
        self.Test_IAgVANPlateStochasticCorrectionParamsCollection(dragCorrections, True)

        srpCorrections: "NPlateStochasticCorrectionParametersCollection" = (
            initState.stochastic_parameters.srp_n_plate_stochastic_correction_parameters
        )
        self.Test_IAgVANPlateStochasticCorrectionParamsCollection(srpCorrections, True)

        # Unlocked - properties read/write

        initState.unlock_initial_state_segment()

        dragCorrections = (
            initState.stochastic_parameters.drag_n_plate_stochastic_correction_parameters
        )  # refresh interface
        self.Test_IAgVANPlateStochasticCorrectionParamsCollection(dragCorrections, False)

        srpCorrections = (
            initState.stochastic_parameters.srp_n_plate_stochastic_correction_parameters
        )  # refresh interface
        self.Test_IAgVANPlateStochasticCorrectionParamsCollection(srpCorrections, False)

        # Cleanup
        propagatorFolder.remove("Copy of Earth Default High Fidelity v13")
        FDRFolder.remove("NPlate Record")

    def Test_IAgVANPlateStochasticCorrectionParamsCollection(
        self, correctionParams: "NPlateStochasticCorrectionParametersCollection", readOnly: bool
    ):
        Assert.assertEqual(2, correctionParams.count)

        names: str = ""
        correctionParam1: "NPlateStochasticCorrectionParameter"
        for correctionParam1 in correctionParams:
            names += correctionParam1.name

        Assert.assertEqual("SolarPanelsBody", names)

        names = ""
        i: int = 0
        while i < correctionParams.count:
            correctionParam2: "NPlateStochasticCorrectionParameter" = correctionParams[i]
            names += correctionParam2.name

            i += 1

        Assert.assertEqual("SolarPanelsBody", names)

        correctionParam3: "NPlateStochasticCorrectionParameter" = correctionParams.get_item_by_name("SolarPanels")
        self.Test_IAgVANPlateStochasticCorrectionParam(correctionParam3, "SolarPanels", readOnly)

        correctionParam4: "NPlateStochasticCorrectionParameter" = correctionParams.get_item_by_index(1)  # Body
        self.Test_IAgVANPlateStochasticCorrectionParam(correctionParam4, "Body", readOnly)

        with pytest.raises(Exception, match=RegexSubstringMatch("could not be found")):
            correctionParam3 = correctionParams.get_item_by_name("Bogus")
        with pytest.raises(Exception, match=RegexSubstringMatch("Out of Range")):
            correctionParam3 = correctionParams.get_item_by_index(2)

    def Test_IAgVANPlateStochasticCorrectionParam(
        self, param: "NPlateStochasticCorrectionParameter", name: str, readOnly: bool
    ):
        Assert.assertEqual(name, param.name)
        if param.name == "SolarPanels":
            if readOnly:
                with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
                    param.initial_estimate = 0.1
                with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
                    param.long_term_initial_estimate = 0.2

            else:
                param.initial_estimate = 0.1
                Assert.assertEqual(0.1, param.initial_estimate)

                param.long_term_initial_estimate = 0.2
                Assert.assertEqual(0.2, param.long_term_initial_estimate)

        else:
            if readOnly:
                with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
                    param.initial_estimate = 0.3
                with pytest.raises(Exception, match=RegexSubstringMatch("read-only")):
                    param.long_term_initial_estimate = 0.4

            else:
                param.initial_estimate = 0.3
                Assert.assertEqual(0.3, param.initial_estimate)

                param.long_term_initial_estimate = 0.4
                Assert.assertEqual(0.4, param.long_term_initial_estimate)

    # endregion

    # region SRP_Spherical_StochasticSRPCoeff_GaussMarkov
    def test_SRP_Spherical_StochasticSRPCoeff_GaussMarkov(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        srpModelsFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagator Functions").get_folder(
            "SRP Models"
        )
        propFunc: "SRPSpherical" = clr.CastAs(
            srpModelsFolder.duplicate_component("Spherical SRP", "Test-SphericalSRP"), SRPSpherical
        )

        propFunc.use_stochastic_srp_coefficient = False
        Assert.assertFalse(propFunc.use_stochastic_srp_coefficient)

        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            stochModelParamsX: "StochasticModelParameters" = propFunc.stochastic_srp_coefficient
        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            propFunc.srp_correction_type = SRPCorrectionType.CR_A_OVER_M_RELATIVE

        propFunc.use_stochastic_srp_coefficient = True
        Assert.assertTrue(propFunc.use_stochastic_srp_coefficient)

        stochModelParams: "StochasticModelParameters" = propFunc.stochastic_srp_coefficient

        propFunc.srp_correction_type = SRPCorrectionType.CR_ADDITIVE
        Assert.assertEqual(SRPCorrectionType.CR_ADDITIVE, propFunc.srp_correction_type)
        propFunc.srp_correction_type = SRPCorrectionType.CR_A_OVER_M_ADDITIVE
        Assert.assertEqual(SRPCorrectionType.CR_A_OVER_M_ADDITIVE, propFunc.srp_correction_type)
        propFunc.srp_correction_type = SRPCorrectionType.CR_A_OVER_M_RELATIVE
        Assert.assertEqual(SRPCorrectionType.CR_A_OVER_M_RELATIVE, propFunc.srp_correction_type)
        with pytest.raises(Exception, match=RegexSubstringMatch("must be in")):
            propFunc.srp_correction_type = SRPCorrectionType.CR_RELATIVE

        stochModelParams.model_type = StochasticModel.GAUSS_MARKOV
        Assert.assertEqual(StochasticModel.GAUSS_MARKOV, stochModelParams.model_type)

        stochModelParams.sigma = 0
        Assert.assertEqual(0, stochModelParams.sigma)
        stochModelParams.sigma = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.sigma)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = 100000000000.0

        stochModelParams.half_life = 0
        Assert.assertEqual(0, stochModelParams.half_life)
        stochModelParams.half_life = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.half_life)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.half_life = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.half_life = 100000000000.0

        holdUnit: str = TestBase.Application.units_preferences.get_current_unit_abbrv("TimeUnit")
        TestBase.Application.units_preferences.set_current_unit("TimeUnit", "min")
        stochModelParams.half_life2 = 2
        Assert.assertEqual(2, stochModelParams.half_life2)
        TestBase.Application.units_preferences.set_current_unit("TimeUnit", holdUnit)

        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.sigma_long_term = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.error_threshold = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.process_noise_step = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.diffusion_coefficient = 0.3

        # Cleanup
        srpModelsFolder.remove("Test-SphericalSRP")

    # endregion

    # region SRP_VariableArea_StochasticSRPCoeff_RandomWalk
    def test_SRP_VariableArea_StochasticSRPCoeff_RandomWalk(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        srpModelsFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagator Functions").get_folder(
            "SRP Models"
        )
        propFunc: "SRPVariableArea" = clr.CastAs(
            srpModelsFolder.duplicate_component("VariableArea SRP", "Test-VASRP"), SRPVariableArea
        )

        propFunc.use_stochastic_srp_coefficient = False
        Assert.assertFalse(propFunc.use_stochastic_srp_coefficient)

        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            stochModelParamsX: "StochasticModelParameters" = propFunc.stochastic_srp_coefficient

        propFunc.use_stochastic_srp_coefficient = True
        Assert.assertTrue(propFunc.use_stochastic_srp_coefficient)

        stochModelParams: "StochasticModelParameters" = propFunc.stochastic_srp_coefficient

        stochModelParams.model_type = StochasticModel.RANDOM_WALK
        Assert.assertEqual(StochasticModel.RANDOM_WALK, stochModelParams.model_type)

        stochModelParams.sigma = 0
        Assert.assertEqual(0, stochModelParams.sigma)
        stochModelParams.sigma = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.sigma)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = 100000000000.0

        stochModelParams.diffusion_coefficient = 0
        Assert.assertEqual(0, stochModelParams.diffusion_coefficient)
        stochModelParams.diffusion_coefficient = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.diffusion_coefficient)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.diffusion_coefficient = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.diffusion_coefficient = 100000000000.0

        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.half_life = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.sigma_long_term = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.error_threshold = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.process_noise_step = 0.3

        # Cleanup
        srpModelsFolder.remove("Test-VASRP")

    # endregion

    # region SRP_TabAreaVector_StochasticSRPCoeff_Vasicek
    def test_SRP_TabAreaVector_StochasticSRPCoeff_Vasicek(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        srpModelsFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagator Functions").get_folder(
            "SRP Models"
        )
        propFunc: "SRPTabulatedAreaVector" = clr.CastAs(
            srpModelsFolder.duplicate_component("TabAreaVector SRP", "Test-TAVSRP"), SRPTabulatedAreaVector
        )

        propFunc.use_stochastic_srp_coefficient = False
        Assert.assertFalse(propFunc.use_stochastic_srp_coefficient)

        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            stochModelParamsX: "StochasticModelParameters" = propFunc.stochastic_srp_coefficient

        propFunc.use_stochastic_srp_coefficient = True
        Assert.assertTrue(propFunc.use_stochastic_srp_coefficient)

        stochModelParams: "StochasticModelParameters" = propFunc.stochastic_srp_coefficient

        stochModelParams.model_type = StochasticModel.VASICEK
        Assert.assertEqual(StochasticModel.VASICEK, stochModelParams.model_type)

        stochModelParams.sigma = 0
        Assert.assertEqual(0, stochModelParams.sigma)
        stochModelParams.sigma = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.sigma)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = 100000000000.0

        stochModelParams.half_life = 0
        Assert.assertEqual(0, stochModelParams.half_life)
        stochModelParams.half_life = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.half_life)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.half_life = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.half_life = 100000000000.0

        stochModelParams.sigma_long_term = 0
        Assert.assertEqual(0, stochModelParams.sigma_long_term)
        stochModelParams.sigma_long_term = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.sigma_long_term)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma_long_term = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma_long_term = 100000000000.0

        stochModelParams.error_threshold = 0
        Assert.assertEqual(0, stochModelParams.error_threshold)
        stochModelParams.error_threshold = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.error_threshold)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.error_threshold = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.error_threshold = 100000000000.0

        stochModelParams.process_noise_step = 0
        Assert.assertEqual(0, stochModelParams.process_noise_step)
        stochModelParams.process_noise_step = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.process_noise_step)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.process_noise_step = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.process_noise_step = 100000000000.0

        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.diffusion_coefficient = 0.3

        # Cleanup
        srpModelsFolder.remove("Test-TAVSRP")

    # endregion

    # region DragModel_Spherical_StochasticBallisticCoeff_GaussMarkov
    def test_DragModel_Spherical_StochasticBallisticCoeff_GaussMarkov(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        atmosphericModelsFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagator Functions").get_folder(
            "Atmospheric Models"
        )
        jr: "JacchiaRoberts" = clr.CastAs(
            atmosphericModelsFolder.duplicate_component("Jacchia-Roberts", "Test-Jacchia-Roberts"), JacchiaRoberts
        )
        Assert.assertFalse(jr.use_stochastic_ballistic_coefficient)
        Assert.assertEqual(DragModelType.SPHERICAL, jr.drag_model_type)
        with pytest.raises(Exception, match=RegexSubstringMatch("set UseStochasticBallisticCoeff to true")):
            unused: "NPlateStochasticParametersCollection" = jr.n_plate_stochastic_parameters
        with pytest.raises(Exception, match=RegexSubstringMatch("set UseStochasticBallisticCoeff to true")):
            unused: "StochasticModelParameters" = jr.stochastic_ballistic_coefficient

        jr.use_stochastic_ballistic_coefficient = False
        Assert.assertFalse(jr.use_stochastic_ballistic_coefficient)

        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            stochModelParamsX: "StochasticModelParameters" = jr.stochastic_ballistic_coefficient
        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            jr.drag_correction_type = DragCorrectionType.BALLISTIC_COEFFICIENT_RELATIVE

        jr.use_stochastic_ballistic_coefficient = True
        Assert.assertTrue(jr.use_stochastic_ballistic_coefficient)

        with pytest.raises(Exception, match=RegexSubstringMatch("set Drag Model type to N-Plate")):
            unused: "NPlateStochasticParametersCollection" = jr.n_plate_stochastic_parameters

        stochModelParams: "StochasticModelParameters" = jr.stochastic_ballistic_coefficient

        jr.drag_correction_type = DragCorrectionType.BALLISTIC_COEFFICIENT_ADDITIVE
        Assert.assertEqual(DragCorrectionType.BALLISTIC_COEFFICIENT_ADDITIVE, jr.drag_correction_type)
        jr.drag_correction_type = DragCorrectionType.BALLISTIC_COEFFICIENT_RELATIVE
        Assert.assertEqual(DragCorrectionType.BALLISTIC_COEFFICIENT_RELATIVE, jr.drag_correction_type)
        jr.drag_correction_type = DragCorrectionType.CD_ADDITIVE
        Assert.assertEqual(DragCorrectionType.CD_ADDITIVE, jr.drag_correction_type)
        with pytest.raises(Exception, match=RegexSubstringMatch("must be in")):
            jr.drag_correction_type = DragCorrectionType.CD_RELATIVE

        stochModelParams.model_type = StochasticModel.GAUSS_MARKOV
        Assert.assertEqual(StochasticModel.GAUSS_MARKOV, stochModelParams.model_type)

        stochModelParams.sigma = 0
        Assert.assertEqual(0, stochModelParams.sigma)
        stochModelParams.sigma = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.sigma)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = 100000000000.0

        stochModelParams.half_life = 0
        Assert.assertEqual(0, stochModelParams.half_life)
        stochModelParams.half_life = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.half_life)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.half_life = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.half_life = 100000000000.0

        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.sigma_long_term = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.error_threshold = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.process_noise_step = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.diffusion_coefficient = 0.3

        # Cleanup
        atmosphericModelsFolder.remove("Test-Jacchia-Roberts")

    # endregion

    # region DragModel_VariableArea_StochasticBallisticCoeff_RandomWalk
    def test_DragModel_VariableArea_StochasticBallisticCoeff_RandomWalk(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        atmosphericModelsFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagator Functions").get_folder(
            "Atmospheric Models"
        )
        cira72: "Cira72Function" = clr.CastAs(
            atmosphericModelsFolder.duplicate_component("Cira72", "Test-Cira72"), Cira72Function
        )

        cira72.use_stochastic_ballistic_coefficient = False
        Assert.assertFalse(cira72.use_stochastic_ballistic_coefficient)

        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            stochModelParamsX: "StochasticModelParameters" = cira72.stochastic_ballistic_coefficient
        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            cira72.drag_correction_type = DragCorrectionType.BALLISTIC_COEFFICIENT_RELATIVE

        cira72.use_stochastic_ballistic_coefficient = True
        Assert.assertTrue(cira72.use_stochastic_ballistic_coefficient)

        with pytest.raises(Exception, match=RegexSubstringMatch("set Drag Model type to N-Plate")):
            unused: "NPlateStochasticParametersCollection" = cira72.n_plate_stochastic_parameters

        stochModelParams: "StochasticModelParameters" = cira72.stochastic_ballistic_coefficient

        cira72.drag_correction_type = DragCorrectionType.BALLISTIC_COEFFICIENT_ADDITIVE
        Assert.assertEqual(DragCorrectionType.BALLISTIC_COEFFICIENT_ADDITIVE, cira72.drag_correction_type)
        cira72.drag_correction_type = DragCorrectionType.BALLISTIC_COEFFICIENT_RELATIVE
        Assert.assertEqual(DragCorrectionType.BALLISTIC_COEFFICIENT_RELATIVE, cira72.drag_correction_type)
        cira72.drag_correction_type = DragCorrectionType.CD_ADDITIVE
        Assert.assertEqual(DragCorrectionType.CD_ADDITIVE, cira72.drag_correction_type)
        with pytest.raises(Exception, match=RegexSubstringMatch("must be in")):
            cira72.drag_correction_type = DragCorrectionType.CD_RELATIVE

        stochModelParams.model_type = StochasticModel.RANDOM_WALK
        Assert.assertEqual(StochasticModel.RANDOM_WALK, stochModelParams.model_type)

        stochModelParams.sigma = 0
        Assert.assertEqual(0, stochModelParams.sigma)
        stochModelParams.sigma = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.sigma)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = 100000000000.0

        stochModelParams.diffusion_coefficient = 0
        Assert.assertEqual(0, stochModelParams.diffusion_coefficient)
        stochModelParams.diffusion_coefficient = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.diffusion_coefficient)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.diffusion_coefficient = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.diffusion_coefficient = 100000000000.0

        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.half_life = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.sigma_long_term = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.error_threshold = 0.3
        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.process_noise_step = 0.3

        # Cleanup
        atmosphericModelsFolder.remove("Test-Cira72")

    # endregion

    # region DragModel_Spherical_StochasticBallisticCoeff_Vasicek
    def test_DragModel_Spherical_StochasticBallisticCoeff_Vasicek(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        atmosphericModelsFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagator Functions").get_folder(
            "Atmospheric Models"
        )
        marsGram2010: "MarsGRAM2010" = clr.CastAs(
            atmosphericModelsFolder.duplicate_component("Mars GRAM 2010", "Test-MG2010"), MarsGRAM2010
        )

        marsGram2010.use_stochastic_ballistic_coefficient = False
        Assert.assertFalse(marsGram2010.use_stochastic_ballistic_coefficient)

        with pytest.raises(Exception, match=RegexSubstringMatch("is not available")):
            stochModelParamsX: "StochasticModelParameters" = marsGram2010.stochastic_ballistic_coefficient

        marsGram2010.use_stochastic_ballistic_coefficient = True
        Assert.assertTrue(marsGram2010.use_stochastic_ballistic_coefficient)

        marsGram2010.drag_model_type = DragModelType.SPHERICAL

        stochModelParams: "StochasticModelParameters" = marsGram2010.stochastic_ballistic_coefficient

        stochModelParams.model_type = StochasticModel.VASICEK
        Assert.assertEqual(StochasticModel.VASICEK, stochModelParams.model_type)

        stochModelParams.sigma = 0
        Assert.assertEqual(0, stochModelParams.sigma)
        stochModelParams.sigma = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.sigma)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma = 100000000000.0

        stochModelParams.half_life = 0
        Assert.assertEqual(0, stochModelParams.half_life)
        stochModelParams.half_life = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.half_life)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.half_life = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.half_life = 100000000000.0

        stochModelParams.sigma_long_term = 0
        Assert.assertEqual(0, stochModelParams.sigma_long_term)
        stochModelParams.sigma_long_term = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.sigma_long_term)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma_long_term = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.sigma_long_term = 100000000000.0

        stochModelParams.error_threshold = 0
        Assert.assertEqual(0, stochModelParams.error_threshold)
        stochModelParams.error_threshold = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.error_threshold)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.error_threshold = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.error_threshold = 100000000000.0

        stochModelParams.process_noise_step = 0
        Assert.assertEqual(0, stochModelParams.process_noise_step)
        stochModelParams.process_noise_step = 10000000000.0
        Assert.assertEqual(10000000000.0, stochModelParams.process_noise_step)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.process_noise_step = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            stochModelParams.process_noise_step = 100000000000.0

        with pytest.raises(Exception, match=RegexSubstringMatch("not supported by the current Stochastic Model")):
            stochModelParams.diffusion_coefficient = 0.3

        # Cleanup
        atmosphericModelsFolder.remove("Test-MG2010")

    # endregion

    # region StochasticDensityCorrection_Earth
    def test_StochasticDensityCorrection_Earth(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        atmosphericModelsFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagator Functions").get_folder(
            "Atmospheric Models"
        )
        msise1990: "MSISE1990" = clr.CastAs(
            atmosphericModelsFolder.duplicate_component("MSISE 1990", "Test-MSISE1990"), MSISE1990
        )

        msise1990.use_stochastic_density_correction = False
        Assert.assertFalse(msise1990.use_stochastic_density_correction)

        with pytest.raises(Exception, match=RegexSubstringMatch("set UseStochasticDensityCorrection to true")):
            unused: "StochasticDensityCorrection" = msise1990.stochastic_density_correction

        msise1990.use_stochastic_density_correction = True
        Assert.assertTrue(msise1990.use_stochastic_density_correction)

        densityCorrection: "StochasticDensityCorrection" = msise1990.stochastic_density_correction

        densityCorrection.half_life = 0
        Assert.assertEqual(0, densityCorrection.half_life)
        densityCorrection.half_life = 10000000000.0
        Assert.assertEqual(10000000000.0, densityCorrection.half_life)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.half_life = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.half_life = 100000000000.0

        holdUnit: str = TestBase.Application.units_preferences.get_current_unit_abbrv("TimeUnit")
        TestBase.Application.units_preferences.set_current_unit("TimeUnit", "min")
        densityCorrection.half_life2 = 2
        Assert.assertEqual(2, densityCorrection.half_life2)
        TestBase.Application.units_preferences.set_current_unit("TimeUnit", holdUnit)

        densityCorrection.sigma_scale = 0
        Assert.assertEqual(0, densityCorrection.sigma_scale)
        densityCorrection.sigma_scale = 10000000000.0
        Assert.assertEqual(10000000000.0, densityCorrection.sigma_scale)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.sigma_scale = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.sigma_scale = 100000000000.0

        densityCorrection.density_ratio_root = 0
        Assert.assertEqual(0, densityCorrection.density_ratio_root)
        densityCorrection.density_ratio_root = 10000000000.0
        Assert.assertEqual(10000000000.0, densityCorrection.density_ratio_root)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.density_ratio_root = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.density_ratio_root = 100000000000.0

        densityCorrection.density_increase_threshold = 0
        Assert.assertEqual(0, densityCorrection.density_increase_threshold)
        densityCorrection.density_increase_threshold = 10000000000.0
        Assert.assertEqual(10000000000.0, densityCorrection.density_increase_threshold)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.density_increase_threshold = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.density_increase_threshold = 100000000000.0

        with pytest.raises(Exception, match=RegexSubstringMatch("not available for Earth density models")):
            densityCorrection.sigma = 1.4

        # Cleanup
        atmosphericModelsFolder.remove("Test-MSISE1990")

    # endregion

    # region StochasticDensityCorrection_NonEarth
    def test_StochasticDensityCorrection_NonEarth(self):
        compInfoCol: "ComponentInfoCollection" = (
            Scenario(TestBase.Application.current_scenario)
        ).component_directory.get_components(Component.ASTROGATOR)

        atmosphericModelsFolder: "ComponentInfoCollection" = compInfoCol.get_folder("Propagator Functions").get_folder(
            "Atmospheric Models"
        )
        marsGram2000: "MarsGRAM2000" = clr.CastAs(
            atmosphericModelsFolder.duplicate_component("Mars GRAM 2000", "Test-MG2000"), MarsGRAM2000
        )

        marsGram2000.use_stochastic_density_correction = False
        Assert.assertFalse(marsGram2000.use_stochastic_density_correction)

        with pytest.raises(Exception, match=RegexSubstringMatch("set UseStochasticDensityCorrection to true")):
            unused: "StochasticDensityCorrection" = marsGram2000.stochastic_density_correction

        marsGram2000.use_stochastic_density_correction = True
        Assert.assertTrue(marsGram2000.use_stochastic_density_correction)

        densityCorrection: "StochasticDensityCorrection" = marsGram2000.stochastic_density_correction

        densityCorrection.half_life = 0
        Assert.assertEqual(0, densityCorrection.half_life)
        densityCorrection.half_life = 10000000000.0
        Assert.assertEqual(10000000000.0, densityCorrection.half_life)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.half_life = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.half_life = 100000000000.0

        densityCorrection.sigma = 0
        Assert.assertEqual(0, densityCorrection.sigma)
        densityCorrection.sigma = 10000000000.0
        Assert.assertEqual(10000000000.0, densityCorrection.sigma)
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.sigma = -1
        with pytest.raises(Exception, match=RegexSubstringMatch("invalid")):
            densityCorrection.sigma = 100000000000.0

        with pytest.raises(Exception, match=RegexSubstringMatch("only available for Earth density models")):
            densityCorrection.sigma_scale = 1.1
        with pytest.raises(Exception, match=RegexSubstringMatch("only available for Earth density models")):
            densityCorrection.density_ratio_root = 1.2
        with pytest.raises(Exception, match=RegexSubstringMatch("only available for Earth density models")):
            densityCorrection.density_increase_threshold = 1.3

        # Cleanup
        atmosphericModelsFolder.remove("Test-MG2000")

    # endregion
    # endregion
