SensorSARProjectionPattern
==========================

.. py:class:: ansys.stk.core.stkobjects.SensorSARProjectionPattern

   Bases: :py:class:`~ansys.stk.core.stkobjects.ISensorPattern`

   Class defining the Synthetic Aperture Radar (SAR) Projection pattern for a Sensor.

.. py:currentmodule:: SensorSARProjectionPattern

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionPattern.angular_resolution`
              - Allow a user to set the angular separation between the pattern data points. This is an advanced user field, available only through STK's object model interface. The default value for the number of pattern samples is...
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionPattern.leftside_settings`
              - Settings for the left side of the SAR projection.
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionPattern.offset_azimuth`
              - The forward direction is offset from the reference direction by the offset azimuth. Uses Angle Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionPattern.reference_direction`
              - The direction that is used to define the forward direction. Forward lies in the plane containing the reference direction and detic nadir, but is perpendicular to detic nadir.
            * - :py:attr:`~ansys.stk.core.stkobjects.SensorSARProjectionPattern.rightside_settings`
              - Settings for the right side of the SAR projection.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import SensorSARProjectionPattern


Property detail
---------------

.. py:property:: angular_resolution
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionPattern.angular_resolution
    :type: typing.Any

    Allow a user to set the angular separation between the pattern data points. This is an advanced user field, available only through STK's object model interface. The default value for the number of pattern samples is...

.. py:property:: leftside_settings
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionPattern.leftside_settings
    :type: SensorSARProjectionSide

    Settings for the left side of the SAR projection.

.. py:property:: offset_azimuth
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionPattern.offset_azimuth
    :type: typing.Any

    The forward direction is offset from the reference direction by the offset azimuth. Uses Angle Dimension.

.. py:property:: reference_direction
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionPattern.reference_direction
    :type: SensorSARProjectionReferenceDirection

    The direction that is used to define the forward direction. Forward lies in the plane containing the reference direction and detic nadir, but is perpendicular to detic nadir.

.. py:property:: rightside_settings
    :canonical: ansys.stk.core.stkobjects.SensorSARProjectionPattern.rightside_settings
    :type: SensorSARProjectionSide

    Settings for the right side of the SAR projection.


