SensorSARProjectionSide
=======================

.. py:class:: ansys.stk.core.stkobjects.SensorSARProjectionSide

   Class defining the side settings for a SAR Projection pattern sensor

.. py:currentmodule:: SensorSARProjectionSide

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionSide.set_elevation_angles`
              - Set both the min and max elevation angle. Min/Max use Angle Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionSide.set_exclusion_angles`
              - Set both the min and max exclusion angles. Min/Max use Angle Dimension.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionSide.aft_exclusion_angle`
              - The minimum azimuth angle, measured from the aft direction, that a point on the ground must be located to be within the field of view of the sensor. Uses Angle Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionSide.enabled`
              - Determine whether these settings are used in the sensor field of view definition for the side.
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionSide.forward_exclusion_angle`
              - The minimum azimuth angle, measured from the forward direction, that a point on the ground must be located to be within the field of view of the sensor. Uses Angle Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionSide.max_elevation_angle`
              - Maximum ground elevation angle to which the sensor can provide coverage. Uses Angle Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionSide.min_elevation_angle`
              - Minimum ground elevation angle to which the sensor can provide coverage. Uses Angle Dimension.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import SensorSARProjectionSide


Property detail
---------------

.. py:property:: aft_exclusion_angle
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionSide.aft_exclusion_angle
    :type: typing.Any

    The minimum azimuth angle, measured from the aft direction, that a point on the ground must be located to be within the field of view of the sensor. Uses Angle Dimension.

.. py:property:: enabled
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionSide.enabled
    :type: bool

    Determine whether these settings are used in the sensor field of view definition for the side.

.. py:property:: forward_exclusion_angle
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionSide.forward_exclusion_angle
    :type: typing.Any

    The minimum azimuth angle, measured from the forward direction, that a point on the ground must be located to be within the field of view of the sensor. Uses Angle Dimension.

.. py:property:: max_elevation_angle
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionSide.max_elevation_angle
    :type: typing.Any

    Maximum ground elevation angle to which the sensor can provide coverage. Uses Angle Dimension.

.. py:property:: min_elevation_angle
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionSide.min_elevation_angle
    :type: typing.Any

    Minimum ground elevation angle to which the sensor can provide coverage. Uses Angle Dimension.

Method detail
-------------

.. py:method:: set_elevation_angles(self, min: typing.Any, max: typing.Any) -> None
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionSide.set_elevation_angles

    Set both the min and max elevation angle. Min/Max use Angle Dimension.

    :Parameters:

        **min** : :obj:`~typing.Any`

        **max** : :obj:`~typing.Any`


    :Returns:

        :obj:`~None`

.. py:method:: set_exclusion_angles(self, min: typing.Any, max: typing.Any) -> None
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionSide.set_exclusion_angles

    Set both the min and max exclusion angles. Min/Max use Angle Dimension.

    :Parameters:

        **min** : :obj:`~typing.Any`

        **max** : :obj:`~typing.Any`


    :Returns:

        :obj:`~None`


