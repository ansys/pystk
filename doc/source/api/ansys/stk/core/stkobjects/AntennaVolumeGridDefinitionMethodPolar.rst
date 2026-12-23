AntennaVolumeGridDefinitionMethodPolar
======================================

.. py:class:: ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar

   Bases: :py:class:`~ansys.stk.core.stkobjects.IAntennaVolumeGridDefinitionMethod`

   Class defining the antenna volume coloring method.

.. py:currentmodule:: AntennaVolumeGridDefinitionMethodPolar

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.set_angle_ranges`
              - Set the angle ranges

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.phi_count`
              - Get or set the phi angle count
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.phi_start`
              - Get or set the phi start angle
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.phi_stop`
              - Get or set the phi stop angle
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.theta_count`
              - Get or set the theta angle count
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.theta_start`
              - Get or set the theta start angle
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.theta_stop`
              - Get or set the theta stop angle


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import AntennaVolumeGridDefinitionMethodPolar


Property detail
---------------

.. py:property:: phi_count
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.phi_count
    :type: int

    Get or set the phi angle count

.. py:property:: phi_start
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.phi_start
    :type: float

    Get or set the phi start angle

.. py:property:: phi_stop
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.phi_stop
    :type: float

    Get or set the phi stop angle

.. py:property:: theta_count
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.theta_count
    :type: int

    Get or set the theta angle count

.. py:property:: theta_start
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.theta_start
    :type: float

    Get or set the theta start angle

.. py:property:: theta_stop
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.theta_stop
    :type: float

    Get or set the theta stop angle

Method detail
-------------

.. py:method:: set_angle_ranges(self, theta_start: float, theta_stop: float, theta_count: int, phi_start: float, phi_stop: float, phi_count: int) -> None
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGridDefinitionMethodPolar.set_angle_ranges

    Set the angle ranges

    :Parameters:

        **theta_start** : :obj:`~float`

        **theta_stop** : :obj:`~float`

        **theta_count** : :obj:`~int`

        **phi_start** : :obj:`~float`

        **phi_stop** : :obj:`~float`

        **phi_count** : :obj:`~int`


    :Returns:

        :obj:`~None`


