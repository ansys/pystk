ProcedureExtEphem
=================

.. py:class:: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem

   Bases: :py:class:`~ansys.stk.core.stkobjects.aviator.IProcedure`

   Class defining an ExtEphem procedure.

.. py:currentmodule:: ProcedureExtEphem

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.get_as_procedure`
              - Get the procedure interface.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.shift_rotate_set`
              - Shift rotate set values.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.altitude`
              - Get the altitude.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.altitude_mode`
              - Get the alt mode.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.course`
              - Get the course.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.course_mode`
              - Get the course mode.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.duration`
              - Get the duration.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.ephemeris_file`
              - Get the ephemeris filename.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.ephemeris_file_duration`
              - Get the ephemeris file duration.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.flight_mode`
              - Get the flight mode.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.latitude`
              - Get the waypoint latitude.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.longitude`
              - Get the waypoint longitude.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.shift_time`
              - Get the shift time.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.start_time`
              - Get the start time.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.use_shift_rotate`
              - Get whether to use Shift/Rotate.
            * - :py:attr:`~ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.use_start_duration`
              - Get whether to use Start and Duration.



Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects.aviator import ProcedureExtEphem


Property detail
---------------

.. py:property:: altitude
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.altitude
    :type: float

    Get the altitude.

.. py:property:: altitude_mode
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.altitude_mode
    :type: EphemShiftRotateAltitudeMode

    Get the alt mode.

.. py:property:: course
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.course
    :type: float

    Get the course.

.. py:property:: course_mode
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.course_mode
    :type: EphemShiftRotateCourseMode

    Get the course mode.

.. py:property:: duration
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.duration
    :type: float

    Get the duration.

.. py:property:: ephemeris_file
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.ephemeris_file
    :type: str

    Get the ephemeris filename.

.. py:property:: ephemeris_file_duration
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.ephemeris_file_duration
    :type: float

    Get the ephemeris file duration.

.. py:property:: flight_mode
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.flight_mode
    :type: ExtEphemFlightMode

    Get the flight mode.

.. py:property:: latitude
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.latitude
    :type: float

    Get the waypoint latitude.

.. py:property:: longitude
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.longitude
    :type: float

    Get the waypoint longitude.

.. py:property:: shift_time
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.shift_time
    :type: float

    Get the shift time.

.. py:property:: start_time
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.start_time
    :type: float

    Get the start time.

.. py:property:: use_shift_rotate
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.use_shift_rotate
    :type: bool

    Get whether to use Shift/Rotate.

.. py:property:: use_start_duration
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.use_start_duration
    :type: bool

    Get whether to use Start and Duration.


Method detail
-------------
















.. py:method:: get_as_procedure(self) -> IProcedure
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.get_as_procedure

    Get the procedure interface.

    :Returns:

        :obj:`~IProcedure`





.. py:method:: shift_rotate_set(self) -> None
    :canonical: ansys.stk.core.stkobjects.aviator.ProcedureExtEphem.shift_rotate_set

    Shift rotate set values.

    :Returns:

        :obj:`~None`









