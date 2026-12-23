MCSDriver
=========

.. py:class:: ansys.stk.core.stkobjects.astrogator.MCSDriver

   Bases: :py:class:`~ansys.stk.core.stkobjects.astrogator.IPropagator`

   Basic properties of an Astrogator satellite.

.. py:currentmodule:: MCSDriver

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.append_run`
              - Append the existing ephemeris with another individual segment mode run.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.append_run_from_state`
              - Append the existing ephemeris with another individual segment mode run, starting at a specified state. Ephemeris is cleared from time based on clear direction.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.append_run_from_time`
              - Append the existing ephemeris with another individual segment mode run, starting at a specified time. Ephemeris is cleared from time based on clear direction.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.apply_all_profile_changes`
              - Apply all active profile changes in all target sequences.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.begin_run`
              - Begins an individual segment mode run.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.clear_draw_while_calculating_graphics`
              - Clear the draw while calculating graphics.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.end_run`
              - End an individual segment mode run.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.reset_all_profiles`
              - Reset all active profiles in all target sequences.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.run_and_check_mcs`
              - Run the current MCS and returns an error code.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.run_mcs`
              - Do not use this method, as it is deprecated. Use RunAndCheckMCS instead. Runs the current MCS and returns an error code.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.set_all_profile_modes`
              - Set the mode for all profiles in all target sequences to the value held by the SetAllProfileModesTo property.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.set_all_sequence_actions`
              - Set the action for all target sequences to the value held by the SetAllTargetSequenceActionsTo property.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.auto_sequence`
              - Get the Automatic Sequences.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.calculation_graphs`
              - Get the calculation graphs.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.flight_dynamics_record_creator`
              - Get the flight dynamics record creator.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.main_sequence`
              - Get the Mission Control Sequence.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.options`
              - Get the Mission Control Sequence options.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.set_all_profile_modes_to`
              - The mode setting that will be applied to all profiles in all target sequences in the MCS when the SetAllProfileModes method is invoked.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.MCSDriver.set_all_target_sequence_actions_to`
              - The action setting that will be applied to all target sequences in the MCS when the SetAllSequenceActions method is invoked.


Examples
--------

Set satellite propagator to Astrogator and clear segments

.. code-block:: python

    # Satellite satellite: Satellite object
    satellite.set_propagator_type(PropagatorType.ASTROGATOR)
    driver = satellite.propagator
    # Clear all segments from the MCS
    driver.main_sequence.remove_all()


Run the Astrogator® mission control sequence (MCS)

.. code-block:: python

    # MCSDriver driver: MCS driver interface
    driver.run_mcs()


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects.astrogator import MCSDriver


Property detail
---------------

.. py:property:: auto_sequence
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.auto_sequence
    :type: AutomaticSequenceCollection

    Get the Automatic Sequences.

.. py:property:: calculation_graphs
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.calculation_graphs
    :type: CalculationGraphCollection

    Get the calculation graphs.

.. py:property:: flight_dynamics_record_creator
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.flight_dynamics_record_creator
    :type: FlightDynamicsRecordCreator

    Get the flight dynamics record creator.

.. py:property:: main_sequence
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.main_sequence
    :type: MCSSegmentCollection

    Get the Mission Control Sequence.

.. py:property:: options
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.options
    :type: MCSOptions

    Get the Mission Control Sequence options.

.. py:property:: set_all_profile_modes_to
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.set_all_profile_modes_to
    :type: ProfileMode

    The mode setting that will be applied to all profiles in all target sequences in the MCS when the SetAllProfileModes method is invoked.

.. py:property:: set_all_target_sequence_actions_to
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.set_all_target_sequence_actions_to
    :type: TargetSequenceAction

    The action setting that will be applied to all target sequences in the MCS when the SetAllSequenceActions method is invoked.

Method detail
-------------

.. py:method:: append_run(self) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.append_run

    Append the existing ephemeris with another individual segment mode run.

    :Returns:

        :obj:`~None`

.. py:method:: append_run_from_state(self, append_state: State, clear_ephemeris_direction: ClearEphemerisDirection) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.append_run_from_state

    Append the existing ephemeris with another individual segment mode run, starting at a specified state. Ephemeris is cleared from time based on clear direction.

    :Parameters:

        **append_state** : :obj:`~State`

        **clear_ephemeris_direction** : :obj:`~ClearEphemerisDirection`


    :Returns:

        :obj:`~None`

.. py:method:: append_run_from_time(self, epoch: typing.Any, clear_ephemeris_direction: ClearEphemerisDirection) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.append_run_from_time

    Append the existing ephemeris with another individual segment mode run, starting at a specified time. Ephemeris is cleared from time based on clear direction.

    :Parameters:

        **epoch** : :obj:`~typing.Any`

        **clear_ephemeris_direction** : :obj:`~ClearEphemerisDirection`


    :Returns:

        :obj:`~None`

.. py:method:: apply_all_profile_changes(self) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.apply_all_profile_changes

    Apply all active profile changes in all target sequences.

    :Returns:

        :obj:`~None`

.. py:method:: begin_run(self) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.begin_run

    Begins an individual segment mode run.

    :Returns:

        :obj:`~None`

.. py:method:: clear_draw_while_calculating_graphics(self) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.clear_draw_while_calculating_graphics

    Clear the draw while calculating graphics.

    :Returns:

        :obj:`~None`

.. py:method:: end_run(self) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.end_run

    End an individual segment mode run.

    :Returns:

        :obj:`~None`

.. py:method:: reset_all_profiles(self) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.reset_all_profiles

    Reset all active profiles in all target sequences.

    :Returns:

        :obj:`~None`

.. py:method:: run_and_check_mcs(self) -> RunCode
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.run_and_check_mcs

    Run the current MCS and returns an error code.

    :Returns:

        :obj:`~RunCode`

.. py:method:: run_mcs(self) -> RunCode
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.run_mcs

    Do not use this method, as it is deprecated. Use RunAndCheckMCS instead. Runs the current MCS and returns an error code.

    :Returns:

        :obj:`~RunCode`

.. py:method:: set_all_profile_modes(self) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.set_all_profile_modes

    Set the mode for all profiles in all target sequences to the value held by the SetAllProfileModesTo property.

    :Returns:

        :obj:`~None`

.. py:method:: set_all_sequence_actions(self) -> None
    :canonical: ansys.stk.core.stkobjects.astrogator.MCSDriver.set_all_sequence_actions

    Set the action for all target sequences to the value held by the SetAllTargetSequenceActionsTo property.

    :Returns:

        :obj:`~None`


